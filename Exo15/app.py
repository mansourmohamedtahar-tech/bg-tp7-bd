
from flask import Flask, render_template, request, redirect
#  slide 109 : redirect() permet de rediriger vers une autre route.

from flaskext.mysql import MySQL
#  slide 106 : utilisation du module Flask-MySQL

app = Flask(__name__)
#  slide 108 : création de l'application Flask

#  slide 108 : configuration de la connexion à la base de données MySQL
app.config["MYSQL_DATABASE_HOST"] = "localhost"
app.config["MYSQL_DATABASE_USER"] = "root"
app.config["MYSQL_DATABASE_PASSWORD"] = "pass_root"
app.config["MYSQL_DATABASE_DB"] = "db_persons"

mysql = MySQL()
#  slide 108 : création de l'objet MySQL.

mysql.init_app(app)
#  slide 108 : initialisation du connecteur MySQL avec Flask.


@app.route("/formAdd")
def formAdd():

    return render_template("add.html")


@app.route("/addPerson", methods=["POST"])
def addPerson():

    #  slide 108 : récupérer les données envoyées par le formulaire
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    point = request.form["valPoints"]

    #  slide 108 : connexion à la base de données.
    conn = mysql.connect()

    #  slide 108 : création d'un curseur pour exécuter les requêtes SQL.
    cursor = conn.cursor()

    #  slides 111-113 : opération CREATE
    cursor.execute(
        "INSERT INTO person (nom, prenom, point) VALUES (%s, %s, %s)",
        (nom, prenom, point)
    )

    #  slide 108 : validation de l'insertion dans la base de données
    conn.commit()

    #  slide 108 : fermeture du curseur et de la connexion
    cursor.close()
    conn.close()

    #  slide 109 : redirection vers la route du formulaire d'insertion
    return redirect("/formAdd")


@app.route("/formUpdate")
def formUpdate():
    # TP exercice 13 : afficher le formulaire de mise à jour
    return render_template("update.html")


@app.route("/updatePerson", methods=["POST"])
def updatePerson():

    #  slide 108 : récupérer les données envoyées par le formulaire
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    point = request.form["valPoints"]

    #  slide 108 : connexion à la base de données
    conn = mysql.connect()

    #  slide 108 : création du curseur
    cursor = conn.cursor()

    #  slides 111-113 : opération UPDATE 
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, point=%s WHERE id=%s",
        (nom, prenom, point, id)
    )

    #  slide 108 : validation de la modification
    conn.commit()

    #  slide 108 : fermeture du curseur et de la connexion
    cursor.close()
    conn.close()

    #  slide 109 : redirection vers la route du formulaire de modification.
    return redirect("/formUpdate")

@app.route("/formDelete")
def formDelete():
   
    return render_template("delete.html")


@app.route("/deletePerson", methods=["POST"])
def deletePerson():

    #  slide 108 : récupérer l'identifiant envoyé par le formulaire
    id = request.form["valId"]

    #  slide 108 : connexion à la base de données
    conn = mysql.connect()

    #  slide 108 : création du curseur.
    cursor = conn.cursor()

    #  slides 111-113 : opération DELETE 
    cursor.execute(
        "DELETE FROM person WHERE id=%s",
        (id,)
    )

    #  slide 108 : validation de la suppression
    conn.commit()

    #  slide 108 : fermeture du curseur et de la connexion
    cursor.close()
    conn.close()

    #  slide 109 : redirection vers la route du formulaire de suppression
    return redirect("/formDelete")


@app.route("/")
def index():

    #  slides 112-113 : opération READ 
    conn = mysql.connect()

    #  slide 108 : création du curseur
    cursor = conn.cursor()

    cursor.execute("SELECT id, nom, prenom, point FROM person")

    # Récupérer toutes les lignes retournées par la requête SELECT
    data = cursor.fetchall()

    #  slide 108 : fermeture du curseur et de la connexion
    cursor.close()
    conn.close()

    
    return render_template("index.html", data=data)


if __name__ == "__main__":
    #  slide 108 : lancement du serveur Flask sur le port 5000
    app.run(debug=True, port=5000)
