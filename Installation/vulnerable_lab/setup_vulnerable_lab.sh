#!/bin/bash

# ==============================================================================
# Script d'installation du Lab Vulnérable sur Ubuntu (Sans Docker)
# ==============================================================================

GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}>>> Installation du laboratoire vulnérable sur Ubuntu...${NC}"

# 1. Vérification des droits root
if [ "$EUID" -ne 0 ]; then 
  echo -e "${RED}[!] Veuillez exécuter ce script avec sudo.${NC}"
  exit 1
fi

# 2. Installation des dépendances
echo -e "${BLUE}>>> Installation de MariaDB et Python...${NC}"
apt update
apt install -y mariadb-server python3-pip python3-flask python3-mysql.connector

# 3. Démarrage de MariaDB
systemctl start mariadb
systemctl enable mariadb

# 4. Configuration de la base de données (VULNÉRABLE)
echo -e "${BLUE}>>> Configuration de la base de données yeltech_db...${NC}"
mysql -u root <<EOF
CREATE DATABASE IF NOT EXISTS yeltech_db;
CREATE USER IF NOT EXISTS 'admin'@'localhost' IDENTIFIED BY 'admin_password';
GRANT ALL PRIVILEGES ON yeltech_db.* TO 'admin'@'localhost';
FLUSH PRIVILEGES;
USE yeltech_db;
$(cat ./vulnerable_lab/init.sql)
EOF

# 5. Modification de l'application pour utiliser localhost au lieu de 'db'
echo -e "${BLUE}>>> Préparation de l'application Flask...${NC}"
sed -i "s/host=\"db\"/host=\"localhost\"/g" ./vulnerable_lab/app/app.py

# 6. Lancement de l'application
echo -e "${GREEN}====================================================${NC}"
echo -e "${GREEN}[SUCCESS] Lab configuré !${NC}"
echo -e "${BLUE}>>> Lancement de l'application sur http://0.0.0.0:5000${NC}"
echo -e "${BLUE}>>> Appuyez sur Ctrl+C pour arrêter.${NC}"
echo -e "${GREEN}====================================================${NC}"

python3 ./vulnerable_lab/app/app.py
