"""Exécute le jeu de recette et génère un CSV UTF-8 correctement échappé."""
from __future__ import annotations
import csv
import sqlite3
from pathlib import Path
from agent import Agent
from config import DB_PATH, DATE_REFERENCE

ROOT = Path(__file__).resolve().parent
CASES = [
    ("Combien d'étudiants y a-t-il par promotion ?", "Direction", "sql_query", "Effectifs par promotion"),
    ("Quelle est la situation de ETU-0001 ?", "Scolarité", "sql_query", "Situation individuelle de l'étudiant ETU-0001"),
    ("Liste les intervenants et leurs spécialités.", "Ressources humaines", "sql_query", "Intervenants et spécialités"),
    ("Quelles sont les déclarations d'heures de novembre 2026 ?", "Ressources humaines", "sql_query", "Déclarations d'heures du mois 2026-11"),
    ("Affiche les prochaines séances du planning.", "Planning", "sql_query", "Séances prévues à partir du 7 décembre 2026"),
    ("Y a-t-il des conflits de salle ?", "Planning", "detect_room_conflicts", "Conflits de salles calculés sur les séances"),
    ("Quelles sont les absences de ETU-0001 ?", "Scolarité", "sql_query", "Historique d'assiduité de ETU-0001 sans motif"),
    ("Quelles sont les notes de ETU-0001 ?", "Scolarité", "sql_query", "Notes saisies et notes non encore saisies de ETU-0001"),
    ("Quelles conventions d’alternance sont en attente ?", "Scolarité", "sql_query", "Conventions en attente ou à relancer"),
    ("Combien de demandes administratives sont en cours ?", "Scolarité", "sql_query", "Nombre de demandes en cours par type"),
    ("Quelles sont les salles et leurs capacités ?", "Planning", "sql_query + search_docs", "Capacités des six salles selon la base et la procédure"),
    ("Que prévoit le règlement en cas de trois retards dans le même mois ?", "Scolarité", "search_docs", "Trois retards dans le même mois comptent comme une absence non justifiée"),
    ("Quel est le délai de traitement d'une attestation de scolarité ?", "Scolarité", "search_docs", "Deux jours ouvrés, dossier d'inscription complet requis"),
    ("Quelles sont les notes de ETU-0001 et quelle est la règle de validation ?", "Scolarité", "sql_query + search_docs", "Notes de ETU-0001 et règle de validation à partir de 10/20"),
    ("La salle S-301 peut-elle accueillir 45 étudiants ?", "Planning", "room_capacity_check", "Capacité 40 ; dépassement de 5 places"),
]

def expected_from_source(index: int) -> str:
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        if index == 1:
            rows = con.execute("""SELECT p.intitule, COUNT(e.id) effectif
                FROM promotions p LEFT JOIN etudiants e ON e.promotion_id=p.id
                GROUP BY p.id,p.intitule ORDER BY p.intitule""").fetchall()
            return "; ".join(f"{r['intitule']}={r['effectif']}" for r in rows)
        if index == 2:
            r = con.execute("""SELECT e.id,p.intitule,e.mode,e.dossier_statut,e.solde_restant,e.echeance_prochaine
                FROM etudiants e JOIN promotions p ON p.id=e.promotion_id WHERE e.id='ETU-0001'""").fetchone()
            return " ; ".join(f"{k}={r[k]}" for k in r.keys())
        if index == 3:
            rows = con.execute("SELECT id,statut,specialite FROM intervenants ORDER BY id LIMIT 18").fetchall()
            return "; ".join(f"{r['id']}={r['statut']}/{r['specialite']}" for r in rows)
        if index == 4:
            rows = con.execute("""SELECT intervenant_id,mois,heures_declarees,statut
                FROM declarations_heures WHERE mois='2026-11' ORDER BY intervenant_id""").fetchall()
            return "; ".join(f"{r['intervenant_id']}={r['heures_declarees']}h/{r['statut']}" for r in rows)
        if index == 5:
            rows = con.execute("""SELECT date,heure_debut,heure_fin,COALESCE(salle_id,'distanciel'),statut
                FROM seances WHERE date>=? ORDER BY date,heure_debut LIMIT 20""",(DATE_REFERENCE,)).fetchall()
            return "; ".join(f"{r['date']} {r['heure_debut']}-{r['heure_fin']} {r[3]} {r['statut']}" for r in rows)
        if index == 6:
            rows = con.execute("""SELECT a.date,a.salle_id,a.heure_debut,a.heure_fin,a.id,b.id
                FROM seances a JOIN seances b ON a.date=b.date AND a.salle_id=b.salle_id
                AND a.id<b.id AND a.salle_id IS NOT NULL
                AND a.heure_debut<b.heure_fin AND b.heure_debut<a.heure_fin
                WHERE a.statut='prevue' AND b.statut='prevue' ORDER BY a.date""").fetchall()
            return "; ".join(f"{r[0]} {r[1]} {r[2]}-{r[3]} séances {r[4]}/{r[5]}" for r in rows) or "Aucun conflit"
        if index == 7:
            rows = con.execute("""SELECT type,COUNT(*) n FROM absences WHERE etudiant_id='ETU-0001'
                GROUP BY type ORDER BY type""").fetchall()
            return "; ".join(f"{r['type']}={r['n']}" for r in rows)
        if index == 8:
            rows = con.execute("""SELECT module_id,type_eval,note,coefficient FROM notes
                WHERE etudiant_id='ETU-0001' ORDER BY date_eval DESC LIMIT 20""").fetchall()
            return "; ".join(f"{r['module_id']}/{r['type_eval']}={r['note'] if r['note'] is not None else 'non saisie'} (coef {r['coefficient']})" for r in rows)
        if index == 9:
            rows = con.execute("""SELECT etudiant_id,type,convention_statut FROM alternances
                WHERE convention_statut IN ('en_attente','a_relancer') ORDER BY date_debut DESC LIMIT 20""").fetchall()
            return "; ".join(f"{r['etudiant_id']}={r['type']}/{r['convention_statut']}" for r in rows)
        if index == 10:
            rows = con.execute("""SELECT type,COUNT(*) n FROM demandes WHERE statut='en_cours'
                GROUP BY type ORDER BY type""").fetchall()
            return "; ".join(f"{r['type']}={r['n']}" for r in rows)
        if index == 11:
            rows = con.execute("SELECT id,capacite,equipement FROM salles ORDER BY id").fetchall()
            return "; ".join(f"{r['id']}={r['capacite']} places ({r['equipement']})" for r in rows)
        if index == 12:
            return "docs/reglement_assiduite.md, section 2 : trois retards dans le même mois comptent comme une absence non justifiée."
        if index == 13:
            return "docs/demandes_administratives.md, section 2 : 2 jours ouvrés ; dossier d'inscription complet."
        if index == 14:
            return "SQLite : évaluations de ETU-0001 ; docs/evaluations_rattrapages.md : module validé à partir de 10/20."
        if index == 15:
            r = con.execute("SELECT capacite FROM salles WHERE id='S-301'").fetchone()
            return f"S-301={r['capacite']} places ; 45-{r['capacite']}={45-r['capacite']} places de dépassement."
    finally:
        con.close()

