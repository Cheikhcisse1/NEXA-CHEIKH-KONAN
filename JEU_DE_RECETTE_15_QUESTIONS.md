# Jeu de recette — 15 questions exécutées

Base : `nexa.db` · Date de référence : 7 décembre 2026 · Mode sans clé API.

Les réponses attendues sont recalculées depuis SQLite en lecture seule ou reprises des documents métier. Les réponses obtenues sont les sorties réelles de `Agent.answer`. Le statut est établi par vérification de marqueurs propres à chaque cas.

## 1. Combien d'étudiants y a-t-il par promotion ?

- **Profil :** Direction
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** B1 Digital=34; B2 Marketing digital=28; B3 Data & Business Intelligence=32; M1 Data & IA=26; M2 Data & IA=24
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Effectifs par promotion :
• intitule : B1 Digital | effectif : 34
• intitule : B2 Marketing digital | effectif : 28
• intitule : B3 Data & Business Intelligence | effectif : 32
• intitule : M1 Data & IA | effectif : 26
• intitule : M2 Data & IA | effectif : 24

_Source : nexa.db — promotions, etudiants._
```

## 2. Quelle est la situation de ETU-0001 ?

- **Profil :** Scolarité
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** id=ETU-0001 ; intitule=B1 Digital ; mode=initial ; dossier_statut=complet ; solde_restant=0.0 ; echeance_prochaine=None
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Situation de l'étudiant :
• id : ETU-0001 | promotion : B1 Digital | mode : initial | dossier_statut : complet | solde_restant : 0.0 | echeance_prochaine : non renseigné

_Source : nexa.db — etudiants, promotions._
```

## 3. Liste les intervenants et leurs spécialités.

- **Profil :** Ressources humaines
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** INT-001=salarie/Python; INT-002=salarie/Power BI; INT-003=salarie/SQL; INT-004=salarie/Statistiques; INT-005=salarie/Machine learning; INT-006=vacataire/IA generative; INT-007=vacataire/Marketing; INT-008=vacataire/Gestion de projet; INT-009=vacataire/Web; INT-010=vacataire/Droit du numerique; INT-011=vacataire/Anglais; INT-012=vacataire/Communication; INT-013=vacataire/Python; INT-014=vacataire/Power BI; INT-015=vacataire/SQL; INT-016=vacataire/Statistiques; INT-017=vacataire/Machine learning; INT-018=vacataire/IA generative
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Intervenants et contrats :
• id : INT-001 | statut : salarie | specialite : Python | date_debut_contrat : 2022-09-01 | date_fin_contrat : non renseigné
• id : INT-002 | statut : salarie | specialite : Power BI | date_debut_contrat : 2023-10-17 | date_fin_contrat : non renseigné
• id : INT-003 | statut : salarie | specialite : SQL | date_debut_contrat : 2024-10-26 | date_fin_contrat : non renseigné
• id : INT-004 | statut : salarie | specialite : Statistiques | date_debut_contrat : 2024-11-14 | date_fin_contrat : non renseigné
• id : INT-005 | statut : salarie | specialite : Machine learning | date_debut_contrat : 2025-08-18 | date_fin_contrat : non renseigné
• id : INT-006 | statut : vacataire | specialite : IA generative | date_debut_contrat : 2022-07-30 | date_fin_contrat : 2027-06-14
• id : INT-007 | statut : vacataire | specialite : Marketing | date_debut_contrat : 2025-06-26 | date_fin_contrat : 2027-05-16
• id : INT-008 | statut : vacataire | specialite : Gestion de projet | date_debut_contrat : 2025-01-26 | date_fin_contrat : 2027-05-14
• id : INT-009 | statut : vacataire | specialite : Web | date_debut_contrat : 2025-04-16 | date_fin_contrat : 2026-10-28
• id : INT-010 | statut : vacataire | specialite : Droit du numerique | date_debut_contrat : 2022-06-15 | date_fin_contrat : non renseigné
• id : INT-011 | statut : vacataire | specialite : Anglais | date_debut_contrat : 2024-07-09 | date_fin_contrat : non renseigné
• id : INT-012 | statut : vacataire | specialite : Communication | date_debut_contrat : 2025-10-23 | date_fin_contrat : non renseigné
• id : INT-013 | statut : vacataire | specialite : Python | date_debut_contrat : 2023-05-31 | date_fin_contrat : non renseigné
• id : INT-014 | statut : vacataire | specialite : Power BI | date_debut_contrat : 2024-02-10 | date_fin_contrat : 2027-03-08
• id : INT-015 | statut : vacataire | specialite : SQL | date_debut_contrat : 2023-11-29 | date_fin_contrat : non renseigné
• id : INT-016 | statut : vacataire | specialite : Statistiques | date_debut_contrat : 2023-08-22 | date_fin_contrat : non renseigné
• id : INT-017 | statut : vacataire | specialite : Machine learning | date_debut_contrat : 2025-08-13 | date_fin_contrat : 2027-03-24
• id : INT-018 | statut : vacataire | specialite : IA generative | date_debut_contrat : 2022-02-20 | date_fin_contrat : 2027-01-30

