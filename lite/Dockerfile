# Utiliser l'image Python officielle comme base
FROM python:3.10-slim

# Définir le répertoire de travail dans le conteneur
WORKDIR /app

# Copier les fichiers nécessaires dans le conteneur
COPY . /app

# Installer les dépendances nécessaires
RUN pip install --no-cache-dir flask
RUN pip install --no-cache-dir flask-cors

# Exposer le port 8000
EXPOSE 8000

# Commande pour lancer l'application Flask
CMD ["python", "app.py"]
