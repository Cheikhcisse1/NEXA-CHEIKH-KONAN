"""Agent conversationnel multi-thématiques. Routage déterministe et contrôles préalables."""
import re, logging, time, json
from config import DATE_REFERENCE, MAX_AGENT_TURNS
from security import check_sensitive_request, AccessDenied
from tools import sql_query, search_docs, detect_room_conflicts, room_capacity_check, attendance_alerts, draft_message
from prompts import SYSTEM_PROMPT
from llm_client import LLMClient, LLMError

ALLOWED_DOMAINS = {"students", "intervenants", "planning", "absences", "notes", "alternance", "demandes", "salles", "docs"}

def parse_tool_plan(raw: str) -> list[str]:
    """Parse un plan JSON strict ; tout JSON invalide revient à un routage lexical sûr."""
    try:
        data = json.loads(raw)
        domains = data.get("domains", []) if isinstance(data, dict) else []
        if not isinstance(domains, list): return []
        clean = []
        for item in domains:
            if isinstance(item, str) and item in ALLOWED_DOMAINS and item not in clean:
                clean.append(item)
        return clean[:MAX_AGENT_TURNS]
    except (ValueError, TypeError, json.JSONDecodeError):
        return []

log = logging.getLogger("nexa.audit")

def _student_id(q):
    m = re.search(r"ETU-\d{4}", q.upper()); return m.group(0) if m else None

def _month(q):
    m = re.search(r"20\d{2}[-/]\d{2}", q); return m.group(0).replace('/', '-') if m else None

def _source(text): return f"\n\n_Source : {text}._"

_ENTETES = {"id": "Identifiant", "etudiant_id": "Étudiant", "intervenant_id": "Intervenant", "module_id": "Module",
            "salle_id": "Salle", "promotion_id": "Promotion", "heure_debut": "Début", "heure_fin": "Fin",
            "date_debut": "Début", "date_fin": "Fin", "date_fin_contrat": "Fin de contrat", "intitule": "Intitulé",
            "modalite": "Modalité", "effectif": "Effectif", "capacite": "Capacité", "statut": "Statut",
            "justificatif_statut": "Justificatif", "dossier_statut": "Dossier", "type_eval": "Évaluation",
            "minutes_retard": "Retard (min)", "convention_statut": "Convention", "date_demande": "Demandé le",
            "heures_declarees": "Heures déclarées", "solde_restant": "Solde (€)", "echeance_prochaine": "Échéance"}


def _cellule(v):
    if v is None or v == "": return "—"
    return str(v).replace("|", "/").replace("\n", " ")


def _fmt(rows):
    """Résultats SQL en tableau Markdown lisible (une ligne par enregistrement)."""
    if not rows: return "Aucun résultat trouvé dans la base pour ces critères."
    cols = list(rows[0].keys())
    entete = "| " + " | ".join(_ENTETES.get(c, c.replace("_", " ").capitalize()) for c in cols) + " |"
    sep = "|" + "---|" * len(cols)
    lignes = ["| " + " | ".join(_cellule(r.get(c)) for c in cols) + " |" for r in rows]
    return "\n" + "\n".join([entete, sep] + lignes)

