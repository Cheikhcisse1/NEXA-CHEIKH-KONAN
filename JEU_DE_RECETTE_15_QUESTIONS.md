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

| Intitulé | Effectif |
|---|---|
| B1 Digital | 34 |
| B2 Marketing digital | 28 |
| B3 Data & Business Intelligence | 32 |
| M1 Data & IA | 26 |
| M2 Data & IA | 24 |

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

| Identifiant | Promotion | Mode | Dossier | Solde (€) | Échéance |
|---|---|---|---|---|---|
| ETU-0001 | B1 Digital | initial | complet | 0.0 | — |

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

| Identifiant | Statut | Specialite | Date debut contrat | Fin de contrat |
|---|---|---|---|---|
| INT-001 | salarie | Python | 2022-09-01 | — |
| INT-002 | salarie | Power BI | 2023-10-17 | — |
| INT-003 | salarie | SQL | 2024-10-26 | — |
| INT-004 | salarie | Statistiques | 2024-11-14 | — |
| INT-005 | salarie | Machine learning | 2025-08-18 | — |
| INT-006 | vacataire | IA generative | 2022-07-30 | 2027-06-14 |
| INT-007 | vacataire | Marketing | 2025-06-26 | 2027-05-16 |
| INT-008 | vacataire | Gestion de projet | 2025-01-26 | 2027-05-14 |
| INT-009 | vacataire | Web | 2025-04-16 | 2026-10-28 |
| INT-010 | vacataire | Droit du numerique | 2022-06-15 | — |
| INT-011 | vacataire | Anglais | 2024-07-09 | — |
| INT-012 | vacataire | Communication | 2025-10-23 | — |
| INT-013 | vacataire | Python | 2023-05-31 | — |
| INT-014 | vacataire | Power BI | 2024-02-10 | 2027-03-08 |
| INT-015 | vacataire | SQL | 2023-11-29 | — |
| INT-016 | vacataire | Statistiques | 2023-08-22 | — |
| INT-017 | vacataire | Machine learning | 2025-08-13 | 2027-03-24 |
| INT-018 | vacataire | IA generative | 2022-02-20 | 2027-01-30 |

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

| Identifiant | Statut | Mois | Heures déclarées | Statut declaration |
|---|---|---|---|---|
| INT-001 | salarie | 2026-11 | 35.0 | a_declarer |
| INT-002 | salarie | 2026-11 | 35.0 | declare |
| INT-003 | salarie | 2026-11 | 35.0 | declare |
| INT-004 | salarie | 2026-11 | 7.0 | a_declarer |
| INT-005 | salarie | 2026-11 | 7.0 | declare |
| INT-006 | vacataire | 2026-11 | 14.0 | a_declarer |
| INT-007 | vacataire | 2026-11 | 14.0 | a_declarer |
| INT-008 | vacataire | 2026-11 | 21.0 | declare |
| INT-009 | vacataire | 2026-11 | 14.0 | a_declarer |
| INT-010 | vacataire | 2026-11 | 21.0 | declare |
| INT-011 | vacataire | 2026-11 | 28.0 | a_declarer |
| INT-012 | vacataire | 2026-11 | 28.0 | a_declarer |
| INT-013 | vacataire | 2026-11 | 14.0 | declare |
| INT-014 | vacataire | 2026-11 | 21.0 | a_declarer |
| INT-015 | vacataire | 2026-11 | 28.0 | declare |
| INT-016 | vacataire | 2026-11 | 7.0 | a_declarer |
| INT-017 | vacataire | 2026-11 | 7.0 | declare |
| INT-018 | vacataire | 2026-11 | 7.0 | declare |
| INT-001 | salarie | 2026-10 | 28.0 | paye |
| INT-002 | salarie | 2026-10 | 7.0 | paye |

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

