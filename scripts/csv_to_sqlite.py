#!/usr/bin/python3
import csv
import sqlite3
from decimal import Decimal
from datetime import datetime

def parse_autoritate(autoritate: str):
    found = autoritate.find(" ")
    return { "cod_fiscal": autoritate[:found], "nume": autoritate[found + 1:] }

def parse_ofertant(ofertant: str):
    found = ofertant.find(" ")
    id = ofertant[:found]
    ofertant = ofertant[found + 1:]
    if id == "RO":
        found = ofertant.find(" ")
        id = id + " " + ofertant[:found]
        ofertant = ofertant[found + 1:]
    return { "cod_fiscal": id, "nume": ofertant }

def parse_valoare(val: str):
    return Decimal(val.replace(",", "."))

def parse_cpv(cpv: str):
    tmp = str(cpv).split(" - ")
    return { "cod": tmp[0], "nume": tmp[1] }

def parse_data(data: str):
    return datetime.strptime(data, "%d.%m.%Y %H:%M")

def create_structure(db: sqlite3.Connection):
    cur = db.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS items (
        name TEXT,
        price REAL,
        quantity INTEGER
    )
    """)
    db.commit()

clienti = {}
cpv = {}
stari = {}

def load(db):
    crs = db.cursor()
    global clienti
    global cpv
    global stari
    clienti = dict(crs.execute("select cod_fiscal, id from Clienti"))
    cpv = dict(crs.execute("select cod, id from CPV"))
    stari = dict(crs.execute("select nume, id from Stari"))

def insert_client(db: sqlite3.Connection, client):
    cod_fiscal = client["cod_fiscal"]
    if cod_fiscal not in clienti:
        crs = db.cursor()
        crs.execute("insert into Clienti ( cod_fiscal, nume ) values ( ?, ? )", ( cod_fiscal, client["nume"] ))
        crs.execute("select id from Clienti where cod_fiscal = ?", ( cod_fiscal, ))
        clienti[cod_fiscal] = crs.fetchone()[0]
    return clienti[cod_fiscal]

def insert_cpv(db: sqlite3.Connection, c):
    cod = c["cod"]
    if cod not in cpv:
        crs = db.cursor()
        crs.execute("insert into CPV ( cod, nume ) values ( ?, ? )", ( cod, c["nume"] ))
        crs.execute("select id from CPV where cod = ?", ( cod, ))
        cpv[cod] = crs.fetchone()[0]
    return cpv[cod]

def insert_stare(db: sqlite3.Connection, stare):
    if stare not in stari:
        crs = db.cursor()
        crs.execute("insert into Stari ( nume ) values ( ? )", ( stare, ))
        crs.execute("select id from Stari where nume = ?", ( stare, ))
        stari[stare] = crs.fetchone()[0]
    return stari[stare]


def parse_file(file: str, db: sqlite3.Connection):
    first_line = True
    crs = db.cursor()
    with open(file, newline="") as f:  # omit newline="" in Python 2
        reader = csv.reader(f)
        for row in reader:
            if first_line:
                first_line = False
                continue
            id = row[0]
            denumire = row[1]
            autoritate = parse_autoritate(row[2])
            ofertant = parse_ofertant(row[3])
            valoare_estimata = parse_valoare(row[4])
            valoare_achizitie = parse_valoare(row[5])
            cpv = parse_cpv(row[6])
            data_publicare = parse_data(row[7])
            stare = row[8]
            data_finalizare = parse_data(row[7])

            #print(id)
            #print(denumire)
            #print(autoritate)
            #print(ofertant)
            #print(valoare_estimata)
            #print(valoare_achizitie)
            #print(cpv)
            #print(data_publicare)
            #print(stare)
            #print(data_finalizare)
            #print("")
            autoritate_id = insert_client(db, autoritate)
            ofertant_id = insert_client(db, ofertant)
            cpv_id = insert_cpv(db, cpv)
            stare_id = insert_stare(db, stare)
            sql_insert = \
                "insert into Achizitii ( \
                    cod, nume, autoritate, ofertant, valoare_estimata, valoare_achizitie, \
                    cpv, data_publicare, stare, data_finalizare ) \
                 values ( ?, ?, ?, ?, ?, ?, ?, ?, ?, ? )"
            crs.execute(sql_insert, \
                ( id, denumire, autoritate_id, ofertant_id, str(valoare_estimata), str(valoare_achizitie), \
                cpv_id, data_publicare, stare_id, data_finalizare ) )


db = sqlite3.connect("/home/tidu8815/pers/civic/achizitii/data/achizitii.db")
#create_structure(db)
load(db)
parse_file("/home/tidu8815/pers/civic/achizitii/import/achizitii2022.csv", db)
db.commit()
db.close()