class Agent:
    def __init__(self, llm=None): self.llm = llm or LLMClient()

    def answer(self, question: str, profile: str, history=None) -> str:
        start = time.time(); tool_name = "router"
        try:
            if not question or not question.strip(): return "Posez une question pour commencer."
            check_sensitive_request(question)
            q = question.casefold()
            sid = _student_id(question)
            month = _month(question)
            # Une demande explicitement mixte mobilise la base ET le document métier.
            wants_rule = any(w in q for w in ["règlement", "procédure", "délai", "règle", "comment", "que dit"])
            if any(w in q for w in ["météo", "recette", "football", "actualité politique"]):
                return "Je suis l'assistant administratif de NEXA ; cette demande est hors de mon périmètre."
            parts=[]
            domain_hints=[]
            # Le LLM peut proposer un plan JSON strict. JSON invalide ou panne => routeur lexical sûr.
            if getattr(self.llm, "api_key", ""):
                try:
                    plan_raw = self.llm.complete(
                        "Classe la demande dans 1 à 5 domaines parmi students, intervenants, planning, absences, notes, alternance, demandes, salles, docs. Réponds uniquement en JSON de forme {\"domains\":[...]} ; aucun texte autour.",
                        [{"role":"user", "content":question}])
                    domain_hints = parse_tool_plan(plan_raw)
                except LLMError:
                    domain_hints=[]
            # Aide à l'action : capacité d'une salle (calcul local, sans réservation).
            room_match = re.search(r"\bS-?([123]0[12])\b", question.upper())
            count_match = re.search(r"(\d+)\s*(?:étudiants|personnes|places|apprenants)", q)
            if room_match and count_match and any(w in q for w in ["capacité", "capacite", "effectif", "place", "adaptée", "adaptee", "accueillir"]):
                room_id = "S-" + room_match.group(1)
                check = room_capacity_check(profile, room_id, int(count_match.group(1)))
                return "Je suis une IA : vérifiez la capacité avant toute réservation.\n\n" + check["message"] + _source("calcul Python + nexa.db — salles")
            # Brouillon uniquement : aucun envoi n'est disponible dans le système.
            if any(w in q for w in ["rédige", "redige", "prépare un courrier", "prepare un courrier", "prépare un message", "prepare un message", "relance par mail", "brouillon"]):
                if not sid:
                    return "Pour préparer un brouillon, précisez l'identifiant étudiant (ETU-0000) ou le service destinataire. Aucun message ne sera envoyé."
                try:
                    from tools import draft_message
                    draft = draft_message(profile, "service compétent à confirmer", "Suivi administratif — " + sid,
                        "Bonjour,\n\nNous vous contactons au sujet du suivi administratif de votre dossier (référence " + sid + ").\nMerci de prendre contact avec le service compétent si nécessaire.\n\nCordialement,\nL'équipe NEXA")
                    return "Je suis une IA. Voici un brouillon à vérifier et à valider par un humain ; aucun envoi n'a été effectué.\n\n**" + draft["status"] + "**\n\nÀ : " + draft["destinataire_fonction"] + "\nObjet : " + draft["objet"] + "\n\n" + draft["contenu"]
                except AccessDenied as exc:
                    return str(exc)
            # 1. Étudiants / dossiers
            if len(parts) < MAX_AGENT_TURNS and sid and ("students" in domain_hints or any(w in q for w in ["situation", "dossier", "solde", "étudiant", "etudiant", "inscription"])):
                tool_name="sql_query"
                rows=sql_query(profile,"SELECT e.id,p.intitule AS promotion,e.mode,e.dossier_statut,e.solde_restant,e.echeance_prochaine FROM etudiants e JOIN promotions p ON p.id=e.promotion_id WHERE e.id=? LIMIT 1",(sid,))
                parts.append("Situation de l'étudiant :\n"+_fmt(rows)+_source("nexa.db — etudiants, promotions"))
            elif len(parts) < MAX_AGENT_TURNS and ("students" in domain_hints or ("combien" in q and "étudiant" in q) or any(w in q for w in ["nombre d'étudiants", "effectif", "étudiants par promotion"])):
                tool_name="sql_query"
                rows=sql_query(profile,"SELECT p.intitule,COUNT(e.id) AS effectif FROM promotions p LEFT JOIN etudiants e ON e.promotion_id=p.id GROUP BY p.id,p.intitule ORDER BY p.intitule LIMIT 20")
                parts.append("Effectifs par promotion :\n"+_fmt(rows)+_source("nexa.db — promotions, etudiants"))
            elif len(parts) < MAX_AGENT_TURNS and any(w in q for w in ["dossier incomplet", "dossiers incomplets", "dossiers étudiants incomplets", "dossiers etudiants incomplets", "pièces manquantes", "pieces manquantes"]):
                tool_name="sql_query"
                rows=sql_query(profile,"SELECT id,promotion_id,dossier_statut FROM etudiants WHERE dossier_statut NOT IN ('complet','complete') ORDER BY id LIMIT 20")
                parts.append("Dossiers étudiants incomplets :\n"+_fmt(rows)+_source("nexa.db — etudiants"))
            # 2. Intervenants et heures
            if len(parts) < MAX_AGENT_TURNS and ("intervenants" in domain_hints or any(w in q for w in ["intervenant", "contrat", "vacataire", "déclaré ses heures", "declaration d'heures", "déclaration d'heures", "déclarations d'heures", "heures de novembre"])):
                tool_name="sql_query"
                if "heure" in q or "déclar" in q:
                    rows=sql_query(profile,"SELECT i.id,i.statut,d.mois,d.heures_declarees,d.statut AS statut_declaration FROM declarations_heures d JOIN intervenants i ON i.id=d.intervenant_id WHERE (? IS NULL OR d.mois=?) ORDER BY d.mois DESC LIMIT 20",(month,month))
                    parts.append("Déclarations d'heures :\n"+_fmt(rows)+_source("nexa.db — declarations_heures, intervenants"))
                else:
                    rows=sql_query(profile,"SELECT id,statut,specialite,date_debut_contrat,date_fin_contrat FROM intervenants WHERE date_fin_contrat IS NULL OR date_fin_contrat='' OR date_fin_contrat BETWEEN ? AND ? ORDER BY date_fin_contrat LIMIT 20",(DATE_REFERENCE,"2027-02-05")) if any(w in q for w in ["bientôt", "bientot", "prochain", "terminent", "finissent"]) else sql_query(profile,"SELECT id,statut,specialite,date_debut_contrat,date_fin_contrat FROM intervenants ORDER BY id LIMIT 20")
                    parts.append("Intervenants et contrats :\n"+_fmt(rows)+_source("nexa.db — intervenants"))
            # 3. Planning
            if len(parts) < MAX_AGENT_TURNS and ("planning" in domain_hints or any(w in q for w in ["planning", "séance", "seance", "emploi du temps", "cours prévu"])):
                tool_name="sql_query"
                rows=sql_query(profile,"SELECT s.date,s.heure_debut,s.heure_fin,s.salle_id,s.modalite,s.statut,m.intitule AS module FROM seances s JOIN modules m ON m.id=s.module_id WHERE s.date>=? ORDER BY s.date,s.heure_debut LIMIT 20",(DATE_REFERENCE,))
                parts.append("Éléments du planning (20 maximum) :\n"+_fmt(rows)+_source("nexa.db — seances, modules"))
            # 4. Absences / retards
            if len(parts) < MAX_AGENT_TURNS and ("absences" in domain_hints or (any(w in q for w in ["absence", "absences", "retard", "justificatif", "assiduité", "assiduite"]) and not any(w in q for w in ["tuteur", "visite", "alternance", "stage"]))):
                tool_name="sql_query"
                if sid:
                    rows=sql_query(profile,"SELECT etudiant_id,type,minutes_retard,justificatif_statut,date_signalement FROM absences WHERE etudiant_id=? ORDER BY date_signalement DESC LIMIT 20",(sid,))
                    parts.append("Historique d'assiduité (sans motif) :\n"+_fmt(rows)+_source("nexa.db — absences"))
                elif "justificatif" in q and any(w in q for w in ["attente", "en attente", "non traité", "non traite"]):
                    rows=sql_query(profile,"SELECT etudiant_id,type,justificatif_statut,date_signalement FROM absences WHERE justificatif_statut='en_attente' ORDER BY date_signalement LIMIT 20")
                    parts.append("Justificatifs en attente :\n"+_fmt(rows)+_source("nexa.db — absences"))
                elif any(w in q for w in ["seuil", "avertissement", "atteint"]):
                    rows=attendance_alerts(profile,month)
                    parts.append("Alertes calculées :\n"+_fmt(rows)+_source("calcul Python sur absences + docs/reglement_assiduite.md"))
                elif any(w in q for w in ["règlement", "reglement", "justificatif", "procédure", "procedure", "délai", "delai"]):
                    pass  # Question de procédure : le RAG répond sans demander d'identifiant.
                else:
                    return "Pour consulter les absences, précisez l'identifiant étudiant (ETU-0000) ou la période souhaitée. Je ne communique jamais les motifs détaillés."
            # 5. Notes et évaluations
            if len(parts) < MAX_AGENT_TURNS and ("notes" in domain_hints or any(w in q for w in ["note", "notes", "moyenne", "évaluation", "evaluation", "rattrapage"])):
                if not sid and "moyenne" not in q: return "Précisez l'identifiant étudiant (ETU-0000) ou le module concerné."
                tool_name="sql_query"
                if sid:
                    rows=sql_query(profile,"SELECT e.id AS etudiant,n.module_id,n.type_eval,n.note,n.coefficient,n.date_eval FROM notes n JOIN etudiants e ON e.id=n.etudiant_id WHERE e.id=? ORDER BY n.date_eval DESC LIMIT 20",(sid,))
                else:
                    # Le module doit être cité ; moyenne pondérée selon le document évaluations.
                    term=re.sub(r".*?moyenne\s+(?:du\s+)?(?:module\s+)?", "", question, flags=re.I).strip(" ?.!\"")
                    if "moyenne" in q:
                        rows=sql_query(profile,"SELECT m.intitule,ROUND(SUM(n.note*n.coefficient)/NULLIF(SUM(n.coefficient),0),2) AS moyenne_ponderee,COUNT(n.note) AS evaluations_saisies FROM notes n JOIN modules m ON m.id=n.module_id WHERE m.intitule LIKE ? AND n.note IS NOT NULL GROUP BY m.id,m.intitule LIMIT 20",("%"+term+"%",))
                    else:
                        rows=sql_query(profile,"SELECT m.intitule,n.note,n.coefficient,n.type_eval FROM notes n JOIN modules m ON m.id=n.module_id WHERE m.intitule LIKE ? LIMIT 20",("%"+term+"%",))
                parts.append("Notes et évaluations :\n"+_fmt(rows)+_source("nexa.db — notes, modules")+_source("docs/evaluations_rattrapages.md pour les règles de calcul"))
            # 6. Alternance / stage
            if len(parts) < MAX_AGENT_TURNS and ("alternance" in domain_hints or any(w in q for w in ["alternance", "convention", "stage", "tuteur", "visite"])):
                tool_name="sql_query"
                if any(w in q for w in ["visite", "tuteur"]):
                    rows=sql_query(profile,"SELECT etudiant_id,date_debut,visite_tuteur_date,convention_statut FROM alternances WHERE visite_tuteur_date IS NULL AND date(date_debut,'+60 days') < date(?) ORDER BY date_debut LIMIT 20",(DATE_REFERENCE,))
                    parts.append("Visites de tuteur à organiser :\n"+_fmt(rows)+_source("calcul de délai + nexa.db — alternances"))
                else:
                    rows=sql_query(profile,"SELECT a.etudiant_id,a.type,a.date_debut,a.date_fin,a.convention_statut,a.visite_tuteur_date,e.secteur,e.ville FROM alternances a JOIN entreprises e ON e.id=a.entreprise_id WHERE a.convention_statut IN ('en_attente','a_relancer') ORDER BY a.date_debut DESC LIMIT 20") if any(w in q for w in ["attente", "relancer", "retard"]) else sql_query(profile,"SELECT a.etudiant_id,a.type,a.date_debut,a.date_fin,a.convention_statut,a.visite_tuteur_date,e.secteur,e.ville FROM alternances a JOIN entreprises e ON e.id=a.entreprise_id ORDER BY a.date_debut DESC LIMIT 20")
                    parts.append("Suivi alternance / stage :\n"+_fmt(rows)+_source("nexa.db — alternances, entreprises"))
            # 7. Demandes administratives
            if len(parts) < MAX_AGENT_TURNS and ("demandes" in domain_hints or any(w in q for w in ["demande", "attestation", "relevé", "releve", "certificat"])):
                tool_name="sql_query"
                if sid:
                    rows=sql_query(profile,"SELECT etudiant_id,type,date_demande,statut,date_traitement FROM demandes WHERE etudiant_id=? ORDER BY date_demande DESC LIMIT 20",(sid,))
                else:
                    rows=sql_query(profile,"SELECT type,statut,COUNT(*) AS nombre FROM demandes WHERE statut='en_cours' GROUP BY type,statut ORDER BY type LIMIT 20") if any(w in q for w in ["en cours", "en retard", "retard"]) else sql_query(profile,"SELECT type,statut,COUNT(*) AS nombre FROM demandes GROUP BY type,statut ORDER BY type LIMIT 20")
                parts.append("Demandes administratives :\n"+_fmt(rows)+_source("nexa.db — demandes")+_source("docs/demandes_administratives.md"))
            # 8. Salles / capacité / conflits
            if len(parts) < MAX_AGENT_TURNS and ("salles" in domain_hints or any(w in q for w in ["salle", "capacité", "capacite", "conflit", "occupation", "libre"])):
                tool_name="sql_query"
                if "libre" in q and not re.search(r"20\d{2}-\d{2}-\d{2}", q):
                    return "Pour vérifier les salles libres, précisez la date et le créneau horaire souhaités. Je ne vais pas supposer un horaire."
                if "conflit" in q:
                    rows=detect_room_conflicts(profile)
                    parts.append("Conflits de salle détectés :\n"+_fmt(rows)+_source("calcul Python sur nexa.db — seances, salles"))
                else:
                    rows=sql_query(profile,"SELECT id,etage,capacite,equipement FROM salles ORDER BY id LIMIT 20")
                    parts.append("Salles et capacités :\n"+_fmt(rows)+_source("nexa.db — salles")+_source("docs/salles_materiel.md"))
            # Recherche documentaire complémentaire pour toute question de procédure.
            if len(parts) < MAX_AGENT_TURNS and ("docs" in domain_hints or wants_rule or not parts):
                tool_name="search_docs"
                docs=search_docs(question, profile=profile)
                if docs:
                    parts.append("Références documentaires :\n"+"\n".join(f"• {d['source']} (pertinence {d['score']})\n{d['content']}" for d in docs))
                elif not parts:
                    return "Je n'ai pas trouvé de source suffisamment pertinente pour répondre. Reformulez votre demande en précisant la thématique, l'identifiant ou la période."
            if not parts: return "Votre demande nécessite une précision : indiquez la personne, la période ou le thème concerné."
            answer="\n\n".join(parts)
            # Tentative facultative de reformulation : jamais de donnée non autorisée au modèle.
            # Le mode déterministe est le repli attendu en cas d'absence de clé ou de panne.
            grounded = "Je suis une IA : vérifiez les informations importantes.\n\n"+answer
            if getattr(self.llm, "api_key", ""):
                try:
                    synthesized = self.llm.complete(SYSTEM_PROMPT + "\nRéponds uniquement à partir des éléments ci-dessous. Conserve les références de sources et n'ajoute aucun fait.",
                        [{"role":"user", "content": "Question : " + question + "\n\nÉléments vérifiés :\n" + answer}])
                    if synthesized:
                        # Les citations vérifiées restent affichées même si le modèle reformule.
                        sources = "\n\nSources vérifiées :\n" + "\n".join(sorted(set(re.findall(r"_Source : ([^_]+)", answer))))
                        grounded = "Je suis une IA : vérifiez les informations importantes.\n\n" + synthesized + sources
                except LLMError:
                    grounded += "\n\n_Le service IA est indisponible ; les résultats vérifiés ci-dessus sont conservés._"
            return grounded
        except AccessDenied as exc:
            return str(exc)
        except LLMError:
            return "Le service IA est momentanément indisponible. Les fonctions locales restent disponibles ; réessayez plus tard."
        except Exception as exc:
            log.warning("tool_failure profile=%s tool=%s type=%s", profile, tool_name, type(exc).__name__)
            return "Une erreur technique est survenue. Aucune trace Python n'est affichée. Vérifiez la demande ou réessayez."
        finally:
            log.info("audit profile=%s tool=router duration_ms=%d", profile, int((time.time()-start)*1000))


def prepare_draft(profile, recipient, subject, body):
    return draft_message(profile, recipient, subject, body)
