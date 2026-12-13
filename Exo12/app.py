
# Slide 100 : Importation des modules nécessaires
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

# Slide 101 : Création de l'application Flask
app = Flask(__name__)

#  slide 33 : Configuration de la connexion à la base MySQL
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'TON_MOT_DE_PASSE'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

#  slide 33 : Initialisation du connecteur MySQL
mysql = MySQL()
mysql.init_app(app)


# Slides 105-108 : Association de la route /formAdd à une fonction
@app.route('/formAdd')
def formAdd():

    # Slides 113-116 : Affichage du formulaire HTML
    return render_template('add.html')


# TP7, slide 33 : Route qui reçoit les données du formulaire
# Slide 132 : La méthode POST permet de récupérer les données envoyées
@app.route('/addPerson', methods=['POST'])
def addPerson():

    # Slide 132 : Récupération des valeurs envoyées par le formulaire
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    point = request.form['valPoints']

    # TP7, slide 33 : Ouverture de la connexion à MySQL
    conn = mysql.connect()

    # TP7, slide 33 : Création du curseur pour exécuter une requête SQL
    cursor = conn.cursor()

    
    cursor.execute(
        "INSERT INTO person (nom, prenom, point) VALUES (%s, %s, %s)",
        (nom, prenom, point)
    )

    #  slide 33 : Validation de l'insertion dans la base de données
    conn.commit()

   
    cursor.close()
    conn.close()

    
    return redirect('/formAdd')


# Slide 101 : Démarrage du serveur Flask sur le port 5000
if __name__ == '__main__':
    app.run(debug=True, port=5000)
