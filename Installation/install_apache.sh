#!/bin/bash
# Script pour installer le serveur web Apache (Ubuntu/Debian)
# Assurez-vous d'exécuter ce script avec les droits root (sudo)

echo "Début de l'installation d'Apache..."

# Mise à jour de la liste des paquets
apt-get update -y

# Installation d'Apache2
apt-get install -y apache2

# Démarrage du service Apache2
systemctl start apache2

# Activation du service pour qu'il se lance au démarrage
systemctl enable apache2

# Configuration du pare-feu (UFW) pour autoriser le trafic HTTP et HTTPS (optionnel)
if command -v ufw > /dev/null; then
    echo "Configuration du pare-feu pour autoriser Apache..."
    ufw allow 'Apache Full'
fi

# Vérification du statut
systemctl status apache2 --no-pager

echo "Installation d'Apache terminée avec succès !"
