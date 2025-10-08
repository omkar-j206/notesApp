# 📝 Flask Notes App

A simple yet powerful **Notes Management Web App** built with **Flask** and **SQLite**, featuring secure **user authentication**, **CRUD operations**, and a clean UI using **Bootstrap**.

Easily register, log in, and manage your personal notes — all stored locally in a lightweight database.

---

## 🚀 Features

✨ **User Authentication**

* Secure registration & login with password hashing
* Protected routes using Flask-Login

🗂️ **Notes Management**

* Add, edit, and delete personal notes
* Notes linked to individual user accounts

🎨 **Beautiful Interface**

* Clean and responsive UI using Bootstrap
* Simple navigation with intuitive layout

🪶 **Lightweight Stack**

* Built entirely with **Flask + SQLite** — no external dependencies like React or Node

---

## 🧱 Tech Stack

| Layer        | Technology                              |
| ------------ | --------------------------------------- |
| **Backend**  | Flask (Python)                          |
| **Database** | SQLite                                  |
| **Auth**     | Flask-Login + Werkzeug                  |
| **Frontend** | HTML, CSS (Bootstrap), Jinja2 Templates |

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/flask-notes-app.git
cd flask-notes-app
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate    # for Mac/Linux
venv\Scripts\activate       # for Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Initialize Database

```bash
python
>>> from app import db
>>> db.create_all()
>>> exit()
```

### 5️⃣ Run the App

```bash
flask run
```

Then open your browser and go to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 📸 Screenshots (optional)

> Add screenshots or GIFs of your login page, dashboard, and note editor for better presentation.

---

## 🧠 Folder Structure

```
flask-notes-app/
│
├── app.py
├── models.py
├── forms.py
├── database.db
│
├── static/
│   └── style.css
│
└── templates/
    ├── base.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    ├── add_note.html
    └── edit_note.html
```

---

## 🧩 Future Improvements

* 🔐 Add password reset option
* 🌙 Add dark/light mode toggle
* 🏷️ Add tags or categories for notes
* 📱 Improve mobile responsiveness

---

## 🧑‍💻 Author

**Omkar Jadhav**
Passionate about building clean, functional, and user-friendly web apps.
📬 [LinkedIn](https://linkedin.com) • [GitHub](https://github.com)

---

## ⭐ Support

If you like this project, don’t forget to **⭐ Star** the repository and share it with your friends!

---

**Made with ❤️ using Flask**
