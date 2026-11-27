# Déploiement public gratuit — NEXA

Auteur : KOUAME KONAN · Projet individuel.

Le projet est préparé pour Render via `render.yaml` et `Procfile`. Hugging Face Spaces est exclu.

## Préparation GitHub
1. Créer un dépôt GitHub nommé `NEXA-KOUAME-KONAN`.
2. Décompresser le ZIP et placer le contenu du dossier `KOUAME_KONAN_Projet_Assistant` à la racine du dépôt.
3. Vérifier avant le push que `.env`, `.venv`, `__pycache__`, `.pytest_cache` et toute clé API sont absents.
4. Commit et push le code. Le fichier `.gitignore` exclut les secrets et caches.

## Création du service Render
1. Ouvrir https://render.com et se connecter.
2. Choisir **New → Web Service**.
3. Connecter le dépôt GitHub `NEXA-KOUAME-KONAN`.
4. Vérifier le runtime Python et les commandes :
   - Build : `pip install -r requirements.txt`
   - Start : `python ui.py`
5. Choisir l'offre gratuite disponible. Le manifeste `render.yaml` fournit la configuration.
6. Si une clé Anthropic autorisée a été fournie pour le projet, l'ajouter uniquement dans les variables d'environnement secrètes Render sous `ANTHROPIC_API_KEY`. Sinon, ne rien renseigner : le mode local déterministe fonctionne sans clé.
7. Lancer le déploiement et attendre le statut **Live**.
8. Ouvrir l'URL publique attribuée par Render (`https://...onrender.com`).

## Recette après déploiement
- Vérifier le chargement de la page.
- Tester les cinq profils et leurs restrictions.
- Exécuter une question SQL, une question documentaire, une question mixte, un refus et un brouillon.
- Tester les huit exemples cliquables et la réinitialisation.
- Copier l'URL réellement fournie dans `LISEZMOI.md` et dans le dossier PDF.

## Statut véridique
**Non déployé à ce stade.** La configuration et les fichiers de déploiement sont présents, mais la création du service et l'obtention d'une URL nécessitent une action authentifiée sur le compte Render de KOUAME KONAN. Aucune URL publique fictive n'est fournie. L'offre gratuite peut mettre le service en veille après inactivité ; vérifier les conditions affichées par Render au moment du déploiement.
