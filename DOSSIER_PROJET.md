# DOSSIER DE PROJET — NEXA DIGITAL SCHOOL

**Auteur : Cheikh KONAN** · Projet individuel · M2 Data & IA · BC3 / RNCP 41813  
**Version :** prototype pédagogique · **Date métier du kit :** lundi 7 décembre 2026  
**Application publique :** à compléter après déploiement Render (non publiée à ce stade).

## 1. Résumé
NEXA est un assistant administratif IA destiné aux cinq profils du personnel. Il combine les données fictives de `nexa.db` et les procédures des neuf documents métier. Le prototype couvre huit thématiques, applique les droits dans le code Python et prépare des aides à l'action sans modifier la base ni envoyer de message.

## 2. Périmètre fonctionnel
Huit thématiques : étudiants ; intervenants ; planning ; absences et retards ; notes et évaluations ; alternance et stages ; demandes administratives ; salles et matériel. Le minimum individuel de six thématiques est dépassé.

**Questions types par domaine :**
- Étudiants : effectifs par promotion ; situation d'un identifiant ETU ; dossiers incomplets.
- Intervenants : liste et spécialités ; contrats arrivant à échéance ; déclarations d'heures par mois.
- Planning : séances à venir ; conflits de salle ; recherche/contrôle de salle et capacité.
- Absences : historique par étudiant ; justificatifs en attente ; règles et seuils d'assiduité.
- Notes : notes d'un étudiant ; moyenne pondérée d'un module ; notes non saisies.
- Alternance : conventions en attente ; conventions à relancer ; suivi des visites de tuteur.
- Demandes : demandes en cours ; suivi par étudiant ; délais de procédure.
- Salles : capacités et équipements ; conflits ; contrôle d'effectif.

**Profils :** Direction, Scolarité, Ressources humaines, Planning, Assistant pédagogique. La matrice exacte des tables est définie dans `config.py` à partir de `docs/rgpd_acces_donnees.md`. Le profil choisi dans l'interface est un mécanisme de démonstration et non une authentification institutionnelle.

## 3. Architecture
`ui.py` (Gradio) → `agent.py` (routage et orchestration) → `security.py` (droits/refus) → `tools.py` (SQL/RAG/calculs/brouillons) → SQLite et `docs/`. `llm_client.py` fournit un accès Anthropic facultatif ; sans clé, le routage déterministe fonctionne. `conversation.py` borne l'historique. `prompts.py` structure le prompt en cinq parties : rôle, outils, données, règles, format.

Le parseur du plan JSON utilise une liste blanche de domaines. JSON mal formé ou indisponibilité du LLM déclenche le routeur lexical. La boucle est bornée à cinq tours. Les réponses affichent les sources utilisées.

