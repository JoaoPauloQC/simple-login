from flask import (
    render_template, request, redirect, url_for, flash,
    abort, jsonify, session, make_response
)
import requests
import hashlib
import re
from sqlalchemy.orm import sessionmaker, scoped_session
from werkzeug.security import generate_password_hash, check_password_hash

from src import app

app.secret_key = "chave_super_secreta_mude_isso"

# Array de usuários com nome, senha e perfil
USERS = [
    {
        'name': 'joao',
        'senha': 'senha',
        'perfil': 'admin'
    },
    {
        'name': 'maria',
        'senha': 'maria123',
        'perfil': 'usuario'
    },
    {
        'name': 'carlos',
        'senha': 'carlos456',
        'perfil': 'usuario'
    },
    {
        'name': 'ana',
        'senha': 'ana789',
        'perfil': 'gerente'
    }
]

# Array de produtos
PRODUTOS = [
    {
        'id': 1,
        'nome': 'Notebook Dell',
        'preco': 3500.00,
        'categoria': 'Eletrônicos'
    },
    {
        'id': 2,
        'nome': 'Mouse Logitech',
        'preco': 85.00,
        'categoria': 'Acessórios'
    },
    {
        'id': 3,
        'nome': 'Teclado Mecânico',
        'preco': 450.00,
        'categoria': 'Acessórios'
    },
    {
        'id': 4,
        'nome': 'Monitor LG 27"',
        'preco': 1200.00,
        'categoria': 'Eletrônicos'
    },
    {
        'id': 5,
        'nome': 'Webcam Full HD',
        'preco': 280.00,
        'categoria': 'Acessórios'
    },
    {
        'id': 6,
        'nome': 'Headset Gamer',
        'preco': 320.00,
        'categoria': 'Periféricos'
    },
    {
        'id': 7,
        'nome': 'SSD 1TB',
        'preco': 450.00,
        'categoria': 'Hardware'
    },
    {
        'id': 8,
        'nome': 'Cadeira Gamer',
        'preco': 890.00,
        'categoria': 'Mobília'
    }
]


@app.route("/", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        name = request.form.get("name")
        senha = request.form.get("senha")
        
        # Verificar se o usuário existe no array USERS
        user = next((u for u in USERS if u['name'] == name and u['senha'] == senha), None)
        
        if user:
            resp = make_response(redirect(url_for("index")))
            resp.set_cookie("logged")
            session['logged'] = name
            session['perfil'] = user['perfil']
            flash(f"Login realizado com sucesso! Bem-vindo {name}!", 'success')
            return resp
        else:
            flash("Nome e senha inválidos", 'error')
    
    return render_template("login.html")


@app.route("/home")
def index():
    if not session.get("logged"):
        flash("Você não está logado", "error")
        return redirect(url_for("login"))
    
    name = session['logged']
    perfil = session.get('perfil', 'usuario')
    
    return render_template("index.html", name=name, perfil=perfil, produtos=PRODUTOS)


@app.route("/logout", methods=["GET", "POST"])
def logout():
    resp = make_response(redirect(url_for("login")))
    session.clear()
    resp.delete_cookie("logged")
    flash("Logout realizado com sucesso", "info")
    return resp