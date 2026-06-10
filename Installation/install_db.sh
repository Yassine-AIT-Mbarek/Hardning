#!/bin/bash
# Script pour installer la base de données PostgreSQL (Ubuntu/Debian)
# Assurez-vous d'exécuter ce script avec les droits root (sudo)

echo "Début de l'installation de la base de données PostgreSQL..."

# Mise à jour de la liste des paquets
apt-get update -y

# Installation de PostgreSQL et de ses dépendances supplémentaires
apt-get install -y postgresql postgresql-contrib

# Démarrage du service PostgreSQL
systemctl start postgresql

# Activation du service pour qu'il se lance au démarrage
systemctl enable postgresql

# Vérification du statut
systemctl status postgresql --no-pager

echo "Installation de PostgreSQL terminée avec succès !"