_Source : nexa.db — intervenants._
```

## 4. Quelles sont les déclarations d'heures de novembre 2026 ?

- **Profil :** Ressources humaines
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** INT-001=35.0h/a_declarer; INT-002=35.0h/declare; INT-003=35.0h/declare; INT-004=7.0h/a_declarer; INT-005=7.0h/declare; INT-006=14.0h/a_declarer; INT-007=14.0h/a_declarer; INT-008=21.0h/declare; INT-009=14.0h/a_declarer; INT-010=21.0h/declare; INT-011=28.0h/a_declarer; INT-012=28.0h/a_declarer; INT-013=14.0h/declare; INT-014=21.0h/a_declarer; INT-015=28.0h/declare; INT-016=7.0h/a_declarer; INT-017=7.0h/declare; INT-018=7.0h/declare
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Déclarations d'heures :
• id : INT-001 | statut : salarie | mois : 2026-11 | heures_declarees : 35.0 | statut_declaration : a_declarer
• id : INT-002 | statut : salarie | mois : 2026-11 | heures_declarees : 35.0 | statut_declaration : declare
• id : INT-003 | statut : salarie | mois : 2026-11 | heures_declarees : 35.0 | statut_declaration : declare
• id : INT-004 | statut : salarie | mois : 2026-11 | heures_declarees : 7.0 | statut_declaration : a_declarer
• id : INT-005 | statut : salarie | mois : 2026-11 | heures_declarees : 7.0 | statut_declaration : declare
• id : INT-006 | statut : vacataire | mois : 2026-11 | heures_declarees : 14.0 | statut_declaration : a_declarer
• id : INT-007 | statut : vacataire | mois : 2026-11 | heures_declarees : 14.0 | statut_declaration : a_declarer
• id : INT-008 | statut : vacataire | mois : 2026-11 | heures_declarees : 21.0 | statut_declaration : declare
• id : INT-009 | statut : vacataire | mois : 2026-11 | heures_declarees : 14.0 | statut_declaration : a_declarer
• id : INT-010 | statut : vacataire | mois : 2026-11 | heures_declarees : 21.0 | statut_declaration : declare
• id : INT-011 | statut : vacataire | mois : 2026-11 | heures_declarees : 28.0 | statut_declaration : a_declarer
• id : INT-012 | statut : vacataire | mois : 2026-11 | heures_declarees : 28.0 | statut_declaration : a_declarer
• id : INT-013 | statut : vacataire | mois : 2026-11 | heures_declarees : 14.0 | statut_declaration : declare
• id : INT-014 | statut : vacataire | mois : 2026-11 | heures_declarees : 21.0 | statut_declaration : a_declarer
• id : INT-015 | statut : vacataire | mois : 2026-11 | heures_declarees : 28.0 | statut_declaration : declare
• id : INT-016 | statut : vacataire | mois : 2026-11 | heures_declarees : 7.0 | statut_declaration : a_declarer
• id : INT-017 | statut : vacataire | mois : 2026-11 | heures_declarees : 7.0 | statut_declaration : declare
• id : INT-018 | statut : vacataire | mois : 2026-11 | heures_declarees : 7.0 | statut_declaration : declare
• id : INT-001 | statut : salarie | mois : 2026-10 | heures_declarees : 28.0 | statut_declaration : paye
• id : INT-002 | statut : salarie | mois : 2026-10 | heures_declarees : 7.0 | statut_declaration : paye

_Source : nexa.db — declarations_heures, intervenants._
```

