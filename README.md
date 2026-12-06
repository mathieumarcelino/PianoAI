# Piano AI

![Langage](https://img.shields.io/badge/Langage-Python-1d50de)
![Langage](https://img.shields.io/badge/Langage-JavaScript-1d50de)
![Framework](https://img.shields.io/badge/IA-TensorFlow-fa8925)
![Framework](https://img.shields.io/badge/Framework-React-fa8925)
![Taille](https://img.shields.io/badge/Taille-70Mo-f12222)
![Open Source](https://badges.frapsoft.com/os/v2/open-source.svg?v=103)

Génère une mélodie au piano grâce à un réseau de neurones (LSTM, TensorFlow), à partir de
quelques notes de départ, et la joue dans un site React.

Le projet est accessible en ligne sur **[piano.mathi3u.com](https://piano.mathi3u.com/)**.

<p align="center">
	<img src="resources/misc/thumbnail.png" width="750">
</p>

## 📋 Sommaire

* **[📋 Sommaire](#-sommaire)**
* **[🛠️ Installation](#%EF%B8%8F-installation)**
	* [📦 Dépendances](#-dépendances)
	* [🚀 Lancement](#-lancement)
* **[🙏 Crédits](#-crédits)**

## 🛠️ Installation

### 📦 Dépendances

Docker pour l'API (Python 3.7, TensorFlow 1.15 et le modèle de `model/`), Node ≥ 18 pour le site
(dossier `front/`)

```console
$ cd front && npm ci
```

### 🚀 Lancement

Lancer l'API, qui charge le modèle puis répond sur `/music/g/<notes>/<longueur>/<créativité>`

```console
$ docker compose up --build
```

Lancer le site, qui relaie les appels `/api` vers l'API locale

```console
$ cd front && npm start
```

Le site est alors accessible sur **[http://localhost:3000](http://localhost:3000)**.

Variante légère, sans TensorFlow : le dossier `lite/` sert des mélodies précalculées par le modèle
pour toutes les amorces de 3 notes jouées par le site

```console
$ cd lite && pip install -r requirements.txt
$ python app.py
```

## 🙏 Crédits

* [**Mathieu Marcelino**](https://github.com/mathieumarcelino) — créateur du projet.
