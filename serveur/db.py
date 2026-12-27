import sqlite3

def connexion():

    conn = sqlite3.connect("calscount.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


                    ########## LES TABLES ##########

#TABLE 1 :
def creer_table_repas():

    conn = connexion()

    conn.execute("""CREATE TABLE IF NOT EXISTS repas(
                    id INTEGER PRIMARY KEY,
                    date TEXT,
                    type TEXT)""")
    conn.commit()
    conn.close()


#TABLE 2 :
def creer_table_aliment():

    conn = connexion()

    conn.execute("""CREATE TABLE IF NOT EXISTS aliment(
                    id INTEGER PRIMARY KEY,
                    nom TEXT,
                    calories INTEGER,
                    proteines REAL,
                    glucides REAL,
                    lipides REAL,
                    fibres REAL)""")
    conn.commit()
    conn.close()


#TABLE 3 :
def creer_table_repas_aliment():

    conn = connexion()

    conn.execute("""CREATE TABLE IF NOT EXISTS repas_aliment(
                    id INTEGER PRIMARY KEY,
                    repas_id INTEGER NOT NULL,
                    aliment_id INTEGER NOT NULL,
                    quantite REAL,
                    FOREIGN KEY (repas_id) REFERENCES repas(id),
                    FOREIGN KEY (aliment_id) REFERENCES aliment(id))""")
    conn.commit()
    conn.close()


                    ########## LES INSERT ##########


#INSERT UN REPAS :
def ajouter_repas(date, type_repas):

    conn = connexion()

    conn.execute(
        "INSERT INTO repas(date, type) VALUES (?, ?)",
        (date, type_repas)
    )
    conn.commit()
    conn.close()


#INSERT UN ALIMENT AVEC SES MACROS :
def ajouter_aliment(aliment_nom, aliment_calories, aliment_proteines, aliment_glucides, aliment_lipides, aliment_fibres):

    conn = connexion()

    conn.execute(
        "INSERT INTO aliment(nom, calories, proteines, glucides, lipides, fibres) VALUES (?, ?, ?, ?, ?, ?)",
        (aliment_nom, aliment_calories, aliment_proteines, aliment_glucides, aliment_lipides, aliment_fibres)
    )
    conn.commit()
    conn.close()


#INSERT UN ALIMENT DANS UN REPAS :
def ajouter_repas_aliment(repas_id, aliment_id, quantite):

    conn = connexion()
    conn.execute(
        "INSERT INTO repas_aliment(repas_id, aliment_id, quantite) VALUES (?,?,?)",
        (repas_id, aliment_id, quantite)
    )
    conn.commit()
    conn.close()
    

#LE CALCULE DU TOTAL DU JOUR :
def total_du_jour(date):

    conn = connexion()
    ligne = conn.execute("""SELECT COALESCE (SUM(aliment.calories * repas_aliment.quantite) /100, 0) AS calories, 
                            COALESCE (SUM(aliment.proteines * repas_aliment.quantite) /100, 0) AS proteines,
                            COALESCE (SUM(aliment.glucides * repas_aliment.quantite) /100, 0) AS glucides,
                            COALESCE (SUM(aliment.lipides * repas_aliment.quantite) /100, 0) AS lipides
                            FROM repas_aliment
                            JOIN aliment ON aliment.id = repas_aliment.aliment_id
                            JOIN repas ON repas.id = repas_aliment.repas_id
                            WHERE repas.date = ?""", 
                            (date,)
    ).fetchone()

    conn.close()
    return dict(ligne)


# La liste des aliments pour la méthode GET("/aliments")
def lister_aliments():
    
    """ Le but de cette fonction est de lister chaque aliments et d'enregistrer dans un dict"""

    resultat = []

    conn = connexion()
    lignes = conn.execute("SELECT * FROM aliment").fetchall()
    conn.close()

    for ligne in lignes:
        resultat.append(dict(ligne))

    return resultat


#TEST
if __name__ == "__main__":

    creer_table_repas()
    creer_table_aliment()
    creer_table_repas_aliment()
    # ajouter_repas("2026-12-23", "dejeuner")
    # ajouter_aliment("riz", 130, 2.7, 28, 0.3, 0.4)
    # ajouter_repas_aliment(1, 1, 150)

    print(total_du_jour("2026-12-23"))