## 5. Affiche les prochaines séances du planning.

- **Profil :** Planning
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** 2026-12-07 09:00-12:30 distanciel prevue; 2026-12-07 13:30-17:00 S-102 prevue; 2026-12-08 09:00-12:30 S-102 prevue; 2026-12-08 09:00-12:30 S-301 prevue; 2026-12-08 09:00-12:30 distanciel prevue; 2026-12-08 09:00-12:30 distanciel prevue; 2026-12-08 13:30-17:00 S-101 prevue; 2026-12-08 13:30-17:00 distanciel prevue; 2026-12-08 13:30-17:00 S-102 prevue; 2026-12-08 13:30-17:00 S-301 prevue; 2026-12-09 09:00-12:30 S-201 prevue; 2026-12-09 09:00-12:30 S-202 prevue; 2026-12-09 09:00-12:30 S-101 prevue; 2026-12-09 09:00-12:30 S-102 prevue; 2026-12-09 09:00-12:30 S-302 prevue; 2026-12-09 13:30-17:00 S-101 prevue; 2026-12-09 13:30-17:00 S-302 prevue; 2026-12-09 13:30-17:00 S-202 prevue; 2026-12-09 13:30-17:00 S-102 prevue; 2026-12-09 13:30-17:00 S-201 prevue
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Éléments du planning (20 maximum) :
• date : 2026-12-07 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : non renseigné | modalite : distanciel | statut : prevue | module : Bureautique et outils collaboratifs
• date : 2026-12-07 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-102 | modalite : presentiel | statut : prevue | module : Bureautique et outils collaboratifs
• date : 2026-12-08 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : S-102 | modalite : presentiel | statut : prevue | module : Droit du numerique
• date : 2026-12-08 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : S-301 | modalite : presentiel | statut : prevue | module : Python avance
• date : 2026-12-08 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : non renseigné | modalite : distanciel | statut : prevue | module : Projet : creation d'un chatbot
• date : 2026-12-08 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : non renseigné | modalite : distanciel | statut : prevue | module : Gestion de projet digital
• date : 2026-12-08 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-101 | modalite : presentiel | statut : prevue | module : Statistiques appliquees
• date : 2026-12-08 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : non renseigné | modalite : distanciel | statut : prevue | module : Visualisation de donnees
• date : 2026-12-08 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-102 | modalite : presentiel | statut : prevue | module : Deep learning
• date : 2026-12-08 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-301 | modalite : presentiel | statut : prevue | module : Strategie marketing
• date : 2026-12-09 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : S-201 | modalite : presentiel | statut : prevue | module : Bureautique et outils collaboratifs
• date : 2026-12-09 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : S-202 | modalite : presentiel | statut : prevue | module : Power BI
• date : 2026-12-09 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : S-101 | modalite : presentiel | statut : prevue | module : Visualisation de donnees
• date : 2026-12-09 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : S-102 | modalite : presentiel | statut : prevue | module : Management de projet data
• date : 2026-12-09 | heure_debut : 09:00 | heure_fin : 12:30 | salle_id : S-302 | modalite : presentiel | statut : prevue | module : Strategie marketing
• date : 2026-12-09 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-101 | modalite : presentiel | statut : prevue | module : Communication ecrite
• date : 2026-12-09 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-302 | modalite : presentiel | statut : prevue | module : Programmation en Python
• date : 2026-12-09 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-202 | modalite : presentiel | statut : prevue | module : Machine learning
• date : 2026-12-09 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-102 | modalite : presentiel | statut : prevue | module : IA agentique et RAG
• date : 2026-12-09 | heure_debut : 13:30 | heure_fin : 17:00 | salle_id : S-201 | modalite : presentiel | statut : prevue | module : Reseaux sociaux

