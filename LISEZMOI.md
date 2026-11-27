# NEXA Digital School — Assistant administratif IA

**Application en ligne : https://nexa-assistant-kouame-konan.onrender.com**  
**Dépôt GitHub : https://github.com/Cheikhcisse1/NEXA-KOUAME-KONAN**

**Auteur : KOUAME KONAN** · Projet individuel · M2 Data & IA · BC3

## 1. Objet
Prototype d'assistant administratif multi-thématique pour le personnel de NEXA Digital School. Il interroge la base SQLite fournie, recherche les procédures dans les documents métier et prépare des aides à l'action sans exécuter de décision ni envoyer de message.

## 2. Périmètre
Huit thématiques sont couvertes : étudiants, intervenants, planning, absences et retards, notes et évaluations, alternance et stages, demandes administratives, salles et matériel. Le périmètre individuel dépasse le minimum de six thématiques exigé.

## 3. Profils
Direction, Scolarité, Ressources humaines, Planning, Assistant pédagogique. Les habilitations sont appliquées côté Python dans `security.py` et `tools.py`, avant l'accès aux données. Les documents RAG sont aussi filtrés selon le profil.

## 4. Architecture
- `ui.py` : interface Gradio, profils, chat, historique et exemples.
- `agent.py` : routage, clarification, orchestration, boucle bornée et refus.
- `tools.py` : SQL en lecture seule, RAG TF-IDF, calculs et brouillons.
- `security.py` : contrôle d'accès et refus des demandes sensibles / injections.
- `llm_client.py` : client Anthropic facultatif avec tentatives limitées.
- `conversation.py` : historique borné.
- `prompts.py` : prompt système structuré en cinq sections.
- `config.py` : date métier, chemins, profils et limites.
- `generer_recette.py` : exécution des 15 scénarios et génération CSV/Markdown.

## 5. Installation locale
Python 3.11 recommandé.

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# macOS/Linux : source .venv/bin/activate
pip install -r requirements.txt
python ui.py
```
Ouvrir `http://127.0.0.1:7860`.

## 6. Tests et recette
```bash
python -m pytest -q
python generer_recette.py
```
La suite comprend au moins 15 tests, des tests avec faux LLM sans clé et des tests de droits. Le jeu de recette de 15 questions est fourni en CSV et Markdown. Exécuter `generer_recette.py` pour recalculer les résultats sur la base présente.

## 7. Déploiement
Un manifeste `render.yaml` et un `Procfile` sont fournis pour Render (Hugging Face Spaces exclu). Déployer le dépôt sur Render en choisissant le service Web et vérifier l'URL publique après démarrage. L'URL publique doit être ajoutée ici après déploiement : **https://nexa-assistant-kouame-konan.onrender.com** (offre gratuite Render : premier chargement d'environ 1 min après une période d'inactivité).

## 8. Sécurité et limites
Les données du kit sont fictives. Ne jamais déposer de données personnelles réelles ni de clé API dans le dépôt. Copier `.env.example` vers `.env` localement uniquement ; définir `ANTHROPIC_API_KEY` dans les variables secrètes de l'hébergeur. `.env` est ignoré par Git. SQL est limité à SELECT, lecture seule et 20 lignes. Les réponses importantes doivent être vérifiées. Les courriers sont des brouillons à valider par un humain. Aucun envoi automatique n'est implémenté.

## 9. Date et valeurs vides du kit
Date métier figée : lundi 7 décembre 2026. Salle vide = distanciel ; note vide = non saisie ; date de fin de contrat vide = contrat sans fin ; échéance prochaine vide = frais soldés ; visite tuteur vide = visite non réalisée ; date de traitement vide = demande non traitée.

## 10. Auteur
KOUAME KONAN — projet individuel.