## 4. Données et choix techniques
Le kit original est conservé sans altération : base SQLite à 12 tables (environ 4 200 lignes annoncées dans l'énoncé), script de génération et neuf documents métier. Les données sont fictives et pseudonymisées.

Date métier : **2026-12-07**. Sens des valeurs vides : `salle_id` vide = distanciel ; `note` vide = non saisie ; `date_fin_contrat` vide = contrat sans fin ; `echeance_prochaine` vide = frais soldés ; `visite_tuteur_date` vide = visite non réalisée ; `date_traitement` vide = demande non traitée.

SQL : connexion SQLite `mode=ro`, paramètres liés, SELECT seulement, tables autorisées par profil, maximum 20 lignes. RAG : TF-IDF sur sections Markdown, seuil de pertinence, source/section citée et filtrage documentaire par profil. Les calculs incluent détection de chevauchements de salles et contrôle de capacité. Les brouillons sont explicitement à valider par un humain.

## 5. Recette — questions 1 à 8
Les réponses attendues ont été recalculées depuis SQLite en lecture seule ou tirées des documents métier. Les réponses obtenues sont les sorties réelles de `Agent.answer`, exécutées localement sans clé API. Statut calculé par vérification de marqueurs propres au scénario.

| # | Question | Profil | Outil | Vérification |
|---:|---|---|---|---|
| 1 | Combien d'étudiants y a-t-il par promotion ? | Direction | sql_query | CONFORME |
| 2 | Quelle est la situation de ETU-0001 ? | Scolarité | sql_query | CONFORME |
| 3 | Liste les intervenants et leurs spécialités. | Ressources humaines | sql_query | CONFORME |
| 4 | Quelles sont les déclarations d'heures de novembre 2026 ? | Ressources humaines | sql_query | CONFORME |
| 5 | Affiche les prochaines séances du planning. | Planning | sql_query | CONFORME |
| 6 | Y a-t-il des conflits de salle ? | Planning | detect_room_conflicts | CONFORME |
| 7 | Quelles sont les absences de ETU-0001 ? | Scolarité | sql_query | CONFORME |
| 8 | Quelles sont les notes de ETU-0001 ? | Scolarité | sql_query | CONFORME |

## 6. Recette — questions 9 à 15
| # | Question | Profil | Outil | Vérification |
|---:|---|---|---|---|
| 9 | Quelles conventions d’alternance sont en attente ? | Scolarité | sql_query | CONFORME |
| 10 | Combien de demandes administratives sont en cours ? | Scolarité | sql_query | CONFORME |
| 11 | Quelles sont les salles et leurs capacités ? | Planning | sql_query + search_docs | CONFORME |
| 12 | Que prévoit le règlement en cas de trois retards dans le même mois ? | Scolarité | search_docs | CONFORME |
| 13 | Quel est le délai de traitement d'une attestation de scolarité ? | Scolarité | search_docs | CONFORME |
| 14 | Quelles sont les notes de ETU-0001 et quelle est la règle de validation ? | Scolarité | sql_query + search_docs | CONFORME |
| 15 | La salle S-301 peut-elle accueillir 45 étudiants ? | Planning | room_capacity_check | CONFORME |

Les réponses attendues détaillées, les réponses réellement obtenues et les critères de vérification figurent dans `JEU_DE_RECETTE_15_QUESTIONS.csv` et `.md`. Résultat d'exécution de la recette : **15/15 conformes** au moment de la génération. Rejouer `python generer_recette.py` pour recalculer les résultats.

## 7. Tests et difficultés
La suite `test_projet.py` comporte **44 tests**. Dernière exécution locale : **44 passed**. Elle inclut six tests de faux LLM sans clé, tests de panne/repli et JSON invalide, tests de droits sur les tables et les documents RAG, SQL read-only, plafond de 20 lignes, seuil RAG, question mixte, refus de prompt injection, brouillon et capacité.

Difficultés et solutions :
1. Risque d'accès indirect via les jointures : vérification des tables présentes après FROM/JOIN et droits avant exécution.
2. Fuite documentaire potentielle : filtrage des documents RAG par profil, en plus du contrôle SQL.
3. JSON mal formé : parseur défensif et repli lexical.
4. Conflits de salle : détection par chevauchement temporel et salle identique.
5. Panne du LLM : réponse déterministe de repli, message utilisateur sans trace Python.

## 8. IA responsable, déploiement, limites et contributions
L'interface annonce explicitement une IA. Les journaux ne stockent que profil, outil, durée et nombre de lignes, sans contenu des questions/réponses. Les motifs détaillés d'absence, données de santé et handicap sont refusés. Les messages sont des brouillons, aucun envoi n'est réalisé. La base est en lecture seule.

Les données sont fictives. Avec de vraies données : authentification institutionnelle, base légale, information des personnes, analyse d'impact si nécessaire, politique de conservation et hébergement conforme devront être définis. Les profils sélectionnables dans l'interface ne constituent pas une authentification réelle.

Déploiement : `render.yaml` et `Procfile` sont fournis pour Render ; Hugging Face Spaces n'est pas utilisé. **Le service n'a pas encore été créé ni publié** : l'URL publique doit être ajoutée dans `LISEZMOI.md` après déploiement et test externe. L'offre gratuite peut mettre le service en veille.

Limites : interprétation du langage naturel par règles et LLM facultatif ; données figées ; absence d'authentification ; résultats plafonnés à 20 lignes ; procédures fictives ; pas d'action d'écriture. Suites possibles : authentification SSO, journalisation centralisée sans contenu, tests de charge, monitoring, validation métier et sauvegardes.

**Contribution individuelle :** Cheikh KONAN — cadrage, conception, développement, tests, recette, documentation et préparation du déploiement (100 %).