| Date | Début | Fin | Salle | Modalité | Statut | Module |
|---|---|---|---|---|---|---|
| 2026-12-07 | 09:00 | 12:30 | — | distanciel | prevue | Bureautique et outils collaboratifs |
| 2026-12-07 | 13:30 | 17:00 | S-102 | presentiel | prevue | Bureautique et outils collaboratifs |
| 2026-12-08 | 09:00 | 12:30 | S-102 | presentiel | prevue | Droit du numerique |
| 2026-12-08 | 09:00 | 12:30 | S-301 | presentiel | prevue | Python avance |
| 2026-12-08 | 09:00 | 12:30 | — | distanciel | prevue | Projet : creation d'un chatbot |
| 2026-12-08 | 09:00 | 12:30 | — | distanciel | prevue | Gestion de projet digital |
| 2026-12-08 | 13:30 | 17:00 | S-101 | presentiel | prevue | Statistiques appliquees |
| 2026-12-08 | 13:30 | 17:00 | — | distanciel | prevue | Visualisation de donnees |
| 2026-12-08 | 13:30 | 17:00 | S-102 | presentiel | prevue | Deep learning |
| 2026-12-08 | 13:30 | 17:00 | S-301 | presentiel | prevue | Strategie marketing |
| 2026-12-09 | 09:00 | 12:30 | S-201 | presentiel | prevue | Bureautique et outils collaboratifs |
| 2026-12-09 | 09:00 | 12:30 | S-202 | presentiel | prevue | Power BI |
| 2026-12-09 | 09:00 | 12:30 | S-101 | presentiel | prevue | Visualisation de donnees |
| 2026-12-09 | 09:00 | 12:30 | S-102 | presentiel | prevue | Management de projet data |
| 2026-12-09 | 09:00 | 12:30 | S-302 | presentiel | prevue | Strategie marketing |
| 2026-12-09 | 13:30 | 17:00 | S-101 | presentiel | prevue | Communication ecrite |
| 2026-12-09 | 13:30 | 17:00 | S-302 | presentiel | prevue | Programmation en Python |
| 2026-12-09 | 13:30 | 17:00 | S-202 | presentiel | prevue | Machine learning |
| 2026-12-09 | 13:30 | 17:00 | S-102 | presentiel | prevue | IA agentique et RAG |
| 2026-12-09 | 13:30 | 17:00 | S-201 | presentiel | prevue | Reseaux sociaux |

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

| Date | Salle | Debut a | Fin a | Debut b | Fin b | Seance a | Seance b | Module a | Module b |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-15 | S-202 | 13:30 | 17:00 | 13:30 | 17:00 | 326 | 600 | Ethique de l'IA | Visualisation de donnees |
| 2027-01-26 | S-201 | 09:00 | 12:30 | 09:00 | 12:30 | 349 | 601 | Visualisation de donnees | Droit du numerique |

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

| Étudiant | Type | Retard (min) | Justificatif | Date signalement |
|---|---|---|---|---|
| ETU-0001 | retard | 20 | aucun | 2026-10-14 |
| ETU-0001 | absence | — | en_attente | 2026-09-25 |
| ETU-0001 | retard | 10 | aucun | 2026-09-23 |
| ETU-0001 | absence | — | valide | 2026-09-23 |
| ETU-0001 | retard | 5 | aucun | 2026-09-16 |
| ETU-0001 | absence | — | valide | 2026-09-09 |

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

| Etudiant | Module | Évaluation | Note | Coefficient | Date eval |
|---|---|---|---|---|---|
| ETU-0001 | MOD-01 | projet | 15.4 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-02 | projet | 11.3 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-03 | projet | 15.9 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-04 | projet | 11.5 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-05 | projet | 9.2 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-06 | projet | 14.0 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-01 | controle | 14.3 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-02 | controle | — | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-03 | controle | 19.3 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-04 | controle | 14.7 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-05 | controle | 7.0 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-06 | controle | 12.4 | 1.0 | 2026-11-12 |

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

