from __future__ import annotations

import os
from typing import Optional

from flask import Flask, render_template, redirect, url_for, flash, request, abort
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

from models import db, User, Note
from forms import RegisterForm, LoginForm, NoteForm


# Application Factory (simple single-file init for this project size)
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-me')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id: str) -> Optional[User]:
    return db.session.get(User, int(user_id))


# Ensure database and tables exist at startup (Flask 3 compatible)
with app.app_context():
    db.create_all()


# Routes

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    form = RegisterForm()
    if form.validate_on_submit():
        existing = User.query.filter_by(username=form.username.data).first()
        if existing:
            flash('Username already exists. Please choose another.', 'warning')
            return render_template('register.html', form=form)
        hashed = generate_password_hash(form.password.data)
        user = User(username=form.username.data, password=hashed)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful. Please log in.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash('Logged in successfully.', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('dashboard'))
        flash('Invalid username or password.', 'danger')
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    query = request.args.get('q', '').strip()
    notes_query = Note.query.filter_by(user_id=current_user.id)
    if query:
        like = f"%{query}%"
        notes_query = notes_query.filter((Note.title.ilike(like)) | (Note.content.ilike(like)))
    notes = notes_query.order_by(Note.date_created.desc()).all()
    return render_template('dashboard.html', notes=notes, q=query)


@app.route('/add', methods=['GET', 'POST'])
@login_required
def add_note():
    form = NoteForm()
    if form.validate_on_submit():
        note = Note(title=form.title.data, content=form.content.data, user_id=current_user.id)
        db.session.add(note)
        db.session.commit()
        flash('Note added.', 'success')
        return redirect(url_for('dashboard'))
    return render_template('add_note.html', form=form)


@app.route('/edit/<int:note_id>', methods=['GET', 'POST'])
@login_required
def edit_note(note_id: int):
    note = db.session.get(Note, note_id)
    if note is None or note.user_id != current_user.id:
        abort(404)

    form = NoteForm(obj=note)
    if form.validate_on_submit():
        note.title = form.title.data
        note.content = form.content.data
        db.session.commit()
        flash('Note updated.', 'success')
        return redirect(url_for('dashboard'))
    return render_template('edit_note.html', form=form, note=note)


@app.route('/delete/<int:note_id>', methods=['POST'])
@login_required
def delete_note(note_id: int):
    note = db.session.get(Note, note_id)
    if note is None or note.user_id != current_user.id:
        abort(404)

    db.session.delete(note)
    db.session.commit()
    flash('Note deleted.', 'info')
    return redirect(url_for('dashboard'))


if __name__ == '__main__':
    # For local development on Windows, enable reloader and debug
    app.run(debug=True)
