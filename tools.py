"""Outils métier : SQL strictement en lecture seule, RAG TF-IDF et calculs."""
import re, sqlite3, logging, time
from pathlib import Path
from urllib.parse import quote
from config import DB_PATH, DOCS_DIR, MAX_ROWS, DATE_REFERENCE
from security import check_table_access, check_sensitive_request, document_allowed, AccessDenied

logger = logging.getLogger("nexa.audit")


def _tables_in_query(sql: str) -> set[str]:
    # Extraction conservatrice des tables après FROM/JOIN. Les requêtes complexes non reconnues sont refusées.
    return {m.group(1).lower() for m in re.finditer(r"\b(?:FROM|JOIN)\s+([A-Za-z_][A-Za-z0-9_]*)", sql, re.I)}


def sql_query(profile: str, sql: str, params: tuple = ()) -> list[dict]:
    """Exécute un SELECT autorisé, paramétré, plafonné à 20 lignes sur une DB read-only."""
    normalized = sql.strip()
    if not re.match(r"^SELECT\b", normalized, re.I) or ";" in normalized or re.search(r"\b(PRAGMA|ATTACH|DETACH|INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|REPLACE)\b", normalized, re.I):
        raise ValueError("Seules les requêtes SELECT simples sont autorisées.")
    tables = _tables_in_query(normalized)
    if not tables:
        raise ValueError("Requête refusée : table non identifiée.")
    check_table_access(profile, tables)
    if not re.search(r"\bLIMIT\s+\d+\b", normalized, re.I):
        normalized += f" LIMIT {MAX_ROWS}"
    else:
        normalized = re.sub(r"\bLIMIT\s+(\d+)\b", lambda m: "LIMIT " + str(min(int(m.group(1)), MAX_ROWS)), normalized, flags=re.I)
    started = time.time()
    uri = f"file:{quote(str(DB_PATH))}?mode=ro"
    con = sqlite3.connect(uri, uri=True, timeout=5)
    con.row_factory = sqlite3.Row
    try:
        cur = con.execute(normalized, params)
        rows = [dict(r) for r in cur.fetchmany(MAX_ROWS)]
        logger.info("audit profile=%s tool=sql_query duration_ms=%d rows=%d", profile, int((time.time()-started)*1000), len(rows))
        return rows
    finally:
        con.close()


def _docs(profile: str = "Direction") -> list[tuple[str, str, str]]:
    chunks = []
    for path in sorted(Path(DOCS_DIR).glob("*.md")):
        if not document_allowed(profile, path.name):
            continue
        text = path.read_text(encoding="utf-8")
        sections = re.split(r"(?=^## )", text, flags=re.M)
        for section in sections:
            section = section.strip()
            if section:
                title = section.splitlines()[0].lstrip("# ")
                chunks.append((path.name, title, section))
    return chunks


def search_docs(question: str, threshold: float = 0.07, top_k: int = 3, profile: str = "Direction") -> list[dict]:
    """RAG léger TF-IDF avec seuil de pertinence. Hors sujet => liste vide."""
    started = time.time()
    chunks = _docs(profile)
    if not chunks:
        return []
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity
        corpus = [c[2] for c in chunks] + [question]
        vec = TfidfVectorizer(strip_accents="unicode", lowercase=True, ngram_range=(1, 2), sublinear_tf=True)
        matrix = vec.fit_transform(corpus)
        scores = cosine_similarity(matrix[-1], matrix[:-1]).ravel()
    except Exception:
        # Fallback autonome si scikit-learn n'est pas disponible.
        q = set(re.findall(r"\w+", question.casefold()))
        scores = []
        for _, _, body in chunks:
            words = set(re.findall(r"\w+", body.casefold()))
            scores.append(len(q & words) / max(1, len(q | words)))
    ranked = sorted(zip(scores, chunks), key=lambda x: x[0], reverse=True)
    out = []
    for score, (source, title, body) in ranked[:top_k]:
        if float(score) >= threshold:
            out.append({"source": f"docs/{source} — {title}", "score": round(float(score), 3), "content": body[:1800]})
    logger.info("audit profile=%s tool=search_docs duration_ms=%d rows=%d", profile, int((time.time()-started)*1000), len(out))
    return out


def detect_room_conflicts(profile: str, date: str | None = None) -> list[dict]:
    if profile not in ("Direction", "Planning", "Assistant pédagogique"):
        raise AccessDenied("Accès refusé à l'analyse du planning.")
    sql = """SELECT a.date, a.salle_id, a.heure_debut AS debut_a, a.heure_fin AS fin_a,
              b.heure_debut AS debut_b, b.heure_fin AS fin_b, a.id AS seance_a, b.id AS seance_b,
              ma.intitule AS module_a, mb.intitule AS module_b
              FROM seances a JOIN seances b ON a.date=b.date AND a.salle_id=b.salle_id AND a.id<b.id
              JOIN modules ma ON ma.id=a.module_id JOIN modules mb ON mb.id=b.module_id
              WHERE a.statut='prevue' AND b.statut='prevue' AND a.salle_id IS NOT NULL
              AND a.heure_debut < b.heure_fin AND a.heure_fin > b.heure_debut
              ORDER BY a.date,a.salle_id LIMIT 20"""
    rows = sql_query(profile, sql)
    if date:
        rows = [r for r in rows if r["date"] == date]
    return rows


def room_capacity_check(profile: str, room_id: str, headcount: int) -> dict:
    rows = sql_query(profile, "SELECT id, capacite, equipement FROM salles WHERE id=? LIMIT 1", (room_id,))
    if not rows:
        return {"ok": False, "message": "Salle inconnue."}
    cap = int(rows[0]["capacite"])
    return {"ok": headcount <= cap, "capacite": cap, "effectif": headcount,
            "message": "Capacité suffisante." if headcount <= cap else f"Dépassement de capacité : {headcount-cap} place(s)."}


def attendance_alerts(profile: str, month: str | None = None) -> list[dict]:
    if profile not in ("Direction", "Scolarité", "Assistant pédagogique"):
        raise AccessDenied("Accès refusé aux données d'assiduité.")
    # Seuls les comptes sont produits ; aucun motif détaillé n'est interrogé.
    sql = """SELECT a.etudiant_id, substr(a.date_signalement,1,7) AS mois,
       SUM(CASE WHEN a.type='absence' AND a.justificatif_statut!='valide' THEN 1
                WHEN a.type='retard' AND a.minutes_retard>30 THEN 1 ELSE 0 END)
       + CAST(SUM(CASE WHEN a.type='retard' AND COALESCE(a.minutes_retard,0)<=30 THEN 1 ELSE 0 END)/3 AS INTEGER)
       AS absences_non_justifiees
       FROM absences a GROUP BY a.etudiant_id, substr(a.date_signalement,1,7)
       HAVING absences_non_justifiees>=3 ORDER BY absences_non_justifiees DESC LIMIT 20"""
    rows = sql_query(profile, sql)
    return [r for r in rows if not month or r["mois"] == month]


def draft_message(profile: str, recipient_role: str, subject: str, body: str) -> dict:
    """Produit exclusivement un brouillon ; aucun mécanisme d'envoi n'existe."""
    if profile not in ("Direction", "Scolarité", "Ressources humaines", "Planning"):
        raise AccessDenied("Votre profil ne peut pas préparer ce type de brouillon.")
    return {"status": "BROUILLON — À VALIDER PAR UN HUMAIN", "destinataire_fonction": recipient_role,
            "objet": subject, "contenu": body, "sent": False}