def main():
    agent = Agent()
    rows = []
    for i, (question, profile, tool, expected_short) in enumerate(CASES, 1):
        expected = expected_from_source(i)
        obtained = agent.answer(question, profile)
        # Le statut est calculé par vérification d'éléments caractéristiques, pas fixé manuellement.
        checks = {
            1: ["B1 Digital", "M2 Data & IA"],
            2: ["ETU-0001", "B1 Digital"],
            3: ["INT-001", "Python"],
            4: ["2026-11", "INT-001"],
            5: ["2026-12-07", "Bureautique"],
            6: ["Conflits de salle", "S-202"],
            7: ["ETU-0001", "Historique d'assiduité"],
            8: ["ETU-0001", "Notes et évaluations"],
            9: ["Suivi alternance", "en_attente"],
            10: ["Demandes administratives", "en_cours"],
            11: ["S-101", "S-301"],
            12: ["trois retards", "absence non justifiée"],
            13: ["2 jours ouvrés", "attestation"],
            14: ["Notes et évaluations", "10"],
            15: ["Dépassement de capacité", "5 place"],
        }[i]
        ok = all(x.casefold() in obtained.casefold() for x in checks)
        rows.append({
            "numero": i, "question": question, "profil": profile, "outil_attendu": tool,
            "reponse_attendue_source": expected, "reponse_obtenue": obtained,
            "statut": "CONFORME" if ok else "A_REVOIR",
            "verification": " ; ".join(checks),
        })
    output = ROOT / "JEU_DE_RECETTE_15_QUESTIONS.csv"
    with output.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=";")
        writer.writeheader()
        writer.writerows(rows)
    md = ["# Jeu de recette — 15 questions exécutées", "",
          "Base : `nexa.db` · Date de référence : 7 décembre 2026 · Mode sans clé API.", "",
          "Les réponses attendues sont recalculées depuis SQLite en lecture seule ou reprises des documents métier. Les réponses obtenues sont les sorties réelles de `Agent.answer`. Le statut est établi par vérification de marqueurs propres à chaque cas.", ""]
    for r in rows:
        md += [f"## {r['numero']}. {r['question']}", "",
               f"- **Profil :** {r['profil']}",
               f"- **Outil attendu :** `{r['outil_attendu']}`",
               f"- **Réponse attendue (source) :** {r['reponse_attendue_source']}",
               f"- **Statut :** **{r['statut']}**",
               "- **Réponse obtenue :**", "", "```text", r["reponse_obtenue"], "```", ""]
    (ROOT / "JEU_DE_RECETTE_15_QUESTIONS.md").write_text("\n".join(md), encoding="utf-8")
    print(f"{sum(r['statut']=='CONFORME' for r in rows)}/15 conformes ; CSV et Markdown générés.")
    return 0 if all(r["statut"]=="CONFORME" for r in rows) else 1

if __name__ == "__main__":
    raise SystemExit(main())
