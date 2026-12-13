
from flask import Flask, render_template, request, redirect
# Slide 97 : importation de Flask et render_template.
# Slide 108 : request.form est utilisé pour récupérer les données du formulaire.
# Slide 109 : redirect permet de rediriger vers une autre route.

from flaskext.mysql import MySQL
# Slide 98 : importation du connecteur Flask-MySQL.

app = Flask(__name__)
# Slide 97 : création de l'application Flask.

mysql = MySQL()
# Slide 99 : création d'une instance du connecteur MySQL.


# Slide 101 : configuration des paramètres de connexion.

app.config["MYSQL_DATABASE_HOST"] = "localhost"
# Slide 101 : adresse du serveur MySQL.

app.config["MYSQL_DATABASE_USER"] = "root"
# Slide 101 : nom de l'utilisateur MySQL.

app.config["MYSQL_DATABASE_PASSWORD"] = "pass_root"
# Slide 101 : mot de passe MySQL.

app.config["MYSQL_DATABASE_DB"] = "db_persons"
# Slide 101 : nom de la base de données.

mysql.init_app(app)
# Slide 100 : initialisation du connecteur

@app.route("/")
# Slide 103 : création d'une route Flask pour récupérer les données.
def index():

    conn = mysql.connect()
    # Slide 103 : connexion à la base de données.

    cursor = conn.cursor()
    # Slide 103 : création d'un curseur pour exécuter les requêtes SQL.

    cursor.execute("SELECT id, nom, prenom, point FROM person")
    # Slide 103 : exécution d'une requête SQL SELECT 

    # Slide 112 : opération READ du CRUD

    data = cursor.fetchall()
    # Slide 103 : récupération de tous les résultats de la requête

    cursor.close()

    conn.close()

    lignes = len(data)
   

    totalPoints = sum(int(p[3] or 0) for p in data)
    

    return render_template(
        "index.html",
        data=data,
        lignes=lignes,
        points=totalPoints
    )
    # Slide 103 : render_template() permet d'envoyer les données
    
    # Slide 104 : utilisation de la variable data dans le template HTML



@app.route("/formAdd")
# Slide 97 : définition d'une route Flask.
def formAdd():
    return render_template("add.html")
    # Slide 103 : affichage d'un template HTML


@app.route("/addPerson", methods=["POST"])
# Slide 107 : le formulaire utilise POST pour envoyer les données.
# Slide 108 : route qui traite l'ajout d'une personne.
def addPerson():

    nom = request.form["valNom"]
    # Slide 108 : récupération de la valeur du champ nom du formulaire

    prenom = request.form["valPrenom"]
    # Slide 108 : récupération de la valeur du champ prénom

    point = request.form["valPoints"]
    # Slide 108 : récupération de la valeur du champ points

    conn = mysql.connect()
    # Slide 108 : connexion à la base de données

    cursor = conn.cursor()
    # Slide 108 : création du curseur.

    cursor.execute(
        "INSERT INTO person (nom, prenom, point) VALUES (%s, %s, %s)",
        (nom, prenom, point)
    )
    # Slide 108 : exécution d'une requête SQL INSERT.
    # Slide 112 : opération CREATE du CRUD.


    conn.commit()
    # Slide 108 : validation de l'insertion dans la base de données.

    cursor.close()
    conn.close()

    return redirect("/")
    # Slide 109 : redirection vers la page principale




@app.route("/formUpdate")
# Slide 97 : définition d'une route Flask.
def formUpdate():
    return render_template("update.html")
    # Slide 103 : affichage du formulaire HTML de modification.


@app.route("/updatePerson", methods=["POST"])
# Slide 107 : méthode POST pour envoyer les données du formulaire.
def updatePerson():

    id = request.form["valId"]

    nom = request.form["valNom"]
    # Slide 108 : récupération du nom.

    prenom = request.form["valPrenom"]
    # Slide 108 : récupération du prénom.

    point = request.form["valPoints"]
    # Slide 108 : récupération des points.

    conn = mysql.connect()
    # Slide 108 : connexion à la base de données.

    cursor = conn.cursor()
    # Slide 108 : création du curseur.

    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, point=%s WHERE id=%s",
        (nom, prenom, point, id)
    )
    # Slide 112 : opération UPDATE du CRUD.

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/")
    # Slide 109 : redirection vers la page principale.



@app.route("/formDelete")
# Slide 97 : définition d'une route Flask.
def formDelete():
    return render_template("delete.html")
    # Slide 103 : affichage du formulaire HTML de suppression.


@app.route("/deletePerson", methods=["POST"])
# Slide 107 : réception des données du formulaire avec POST
def deletePerson():

    id = request.form["valId"]
    # Slide 108 : récupération de l'identifiant 

    conn = mysql.connect()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM person WHERE id=%s",
        (id,)
    )
   
    # Slide 112 : opération DELETE du CRUD.

    conn.commit()
   

    cursor.close()
    conn.close()
    

    return redirect("/")
    # Slide 109 : retour à la page principale.


@app.route("/dataJson")
# Slide 97 : définition d'une route Flask.
def dataJson():

    conn = mysql.connect()
    # Slide 103 : connexion à la base de données.

    cursor = conn.cursor()
    # Slide 103 : création du curseur.

    cursor.execute("SELECT id, nom, prenom, point FROM person")
    # Slide 103 : requête SELECT pour lire les données

    rows = cursor.fetchall()
   

    cursor.close()
    conn.close()
    

    data = []
   

    for p in rows:
      

        personne = {
            "id": p[0],
            "nom": p[1],
            "prenom": p[2],
            "point": p[3]
        }
      

        data.append(personne)
        

    return render_template("dataJson.html", data=data)
    # Slide 104 : transmission des données au template HTML.


if __name__ == "__main__":
    app.run(debug=True, port=5000)
    # Slide 97 : lancement du serveur Flask.
    