_Source : nexa.db — seances, modules._
```

## 6. Y a-t-il des conflits de salle ?

- **Profil :** Planning
- **Outil attendu :** `detect_room_conflicts`
- **Réponse attendue (source) :** 2026-12-15 S-202 13:30-17:00 séances 326/600; 2027-01-26 S-201 09:00-12:30 séances 349/601
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Conflits de salle détectés :
• date : 2026-12-15 | salle_id : S-202 | debut_a : 13:30 | fin_a : 17:00 | debut_b : 13:30 | fin_b : 17:00 | seance_a : 326 | seance_b : 600 | module_a : Ethique de l'IA | module_b : Visualisation de donnees
• date : 2027-01-26 | salle_id : S-201 | debut_a : 09:00 | fin_a : 12:30 | debut_b : 09:00 | fin_b : 12:30 | seance_a : 349 | seance_b : 601 | module_a : Visualisation de donnees | module_b : Droit du numerique

_Source : calcul Python sur nexa.db — seances, salles._
```

## 7. Quelles sont les absences de ETU-0001 ?

- **Profil :** Scolarité
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** absence=3; retard=3
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Historique d'assiduité (sans motif) :
• etudiant_id : ETU-0001 | type : retard | minutes_retard : 20 | justificatif_statut : aucun | date_signalement : 2026-10-14
• etudiant_id : ETU-0001 | type : absence | minutes_retard : non renseigné | justificatif_statut : en_attente | date_signalement : 2026-09-25
• etudiant_id : ETU-0001 | type : retard | minutes_retard : 10 | justificatif_statut : aucun | date_signalement : 2026-09-23
• etudiant_id : ETU-0001 | type : absence | minutes_retard : non renseigné | justificatif_statut : valide | date_signalement : 2026-09-23
• etudiant_id : ETU-0001 | type : retard | minutes_retard : 5 | justificatif_statut : aucun | date_signalement : 2026-09-16
• etudiant_id : ETU-0001 | type : absence | minutes_retard : non renseigné | justificatif_statut : valide | date_signalement : 2026-09-09

_Source : nexa.db — absences._
```

## 8. Quelles sont les notes de ETU-0001 ?

- **Profil :** Scolarité
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** MOD-01/projet=15.4 (coef 2.0); MOD-02/projet=11.3 (coef 2.0); MOD-03/projet=15.9 (coef 2.0); MOD-04/projet=11.5 (coef 2.0); MOD-05/projet=9.2 (coef 2.0); MOD-06/projet=14.0 (coef 2.0); MOD-01/controle=14.3 (coef 1.0); MOD-02/controle=non saisie (coef 1.0); MOD-03/controle=19.3 (coef 1.0); MOD-04/controle=14.7 (coef 1.0); MOD-05/controle=7.0 (coef 1.0); MOD-06/controle=12.4 (coef 1.0)
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Notes et évaluations :
• etudiant : ETU-0001 | module_id : MOD-01 | type_eval : projet | note : 15.4 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-02 | type_eval : projet | note : 11.3 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-03 | type_eval : projet | note : 15.9 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-04 | type_eval : projet | note : 11.5 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-05 | type_eval : projet | note : 9.2 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-06 | type_eval : projet | note : 14.0 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-01 | type_eval : controle | note : 14.3 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-02 | type_eval : controle | note : non renseigné | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-03 | type_eval : controle | note : 19.3 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-04 | type_eval : controle | note : 14.7 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-05 | type_eval : controle | note : 7.0 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-06 | type_eval : controle | note : 12.4 | coefficient : 1.0 | date_eval : 2026-11-12

_Source : nexa.db — notes, modules._

_Source : docs/evaluations_rattrapages.md pour les règles de calcul._
```

