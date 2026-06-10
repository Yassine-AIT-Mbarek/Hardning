#!/bin/bash

# ==============================================================================
# Script de Déploiement Automatisé - SecureCore Website
# ==============================================================================

# Couleurs pour le terminal
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}>>> Démarrage du déploiement du site web...${NC}"

# 1. Vérification des droits root
if [ "$EUID" -ne 0 ]; then 
  echo -e "${RED}[!] Veuillez exécuter ce script en tant que root (sudo).${NC}"
  exit 1
fi

# 2. Mise à jour et installation d'Apache si nécessaire
echo -e "${BLUE}>>> Mise à jour des paquets et vérification d'Apache2...${NC}"
apt update -y && apt install -y apache2

# 3. Nettoyage du répertoire par défaut
echo -e "${BLUE}>>> Nettoyage du répertoire /var/www/html...${NC}"
rm -rf /var/www/html/*

# 4. Copie des fichiers du site
# On suppose que le script est exécuté depuis le dossier Installation
echo -e "${BLUE}>>> Copie des fichiers du site vers /var/www/html...${NC}"
cp -r ./web_site/* /var/www/html/

# 5. Configuration des permissions
echo -e "${BLUE}>>> Configuration des permissions...${NC}"
chown -R www-data:www-data /var/www/html
chmod -R 755 /var/www/html

# 6. Redémarrage d'Apache
echo -e "${BLUE}>>> Redémarrage d'Apache2...${NC}"
systemctl restart apache2

echo -e "${GREEN}====================================================${NC}"
echo -e "${GREEN}[SUCCESS] Le site est maintenant déployé !${NC}"
echo -e "${GREEN}[INFO] Accédez au site via : http://localhost ou l'IP du serveur${NC}"
echo -e "${GREEN}====================================================${NC}"
