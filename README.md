# TP3 – Analyse des exoplanètes

Projet d'analyse exploratoire des exoplanètes réalisé avec Python.

## Contenu du dépôt

- `tp3_khechai-darine.ipynb` : notebook d'analyse.
- `rapport_TP3.pdf` : rapport PDF.
- `dictionnaire_exoplanetes.csv` : dictionnaire des variables.
- `app.py` : application interactive Streamlit (Dashboard).
- `requirements.txt` : dépendances Python.
- `LICENSE` : licence MIT.

## Lancer le Dashboard en local

1. Installer Python 3.9 ou une version ultérieure.
2. Ouvrir un terminal dans le dossier du projet.
3. Installer les dépendances :

   ```bash
   pip install -r requirements.txt
   ```

4. Démarrer l'application :

   ```bash
   streamlit run app.py
   ```

5. Ouvrir l'adresse locale indiquée par Streamlit (habituellement `http://localhost:8501`).

## Déployer le Dashboard

1. Créer un dépôt GitHub et téléverser tous les fichiers de ce dossier.
2. Ouvrir [Streamlit Community Cloud](https://share.streamlit.io/) et se connecter avec GitHub.
3. Choisir **New app**, sélectionner le dépôt, la branche et `app.py` comme fichier principal.
4. Lancer le déploiement. Une fois terminé, copier l'URL publique de l'application dans le champ **Dashboard link (optional)**.

## Source de données du Dashboard

L'application charge les données `planets.csv` depuis le dépôt public `seaborn-data` au démarrage. Une connexion Internet est donc nécessaire لتشغيل الـ Dashboard.