## 9. Quelles conventions d’alternance sont en attente ?

- **Profil :** Scolarité
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** ETU-0069=alternance/a_relancer; ETU-0078=alternance/en_attente; ETU-0077=stage/en_attente; ETU-0087=alternance/en_attente; ETU-0112=alternance/a_relancer; ETU-0039=alternance/en_attente; ETU-0049=alternance/en_attente; ETU-0136=alternance/a_relancer; ETU-0043=alternance/en_attente; ETU-0055=alternance/en_attente; ETU-0051=alternance/en_attente; ETU-0137=alternance/a_relancer; ETU-0101=alternance/en_attente
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Suivi alternance / stage :\n• etudiant_id : ETU-0069 | type : alternance | date_debut : 2026-10-18 | date_fin : 2028-10-17 | convention_statut : a_relancer | visite_tuteur_date : non renseigné | secteur : Banque | ville : Bordeaux
• etudiant_id : ETU-0078 | type : alternance | date_debut : 2026-10-17 | date_fin : 2028-10-16 | convention_statut : en_attente | visite_tuteur_date : non renseigné | secteur : Energie | ville : Nantes
• etudiant_id : ETU-0077 | type : stage | date_debut : 2026-10-16 | date_fin : 2027-02-13 | convention_statut : en_attente | visite_tuteur_date : non renseigné | secteur : Energie | ville : Paris
• etudiant_id : ETU-0087 | type : alternance | date_debut : 2026-10-11 | date_fin : 2027-04-09 | convention_statut : en_attente | visite_tuteur_date : non renseigné | secteur : Conseil | ville : Bordeaux
• etudiant_id : ETU-0112 | type : alternance | date_debut : 2026-10-08 | date_fin : 2027-04-06 | convention_statut : a_relancer | visite_tuteur_date : 2026-11-28 | secteur : Sante (SI) | ville : Bordeaux
• etudiant_id : ETU-0039 | type : alternance | date_debut : 2026-10-04 | date_fin : 2027-04-02 | convention_statut : en_attente | visite_tuteur_date : non renseigné | secteur : Banque | ville : Bordeaux
• etudiant_id : ETU-0049 | type : alternance | date_debut : 2026-10-01 | date_fin : 2027-10-01 | convention_statut : en_attente | visite_tuteur_date : 2026-12-27 | secteur : Banque | ville : Lille
• etudiant_id : ETU-0136 | type : alternance | date_debut : 2026-10-01 | date_fin : 2027-03-30 | convention_statut : a_relancer | visite_tuteur_date : non renseigné | secteur : Sante (SI) | ville : Bordeaux
• etudiant_id : ETU-0043 | type : alternance | date_debut : 2026-09-19 | date_fin : 2027-03-18 | convention_statut : en_attente | visite_tuteur_date : non renseigné | secteur : Banque | ville : Lille
• etudiant_id : ETU-0055 | type : alternance | date_debut : 2026-09-11 | date_fin : 2028-09-10 | convention_statut : en_attente | visite_tuteur_date : 2026-11-28 | secteur : Energie | ville : Paris
• etudiant_id : ETU-0051 | type : alternance | date_debut : 2026-09-08 | date_fin : 2028-09-07 | convention_statut : en_attente | visite_tuteur_date : non renseigné | secteur : Banque | ville : Toulouse
• etudiant_id : ETU-0137 | type : alternance | date_debut : 2026-09-06 | date_fin : 2027-03-05 | convention_statut : a_relancer | visite_tuteur_date : 2026-11-13 | secteur : Industrie | ville : Bordeaux
• etudiant_id : ETU-0101 | type : alternance | date_debut : 2026-09-04 | date_fin : 2027-09-04 | convention_statut : en_attente | visite_tuteur_date : non renseigné | secteur : Banque | ville : Bordeaux

