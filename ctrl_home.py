"""
Esse arquivo é um exemplo de controller
"""

from flask import Blueprint, request, redirect, url_for, render_template, flash, session
from werkzeug.security import check_password_hash, generate_password_hash

from database import db
from models import User

bp = Blueprint(__name__, "HomeController")

@bp.route("/") # cria uma rota
def index(): # função que gerencia rota
    """ Página inicial"""
    if '_user_id' not in session:
        return redirect(url_for("auth.login"))
    
    return render_template("dashboard/index.html") # Renderiza um template

@bp.route("/dashboard") # cria uma rota
def dashboard(): # função que gerencia rota
    """ Painel de Vendas"""
    # if 'user' not in session:
    #     return redirect(url_for("auth.login"))
    import locale
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
    vendas: list = [
        {"mes":"Janeiro", "total":139519.19},
        {"mes":"Fevereiro", "total":15678.20},
        {"mes":"Marco", "total":12450.10},
        {"mes":"Abril", "total":23456.50},
        {"mes":"Maio", "total":18900.45},
        {"mes":"Junho", "total":67830.34},
        {"mes":"Julho", "total":234567.17},
        {"mes":"Agosto", "total":896542.60},
        {"mes":"Setembro", "total":204563.39},
        {"mes":"Outubro", "total":995100.90},
        {"mes":"Novenbro", "total":145789.56},
        {"mes":"Dezembro", "total":23456.36},
    ] # fim lista vendas 
    return render_template("dashboard/index.html", title="Painel de Vendas", vendas=vendas,locale=locale) # Renderiza um template
    