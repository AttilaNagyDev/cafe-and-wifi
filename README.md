# ☕️ Café & WiFi
![GitHub stars](https://img.shields.io/github/stars/AttilaNagyDev/cafe-and-wifi)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE.txt)


Welcome to Café & WiFi — the ultimate web app for coffee lovers, remote workers, and digital nomads! Find the best cafés in town, discover hidden gems, and share your favorite spots with the community. Whether you need strong WiFi, plenty of sockets, or just a cozy corner for your next caffeine fix, Café & WiFi has you covered!

## 🚀 What is Café & WiFi?

Café & WiFi is a Flask-powered web application that lets users browse, add, edit, and delete café listings. With a simple interface and powerful features, you’ll always know where to get your next cup — and what amenities to expect!

The backend uses Flask, SQLAlchemy, and Flask-Login for user management and database operations. The frontend is rendered with Jinja2 templates.

<img src="https://res.cloudinary.com/dguji3exb/image/upload/v1757089664/mfuw8q0jbk7lo9zcfvai.png" alt="Web App Screenshot in Chrome" width="700">

## ✨ Main Features

- Browse a curated list of cafés with details like location, amenities, seating, and coffee prices
- Search for cafés by location
- Get a random café suggestion for spontaneous adventures
- Register and log in securely with hashed passwords
- Flash messages for instant feedback


## 🛠️ CRUD Operations

- **Create:** Add new cafés to the database (requires login)
- **Read:** View all cafés, search by location, or get a random suggestion
- **Update:** Edit existing café details (requires login)
- **Delete:** Remove cafés from the list (requires login)

## 📦 Tech Stack

- Python & Flask
- SQLAlchemy ORM
- Flask-Login for user management
- WTForms for form handling
- HTML/CSS (Jinja2 templates)

## 🧑‍💻 Setup

1. Clone the repository
2. Install dependencies `pip install -r requirements.txt`
3. Set up the environment variable "APP_SECRET_KEY" for Flask (create a .env file or set it in your OS)
4. Run the app with main.py

<br>

---

Made with ❤️ and Python by [Attila Nagy](https://attilanagy.dev)