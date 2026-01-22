
from flask import Flask, render_template, request, redirect, session
import random

app = Flask(__name__)
app.secret_key = "spy-secret"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        players = request.form.getlist("players")
        players = [p for p in players if p.strip()]
        session["players"] = players
        session["spy"] = random.choice(players)
        session["current"] = 0
        return redirect("/pass")
    return render_template("index.html")

@app.route("/pass")
def pass_phone():
    players = session["players"]
    i = session["current"]
    return render_template("pass.html", player=players[i], index=i+1, total=len(players))

@app.route("/reveal")
def reveal():
    players = session["players"]
    spy = session["spy"]
    i = session["current"]
    role = "SPY 😈" if players[i] == spy else "CIVILIAN 🙂"
    return render_template("reveal.html", role=role)

@app.route("/next")
def next_player():
    session["current"] += 1
    if session["current"] >= len(session["players"]):
        return render_template("end.html")
    return redirect("/pass")

if __name__ == "__main__":
    app.run(debug=True)