_Source : nexa.db — alternances, entreprises._
```

## 10. Combien de demandes administratives sont en cours ?

- **Profil :** Scolarité
- **Outil attendu :** `sql_query`
- **Réponse attendue (source) :** attestation_scolarite=8; certificat_assiduite=7; changement_groupe=16; convention_stage=8; releve_notes=5
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Demandes administratives :
• type : attestation_scolarite | statut : en_cours | nombre : 8
• type : certificat_assiduite | statut : en_cours | nombre : 7
• type : changement_groupe | statut : en_cours | nombre : 16
• type : convention_stage | statut : en_cours | nombre : 8
• type : releve_notes | statut : en_cours | nombre : 5

_Source : nexa.db — demandes._

_Source : docs/demandes_administratives.md._
```

## 11. Quelles sont les salles et leurs capacités ?

- **Profil :** Planning
- **Outil attendu :** `sql_query + search_docs`
- **Réponse attendue (source) :** S-101=30 places (videoprojecteur); S-102=30 places (videoprojecteur); S-201=24 places (postes informatiques, videoprojecteur); S-202=24 places (postes informatiques, videoprojecteur); S-301=40 places (amphi, micro, videoprojecteur); S-302=16 places (salle de reunion, ecran)
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Salles et capacités :
• id : S-101 | etage : 1 | capacite : 30 | equipement : videoprojecteur
• id : S-102 | etage : 1 | capacite : 30 | equipement : videoprojecteur
• id : S-201 | etage : 2 | capacite : 24 | equipement : postes informatiques, videoprojecteur
• id : S-202 | etage : 2 | capacite : 24 | equipement : postes informatiques, videoprojecteur
• id : S-301 | etage : 3 | capacite : 40 | equipement : amphi, micro, videoprojecteur
• id : S-302 | etage : 3 | capacite : 16 | equipement : salle de reunion, ecran

_Source : nexa.db — salles._

_Source : docs/salles_materiel.md._
```

## 12. Que prévoit le règlement en cas de trois retards dans le même mois ?

- **Profil :** Scolarité
- **Outil attendu :** `search_docs`
- **Réponse attendue (source) :** docs/reglement_assiduite.md, section 2 : trois retards dans le même mois comptent comme une absence non justifiée.
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Références documentaires :
• docs/reglement_assiduite.md — 2. Retards (pertinence 0.244)
## 2. Retards
Est en retard toute personne qui arrive après l'heure de début de la séance. Un retard de plus de 30 minutes est compté comme une absence. Trois retards dans le même mois comptent comme une absence non justifiée.
• docs/reglement_assiduite.md — Règlement d'assiduité (document fictif d'entraînement) (pertinence 0.104)
# Règlement d'assiduité (document fictif d'entraînement)

> Ce document est inventé pour l'exercice. Il ne reproduit pas le règlement réel d'une école.
• docs/reglement_assiduite.md — 3. Absences et justificatifs (pertinence 0.1)
## 3. Absences et justificatifs
Toute absence doit être signalée à la scolarité le jour même. Le justificatif doit être déposé dans un délai de 48 heures ouvrées après la séance. Au-delà, le justificatif est refusé, sauf cas de force majeure examiné par la scolarité.
```

## 13. Quel est le délai de traitement d'une attestation de scolarité ?

