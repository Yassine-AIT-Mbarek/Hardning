import random

# Configuration
NUM_EMPLOYEES = 100
NUM_CLIENTS = 1000

first_names = ["Jean", "Marie", "Pierre", "Sophie", "Lucas", "Emma", "Thomas", "Lea", "Nicolas", "Camille", "Antoine", "Julie", "Benoit", "Chloe", "Maxime", "Sarah"]
last_names = ["Dupont", "Martin", "Bernard", "Thomas", "Petit", "Robert", "Richard", "Durand", "Dubois", "Moreau", "Laurent", "Simon", "Michel", "Lefebvre", "Leroy", "Roux"]
jobs = ["Developpeur", "Manager", "Comptable", "RH", "Securite", "Marketing", "Directeur", "Technicien"]

sql = """-- Nettoyage
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS clients;
DROP TABLE IF EXISTS users;

-- Table des Utilisateurs (pour le login/recherche)
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50),
    email VARCHAR(100),
    role VARCHAR(20)
);

-- Table des Employés (Données sensibles internes)
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100),
    poste VARCHAR(50),
    salaire INT,
    email VARCHAR(100)
);

-- Table des Clients (Données confidentielles externes)
CREATE TABLE clients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom_client VARCHAR(100),
    contact_nom VARCHAR(100),
    email VARCHAR(100),
    telephone VARCHAR(20),
    adresse TEXT
);

-- Insertion des utilisateurs de base
INSERT INTO users (username, password, email, role) VALUES 
('admin', 'SuperSecret123', 'admin@yeltech.com', 'admin'), 
('user1', 'pass1', 'user1@example.com', 'user');

"""

# Génération des employés
sql += "-- Insertion des 100 employés\nINSERT INTO employees (nom, poste, salaire, email) VALUES \n"
emp_rows = []
for i in range(NUM_EMPLOYEES):
    nom = f"{random.choice(first_names)} {random.choice(last_names)}"
    poste = random.choice(jobs)
    salaire = random.randint(2500, 8000)
    email = f"{nom.lower().replace(' ', '.')}@yeltech.com"
    emp_rows.append(f"('{nom}', '{poste}', {salaire}, '{email}')")
sql += ",\n".join(emp_rows) + ";\n\n"

# Génération des clients
sql += "-- Insertion des 1000 clients\nINSERT INTO clients (nom_client, contact_nom, email, telephone, adresse) VALUES \n"
client_rows = []
for i in range(NUM_CLIENTS):
    nom_corp = f"{random.choice(last_names)} Group {i}"
    contact = f"{random.choice(first_names)} {random.choice(last_names)}"
    email = f"contact@{nom_corp.lower().replace(' ', '')}.com"
    tel = f"06 {random.randint(10, 99)} {random.randint(10, 99)} {random.randint(10, 99)} {random.randint(10, 99)}"
    addr = f"{random.randint(1, 200)} Rue de la Paix, Paris"
    client_rows.append(f"('{nom_corp}', '{contact}', '{email}', '{tel}', '{addr}')")

# On insère par paquets pour éviter les limites SQL
sql += ",\n".join(client_rows) + ";"

with open("init.sql", "w", encoding="utf-8") as f:
    f.write(sql)
