from . import main
from flask import render_template

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/projects")
def projects():
    return render_template("projects.html")

@main.route("/contacts")
def contacts():
    return render_template("contacts.html")

@main.route("/blogs")
def blogs():
    return render_template("blogs.html")

@main.route("/writeups")
def writeups():
    return render_template("writeups.html")

