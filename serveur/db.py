import sqlite3

def connexion():

    conn = sqlite3.connect("calscount.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def creer_table_repas():

    conn = connexion()

    conn.execute("""CREATE TABLE IF NOT EXISTS repas(
                    id INTEGER PRIMARY KEY,
                    date TEXT,
                    type TEXT)""")

    conn.commit()
    conn.close()


def creer_table_aliment():

    conn = connexion()

    conn.execute("""CREATE TABLE IF NOT EXISTS aliments(
                    id INTEGER PRIMARY KEY,
                    repas id INTEGER NOT NULL,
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


def ajouter_aliment(aliment):

    conn = connexion()

    conn.execute(
        "INSERT INTO aliment(nom, quantité, calories, proteines, glucides, lipides, fibres) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (aliment.nom, aliment.quantite, aliment.calories, aliment.proteines, aliment.glucides, aliment.lipides, aliment.fibres)
    )

    conn.commit()
    conn.close()


def ajouter_repas(repas):

    conn = connexion()

    conn.execute(
        "INSERT INTO repas(date, type) VALUES (?, ?, ?)",
        (repas.date, repas.type)
    )

    conn.commit()
    conn.close()

creer_table_repas()
ajouter_repas(23/12/2026)