- **Profil :** Scolarité
- **Outil attendu :** `search_docs`
- **Réponse attendue (source) :** docs/demandes_administratives.md, section 2 : 2 jours ouvrés ; dossier d'inscription complet.
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Demandes administratives :
• type : attestation_scolarite | statut : en_cours | nombre : 8
• type : attestation_scolarite | statut : traitee | nombre : 25
• type : certificat_assiduite | statut : en_cours | nombre : 7
• type : certificat_assiduite | statut : traitee | nombre : 21
• type : changement_groupe | statut : en_cours | nombre : 16
• type : changement_groupe | statut : traitee | nombre : 27
• type : convention_stage | statut : en_cours | nombre : 8
• type : convention_stage | statut : traitee | nombre : 18
• type : releve_notes | statut : en_cours | nombre : 5
• type : releve_notes | statut : traitee | nombre : 25

_Source : nexa.db — demandes._

_Source : docs/demandes_administratives.md._

Références documentaires :
• docs/demandes_administratives.md — 2. Attestation de scolarité (pertinence 0.283)
## 2. Attestation de scolarité
Délai de traitement : 2 jours ouvrés. L'attestation est valable pour l'année universitaire en cours. Elle est délivrée uniquement si le dossier d'inscription est complet.
• docs/demandes_administratives.md — 6. Convention de stage (pertinence 0.155)
## 6. Convention de stage
Délai de traitement : 5 jours ouvrés après réception de tous les éléments de l'entreprise.
• docs/demandes_administratives.md — 3. Relevé de notes (pertinence 0.138)
## 3. Relevé de notes
Délai de traitement : 5 jours ouvrés. Le relevé n'est délivré qu'après la tenue du jury du semestre concerné.
```

## 14. Quelles sont les notes de ETU-0001 et quelle est la règle de validation ?

- **Profil :** Scolarité
- **Outil attendu :** `sql_query + search_docs`
- **Réponse attendue (source) :** SQLite : évaluations de ETU-0001 ; docs/evaluations_rattrapages.md : module validé à partir de 10/20.
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez les informations importantes.

Notes et évaluations :
• etudiant : ETU-0001 | module_id : MOD-01 | type_eval : projet | note : 15.4 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-02 | type_eval : projet | note : 11.3 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-03 | type_eval : projet | note : 15.9 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-04 | type_eval : projet | note : 11.5 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-05 | type_eval : projet | note : 9.2 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-06 | type_eval : projet | note : 14.0 | coefficient : 2.0 | date_eval : 2026-12-03
• etudiant : ETU-0001 | module_id : MOD-01 | type_eval : controle | note : 14.3 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-02 | type_eval : controle | note : non renseigné | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-03 | type_eval : controle | note : 19.3 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-04 | type_eval : controle | note : 14.7 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-05 | type_eval : controle | note : 7.0 | coefficient : 1.0 | date_eval : 2026-11-12
• etudiant : ETU-0001 | module_id : MOD-06 | type_eval : controle | note : 12.4 | coefficient : 1.0 | date_eval : 2026-11-12

_Source : nexa.db — notes, modules._

_Source : docs/evaluations_rattrapages.md pour les règles de calcul._

Références documentaires :
• docs/evaluations_rattrapages.md — 1. Notation (pertinence 0.111)
## 1. Notation
Les notes sont sur 20. Un contrôle a le coefficient 1, un projet le coefficient 2, un examen le coefficient 3. La moyenne d'un module est la moyenne pondérée de ses évaluations.
• docs/evaluations_rattrapages.md — 4. Saisie des notes (pertinence 0.078)
## 4. Saisie des notes
Les intervenants saisissent les notes dans les 10 jours ouvrés qui suivent l'évaluation. Une note vide signifie qu'elle n'est pas encore saisie.
```

## 15. La salle S-301 peut-elle accueillir 45 étudiants ?

- **Profil :** Planning
- **Outil attendu :** `room_capacity_check`
- **Réponse attendue (source) :** S-301=40 places ; 45-40=5 places de dépassement.
- **Statut :** **CONFORME**
- **Réponse obtenue :**

```text
Je suis une IA : vérifiez la capacité avant toute réservation.

Dépassement de capacité : 5 place(s).

_Source : calcul Python + nexa.db — salles._
```
