# 🗄️ PFE Hardening DB Server - PostgreSQL

Projet de durcissement automatisé d'un **serveur de base de données PostgreSQL** basé sur le **CIS Ubuntu 24.04 LTS Benchmark** et les bonnes pratiques de sécurité DB.

---

## 📁 Structure du projet

```
PFE_Hardening_Db_Server/
├── site.yml                        # Playbook principal
├── inventory.ini                   # Inventaire des serveurs
├── group_vars/
│   └── all.yml                     # Variables globales (à configurer)
└── roles/
    ├── db_system/                  # 🖥️  Rôle 1 : Base OS (CIS §1 & §2)
    ├── db_network/                 # 🌐 Rôle 2 : Réseau & Firewall (CIS §3 & §4)
    ├── db_access_control/          # 🔑 Rôle 3 : SSH, PAM, Comptes (CIS §5)
    ├── db_logging_audit/           # 📊 Rôle 4 : Logs & Audit (CIS §6)
    ├── db_data_security/           # 🔒 Rôle 5 : Sécurité données & TLS
    ├── db_engine_hardening/        # 🐘 Rôle 6 : Durcissement PostgreSQL
    ├── db_backup/                  # 💾 Rôle 7 : Backups chiffrés (cron)
    └── db_performance_security/    # ⚠️  Rôle 8 : Perf + Anti brute-force
```

---

## 🎯 Rôles et contrôles CIS

| Rôle | Sections CIS | Description |
|------|-------------|-------------|
| `db_system` | §1.1, §1.3, §1.4, §1.5, §2.1, §2.4 | OS minimal, désactivation services, ASLR |
| `db_network` | §3.3, §4.2 | Firewall UFW, sysctl réseau, deny-by-default |
| `db_access_control` | §5.1, §5.3, §5.4 | SSH renforcé, PAM, comptes système |
| `db_logging_audit` | §6.1, §6.2 | rsyslog + auditd règles PostgreSQL |
| `db_data_security` | Bonnes pratiques | Permissions `/var/lib/postgresql`, TLS |
| `db_engine_hardening` | CIS PostgreSQL | pg_hba.conf, SSL, logging, timeouts |
| `db_backup` | §2.4.1.1 | Backup GPG AES-256, cron, test restauration |
| `db_performance_security` | Bonnes pratiques | fail2ban, ulimit, monitoring |

---

## ⚙️ Configuration avant déploiement

### 1. Modifier `group_vars/all.yml`

```yaml
# IP du serveur applicatif autorisé à se connecter à PostgreSQL
db_allowed_source: "192.168.1.50"    # ou votre CIDR ex: 10.0.0.0/24

# Passphrase GPG pour le chiffrement des backups (OBLIGATOIRE à changer)
backup_gpg_passphrase: "VotreMotDePasseSecurise123!"

# Rétention backups
backup_retention_days: "7"
```

### 2. Modifier `inventory.ini`

```ini
[db_servers]
db-server-01 ansible_host=192.168.1.X ansible_user=votre_user ansible_ssh_private_key_file=~/.ssh/id_rsa
```

---

## 🚀 Exécution

```bash
# Test de connectivité
ansible -i inventory.ini db_servers -m ping

# Vérification sans modification (dry-run)
ansible-playbook -i inventory.ini site.yml --check

# Déploiement complet
ansible-playbook -i inventory.ini site.yml

# Exécuter un seul rôle (ex: backup uniquement)
ansible-playbook -i inventory.ini site.yml --tags db_backup
```

---

## 🔐 Points clés de sécurité PostgreSQL

### Firewall (UFW)
- Port **5432** → uniquement depuis `db_allowed_source`
- Port **22** → SSH admin
- Tout le reste = **DENY**

### pg_hba.conf
- Authentification locale : `peer` pour postgres, `md5` pour les autres
- Accès réseau : `scram-sha-256` uniquement
- Superuser distant : **désactivé**

### SSL/TLS
- Certificat auto-signé généré sur `/etc/postgresql/ssl/`
- TLS minimum : **1.2**
- Connexions chiffrées obligatoires depuis l'extérieur

### Backups
- `pg_dumpall` → chiffrement **GPG AES-256**
- Exécution cron : **tous les jours à 2h00**
- Test de restauration : **dimanche à 3h00**
- Script : `/usr/local/bin/pg_backup_encrypted.sh`

### fail2ban
- **5 tentatives** → ban 1 heure (PostgreSQL)
- **3 tentatives** → ban 30 minutes (SSH)

---

## ⚠️ Notes importantes

> **`backup_gpg_passphrase`** : Changer ABSOLUMENT avant le premier déploiement. Stocker dans Ansible Vault :
> ```bash
> ansible-vault encrypt_string 'VotreMotDePasse' --name 'backup_gpg_passphrase'
> ```

> **`listen_addresses`** : Par défaut configuré sur `127.0.0.1` (local only).
> Si votre app est sur un autre serveur, changez vers l'IP du serveur DB.

> **`pg_hba.conf`** : Le rôle remplace le fichier existant. Un backup `.bak` est créé automatiquement.
