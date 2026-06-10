# PFE IT Infrastructure Hardening & Orchestration Dashboard

Ce projet s'inscrit dans le cadre d'un Projet de Fin d'Études (PFE) visant à sécuriser et durcir une infrastructure informatique (serveurs web et bases de données) selon les standards **CIS (Center for Internet Security)** pour Ubuntu 24.04 LTS, tout en fournissant un tableau de bord (orchestrator dashboard) pour visualiser et gérer l'architecture réseau.

## 📁 Architecture du Projet

Le dépôt est structuré en plusieurs composants majeurs :

### 1. `orchestrator-dashboard/` (Interface Utilisateur et Gestion)
Application web full-stack permettant l'orchestration et la visualisation de l'infrastructure via une interface nodale (graphe).

*   **Stack Technique :**
    *   **Framework :** Next.js 16 (React 19)
    *   **Langage :** TypeScript
    *   **Visualisation :** `@xyflow/react` (pour le rendu de graphes interactifs représentant les serveurs et leurs connexions)
    *   **ORM / Base de données :** Prisma / SQLite (modèles `Server` et `Edge` pour représenter les nœuds et liens : web_servers, db_servers, switch, firewall, etc.)
    *   **Linting/Formatting :** ESLint

### 2. `PFE_Hardening_Db_Server/` (Durcissement PostgreSQL)
Playbook Ansible complet pour le déploiement sécurisé et le durcissement d'un serveur PostgreSQL, s'appuyant sur les règles CIS Ubuntu 24.04 LTS.

*   **Technologies :** Ansible, PostgreSQL, UFW, PAM, fail2ban, rsyslog, auditd, GPG (pour les backups).
*   **Rôles Ansible :**
    *   `db_system` : Configuration OS de base (minimisation, ASLR).
    *   `db_network` : Configuration réseau et pare-feu (UFW).
    *   `db_access_control` : Durcissement SSH, PAM, et comptes.
    *   `db_logging_audit` : Configuration des logs et règles d'audit (rsyslog, auditd).
    *   `db_data_security` : Sécurité des fichiers et TLS.
    *   `db_engine_hardening` : Durcissement PostgreSQL (`pg_hba.conf`, SSL, connexions).
    *   `db_backup` : Sauvegardes chiffrées en AES-256 avec GPG (via cron).
    *   `db_performance_security` : Optimisations et protection anti-brute-force (fail2ban).

### 3. `PFE_Hardening_Server_Web/` (Durcissement Apache)
Playbook Ansible dédié à la sécurisation d'un serveur web Apache.

*   **Technologies :** Ansible, Apache.
*   **Rôles Ansible :**
    *   `system_os` : Sécurisation système de base.
    *   `network` : Durcissement réseau.
    *   `access_control` : Contrôle d'accès et politiques d'authentification.
    *   `logging_audit` : Traçabilité et surveillance.
    *   `file_permissions` : Gestion des droits et permissions des fichiers web.
    *   `app_apache` : Durcissement spécifique du daemon Apache (masquage version, sécurité des headers, etc.).

### 4. `Installation/` (Scripts Utilitaires)
Scripts de commodité en Bash (`install_apache.sh`, `install_db.sh`) pour l'installation rapide et basique des services sur des environnements de test Ubuntu/Debian avant l'exécution des playbooks Ansible.

### 5. Documentation de Référence
Le projet inclut des documents de spécifications et de conformité :
*   `CIS_Ubuntu_Linux_24.04_LTS_Benchmark_v1.0.0.pdf` : Le référentiel CIS officiel utilisé comme guide de durcissement.
*   `GLOSSAIRE_TECHNIQUE_TASKS.html` : Glossaire détaillé des tâches.
*   `PFE_Hardening_Server_Web/DOCUMENTATION_CONFORMITE_WEB.html` : Preuves ou rapports de conformité web.

---

## 🚀 Démarrage Rapide

### Prérequis
*   **Dashboard :** Node.js 20+, npm ou pnpm.
*   **Automatisation :** Ansible installé sur la machine de contrôle.
*   **Cibles :** Serveurs sous Ubuntu 24.04 LTS avec accès SSH par clé.

### Lancement de l'Orchestrateur (Dashboard)
```bash
cd orchestrator-dashboard
npm install
npx prisma db push  # Initialiser la base SQLite
npm run dev
```
L'interface sera accessible sur [http://localhost:3000](http://localhost:3000).

### Exécution des Playbooks de Durcissement
Avant d'exécuter, assurez-vous de configurer les inventaires (`inventory.ini`) et les variables globales (`group_vars/all.yml` pour le mot de passe GPG par exemple).

```bash
# Pour le serveur de base de données
cd PFE_Hardening_Db_Server
ansible-playbook -i inventory.ini site.yml

# Pour le serveur web
cd ../PFE_Hardening_Server_Web
ansible-playbook -i inventory.ini site.yml
```

## 🛡️ Sécurité et Conformité
Ce projet assure une traçabilité rigoureuse et une politique de "Deny by Default" sur les flux réseau. Il implémente des mécanismes de protection contre les attaques de type Brute-Force, des chiffrements de données au repos (Backups GPG) et en transit (TLS), en adéquation stricte avec les exigences de sécurité d'un Projet de Fin d'Études professionnel.
