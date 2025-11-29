from flask import (
    render_template, request, redirect, url_for, flash,
    abort, jsonify, session
)
import requests
import hashlib
import re
from sqlalchemy.orm import sessionmaker, scoped_session
from werkzeug.security import generate_password_hash, check_password_hash


from src import app
from flask import (
    render_template, request, redirect, url_for, flash, session
,make_response
)


@app.route("/", methods=["POST","GET"])
def login():
    if request.method == "POST":
        name = request.form.get("name")
        senha = request.form.get("senha")
        if name == 'joao':
            if senha == 'senha':
                resp = make_response(redirect(url_for("index",name=name)))
                resp.set_cookie("logged",name)
                return resp
    
    flash("Nome e senha inválidos")
    return render_template("login.html")

@app.route("/home/<name>")
def index(name):
    return render_template("index.html",name=name)