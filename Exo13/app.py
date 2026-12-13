

from flask import Flask, render_template, request, redirect
# slide 109 : utilisation de redirect() 

from flaskext.mysql import MySQL
# slide 106 : utilisation du module flask_mysql

app = Flask(__name__)
# slide 108 : création de l'application Flask

# slide 108 : configuration de la connexion à la base de données
app.config["MYSQL_DATABASE_HOST"] = "localhost"
app.config["MYSQL_DATABASE_USER"] = "root"
app.config["MYSQL_DATABASE_PASSWORD"] = "pass_root"
app.config["MYSQL_DATABASE_DB"] = "db_persons"

mysql = MySQL()
# slide 108 : création de l'objet MySQL.

mysql.init_app(app)
# slide 108 : initialisation du connecteur avec l'application Flask


@app.route("/formAdd")
def formAdd():
    # TP exercice 12 : affichage du formulaire d'insertion
    return render_template("formAdd.html")


@app.route("/addPerson", methods=["POST"])
def addPerson():
    # slide 108 : récupération des données
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    point = request.form["valPoints"]

    # slide 108 : connexion à la base de données
    conn = mysql.connect()

    # slide 108 : création d'un curseur 
    cursor = conn.cursor()

    # slides 111-113 : opération CREATE (insertion).
    cursor.execute(
        "INSERT INTO person (nom, prenom, point) VALUES (%s, %s, %s)",
        (nom, prenom, point)
    )

    # slide 108 : validation de la requête avec commit().
    conn.commit()

    # slide 108 : fermeture du curseur et de la connexion.
    cursor.close()
    conn.close()

    # slide 109 : redirection vers le formulaire après l'insertion.
    return redirect("/formAdd")


if __name__ == "__main__":
    # slide 108 : lancement du serveur Flask.
    app.run(debug=True, port=5000)


@app.route("/formUpdate")
def formUpdate():
    # TP exercice 13 : affichage du formulaire de mise à jour
    return render_template("formUpdate.html")



@app.route("/updatePerson", methods=["POST"])
def updatePerson():

    # slide 108 : récupération des données du formulaire
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    point = request.form["valPoints"]

    # slide 108 : connexion à la base de données.
    conn = mysql.connect()

    # slide 108 : création du curseur
    cursor = conn.cursor()

    # slides 111-113 : opération UPDATE
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, point=%s WHERE id=%s",
        (nom, prenom, point, id)
    )

    # slide 108 : validation de la modification
    conn.commit()

    # slide 108 : fermeture des ressources
    cursor.close()
    conn.close()

    # slide 109 : redirection vers le formulaire
    return redirect("/formUpdate")

