# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-11-21*

## 1. Focus immédiat (Phase 0 — Socle technique)
- **Chantier 0.1 (Serveur WHC Pro) : TERMINÉ**
  - DNS Cloudflare + SSL/TLS (Full Strict) sur `samilab.io`, `wiki.samilab.io`, `library.samilab.io`.
  - PHP 8.3 + MariaDB 10.11.19 LTS ; WordPress (`noindex`) ; MediaWiki configuré (CC BY 4.0, palette Pâle).

- **Chantier actif : Harnais multi-agents local (`/var/www/samilab`)**
  - FAIT : dépôt GitHub relié (`main`), migration Roo Code → Kilo Code (`AGENTS.md` + `.kilo/agent/*.md`, 5 rôles ; `.kilocodemodes` retiré le 2026-11-20), pont Inbox (`scripts/sync-inbox.sh`).
  - FAIT (2026-11-20, validé par `sami-orchestrator`) : audit de cohérence ; push automatique supprimé au profit de la Validation Gate de l'Orchestrateur ; script `setup-nas-sami-dev.sh` fiabilisé ; guide d'installation réécrit.
  - FAIT (2026-11-21, validé par `sami-orchestrator`) : garde-fous tokens/périmètre (`AGENTS.md` §0) ; convention mot de passe `test` du NAS de test (`AGENTS.md` §3, `setup-nas-sami-dev.sh` par défaut + `ALTER USER`) ; script `scripts/check-git-security.sh` ; dossiers `library/exports/` et `library/static_cache/` (`.gitkeep`).
  - FAIT (2026-11-21, confirmé par Richard) : installation du NAS de dev terminée (étapes 1 à 5 de `README-INSTALLATION-NAS.md` : permissions, secrets locaux, accès Git `sami-dev`, Remote-SSH, Kilo Code).
  - **Chantier harnais : TERMINÉ.**
  - Prochaine action : Richard choisit entre le **Chantier 0.3** (Librairie PHP 8.3 + MariaDB, recommandé comme socle) et le **Chantier 0.2** (`sami-governance`).

## 2. Checkpoints en attente d'approbation humaine
- Aucun.

## 3. Points ouverts (à trancher par Richard)
- Résolu (2026-11-20, approuvé par Richard) : `.gitattributes` racine `* text=auto eol=lf` ajouté ; `scripts/*.sh` commités en 755.
- Résolu (2026-11-21) : chemin des agents corrigé dans le Google Doc Inbox (`.kilo/agent/<slug>.md`).

## 4. Directives Inbox traitées
- [ID: 2026-11-18-01] — Migration Kilo Code, 5 rôles, délégation automatique Opus → Sonnet (outil `task`, ex-`new_task`), tag A/B `[model: <nom>]` du Fast Worker, standards des modèles spécialisés Phase 1 (`AGENTS.md` §6, `ROADMAP.md` §6.D), quota cron Kilo Gateway.
- [ID: 2026-11-20-01] — Rôles définis dans `.kilo/agent/<slug>.md` (source unique) ; `.kilocodemodes` supprimé et plus référencé dans `AGENTS.md` ni `ROADMAP.md` (revérifié le 2026-11-20 : aucun fichier, mentions historiques uniquement dans `INBOX.md` / `WORKLOG.md` / `STATE.md`).