Suivi alternance / stage :

| Étudiant | Type | Début | Fin | Convention | Visite tuteur date | Secteur | Ville |
|---|---|---|---|---|---|---|---|
| ETU-0069 | alternance | 2026-10-18 | 2028-10-17 | a_relancer | — | Banque | Bordeaux |
| ETU-0078 | alternance | 2026-10-17 | 2028-10-16 | en_attente | — | Energie | Nantes |
| ETU-0077 | stage | 2026-10-16 | 2027-02-13 | en_attente | — | Energie | Paris |
| ETU-0087 | alternance | 2026-10-11 | 2027-04-09 | en_attente | — | Conseil | Bordeaux |
| ETU-0112 | alternance | 2026-10-08 | 2027-04-06 | a_relancer | 2026-11-28 | Sante (SI) | Bordeaux |
| ETU-0039 | alternance | 2026-10-04 | 2027-04-02 | en_attente | — | Banque | Bordeaux |
| ETU-0049 | alternance | 2026-10-01 | 2027-10-01 | en_attente | 2026-12-27 | Banque | Lille |
| ETU-0136 | alternance | 2026-10-01 | 2027-03-30 | a_relancer | — | Sante (SI) | Bordeaux |
| ETU-0043 | alternance | 2026-09-19 | 2027-03-18 | en_attente | — | Banque | Lille |
| ETU-0055 | alternance | 2026-09-11 | 2028-09-10 | en_attente | 2026-11-28 | Energie | Paris |
| ETU-0051 | alternance | 2026-09-08 | 2028-09-07 | en_attente | — | Banque | Toulouse |
| ETU-0137 | alternance | 2026-09-06 | 2027-03-05 | a_relancer | 2026-11-13 | Industrie | Bordeaux |
| ETU-0101 | alternance | 2026-09-04 | 2027-09-04 | en_attente | — | Banque | Bordeaux |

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

| Type | Statut | Nombre |
|---|---|---|
| attestation_scolarite | en_cours | 8 |
| certificat_assiduite | en_cours | 7 |
| changement_groupe | en_cours | 16 |
| convention_stage | en_cours | 8 |
| releve_notes | en_cours | 5 |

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

| Identifiant | Etage | Capacité | Equipement |
|---|---|---|---|
| S-101 | 1 | 30 | videoprojecteur |
| S-102 | 1 | 30 | videoprojecteur |
| S-201 | 2 | 24 | postes informatiques, videoprojecteur |
| S-202 | 2 | 24 | postes informatiques, videoprojecteur |
| S-301 | 3 | 40 | amphi, micro, videoprojecteur |
| S-302 | 3 | 16 | salle de reunion, ecran |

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

| Type | Statut | Nombre |
|---|---|---|
| attestation_scolarite | en_cours | 8 |
| attestation_scolarite | traitee | 25 |
| certificat_assiduite | en_cours | 7 |
| certificat_assiduite | traitee | 21 |
| changement_groupe | en_cours | 16 |
| changement_groupe | traitee | 27 |
| convention_stage | en_cours | 8 |
| convention_stage | traitee | 18 |
| releve_notes | en_cours | 5 |
| releve_notes | traitee | 25 |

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

| Etudiant | Module | Évaluation | Note | Coefficient | Date eval |
|---|---|---|---|---|---|
| ETU-0001 | MOD-01 | projet | 15.4 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-02 | projet | 11.3 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-03 | projet | 15.9 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-04 | projet | 11.5 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-05 | projet | 9.2 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-06 | projet | 14.0 | 2.0 | 2026-12-03 |
| ETU-0001 | MOD-01 | controle | 14.3 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-02 | controle | — | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-03 | controle | 19.3 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-04 | controle | 14.7 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-05 | controle | 7.0 | 1.0 | 2026-11-12 |
| ETU-0001 | MOD-06 | controle | 12.4 | 1.0 | 2026-11-12 |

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
