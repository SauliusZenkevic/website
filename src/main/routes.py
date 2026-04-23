from . import main
from flask import render_template

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/contacts")
def contacts():
    return render_template("contacts.html")
