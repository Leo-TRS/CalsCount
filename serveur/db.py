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
                    repas_id INTEGER NOT NULL,
                    nom TEXT,
                    quantite REAL,
                    calories INTEGER,
                    proteines REAL,
                    glucides REAL,
                    lipides REAL,
                    fibres REAL,
                    FOREIGN KEY (repas_id) REFERENCES repas(id))""")

    conn.commit()
    conn.close()


#TABLE 3 :
def creer_table():
    pass


                    ########## LES INSTERT ##########


#INSERT UN ALIMENT AVEC SES MACROS :
def ajouter_aliment(repas_id, aliment_nom, aliment_quantite, aliment_calories, aliment_proteines, aliment_glucides, aliment_lipides, aliment_fibres):

    conn = connexion()

    conn.execute(
        "INSERT INTO aliment(repas_id, nom, quantite, calories, proteines, glucides, lipides, fibres) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (repas_id, aliment_nom, aliment_quantite, aliment_calories, aliment_proteines, aliment_glucides, aliment_lipides, aliment_fibres)
    )

    conn.commit()
    conn.close()


#INSERT UN REPAS :
def ajouter_repas(date, type_repas):

    conn = connexion()

    conn.execute(
        "INSERT INTO repas(date, type) VALUES (?, ?)",
        (date, type_repas)
    )

    conn.commit()
    conn.close()


#TEST
if __name__ == "__main__":

    creer_table_aliment()
    ajouter_aliment(1, "riz", 100, 110, 3, 50, 3, 2)


