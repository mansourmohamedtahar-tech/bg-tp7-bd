@app.route("/formDelete")
def formDelete():
    
    return render_template("formDelete.html")



@app.route("/deletePerson", methods=["POST"])
def deletePerson():

    # slide 108 : récupération de l'identifiant envoyé par le formulaire.
    id = request.form["valId"]

    # slide 108 : connexion à la base de données
    conn = mysql.connect()

    # slide 108 : création du curseur
    cursor = conn.cursor()

    # slides 111-113 : opération DELETE
    cursor.execute(
        "DELETE FROM person WHERE id=%s",
        (id,)
    )

    # slide 108 : validation de la suppression
    conn.commit()

    # slide 108 : fermeture des ressources
    cursor.close()
    conn.close()

    # slide 109 : redirection vers le formulaire
    return redirect("/formDelete")
