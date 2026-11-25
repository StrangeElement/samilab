# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-11-23*

## 1. Focus immédiat (Phase 0 — Socle technique)
- **Chantier 0.1 (Serveur WHC Pro) : TERMINÉ**
  - DNS Cloudflare + SSL/TLS (Full Strict) sur `samilab.io`, `wiki.samilab.io`, `library.samilab.io`.
  - PHP 8.3 + MariaDB 10.11.19 LTS ; WordPress (`noindex`) ; MediaWiki configuré (CC BY 4.0, palette Pâle).

- **Chantier actif : Données ouvertes externes (`data/solvingmecfs.org/`)**
  - FAIT (2026-11-23, `[model: Gemini 4 Neon]`) : téléchargement des 7 fichiers JSON publiés sur `https://solvingmecfs.org/` (~6,89 Mo) + 12 fichiers JSON sources du dépôt GitHub `michaeljelly/solvingmecfs` dans `data/solvingmecfs.org/github/` (`site-src/data/*`, `kb/cohorts.json`, `treatme/*`, `lit/library.json`, ~19,7 Mo — total 19 fichiers, ~26,6 Mo) et documentation complète en anglais `data/solvingmecfs.org.md` (inventaire, schémas, décodage des clés minifiées, graphe inter-fichiers, licences et alerte copyright sur les résumés d'éditeurs dans `github/lit/library.json`). Aucun commit.

- **Chantier actif : Thème WordPress `Sami Theme A` (`wp-themes/sami-a/`)**
  - FAIT (2026-11-23, `[model: google/gemini-4-hydrogen]`) : création complète du thème classique PHP sans étape de build (`style.css`, `functions.php`, `header.php`, `footer.php`, `index.php`, `single.php`, `page.php`, `archive.php`, `comments.php`, `404.php`, `assets/js/theme-toggle.js`), palette Édition Pâle Accessible + Dark Mode anti-flash, menus `primary`/`footer`, `scripts/sync-wp-links.sh` ajouté et exécuté (`wordpress.test` symlinké).
  - EN ATTENTE : activation et inspection visuelle par Richard sur `wordpress.test` avant commit.

- **Chantier actif : Thème WordPress `Sami Fable Theme A` (`wp-themes/sami-fable-a/`) — variante A/B**
  - FAIT (2026-11-23, `[model: anthropic/claude-fable-latest]`) : thème classique PHP sans build (11 fichiers : `style.css`, `functions.php`, `header.php`, `footer.php`, `index.php`, `single.php`, `page.php`, `archive.php`, `comments.php`, `404.php`, `assets/js/theme-toggle.js`), Édition Pâle Accessible + Dark Mode (`data-theme`, `localStorage`, `prefers-color-scheme`, script anti-flash dans `<head>`), menus `primary`/`footer`, symlink créé via `scripts/sync-wp-links.sh`. Validation : `php -l` OK (9 fichiers), zéro `#FFFFFF`, `check-git-security.sh` OK.
  - EN ATTENTE : activation et inspection visuelle par Richard sur `wordpress.test` avant commit.
  - À trancher par Richard : (1) contraste mesuré des liens Science Blue `#1464B8` = 5,08:1 sur `#EAEEF3` / 5,47:1 sur `#F4F6F9` (AA, sous le seuil AAA 7:1 pour le texte courant) ; (2) convention de tags proposée par le thème : slug `tier-a|b|c…` → badge de niveau, slug `model-*` → attribution du modèle.

- **Chantier actif : Thème WordPress `Sami Neon A` (`wp-themes/sami-neon-A/`) — variante A/B & architecture éditoriale QG**
  - FAIT (2026-11-23, `[model: Gemini 4 Neon]`) : thème classique PHP 8.3 sans build ni dépendance externe (19 fichiers : `style.css`, `functions.php`, `inc/helpers.php`, `inc/toc.php`, `assets/js/sami-neon.js`, `header.php`, `footer.php`, `front-page.php`, `single.php`, `page.php`, `page-master-plan.php`, `archive.php`, `comments.php`, `index.php`, `search.php`, `404.php`, `template-parts/card-post.php`, `template-parts/row-daily-log.php`, `CONTENT-ARCHITECTURE.md`).
  - Design & IA : palette « Mineral Paper » + « Observatory Night » 100 % WCAG AAA (toutes paires texte/liens/badges ≥ 7,1:1 vérifiées par script PHP, zéro `#FFFFFF`), contrôles confort ME/CFS (`A`/`A+` + Dark Mode anti-flash), barre 3 piliers (`samilab.io` / `wiki` / `library`), QG synchronisé en direct avec le tableau ROI de `Master Plan`, séparation native *Major Updates* vs *Daily Logs* en 1 clic (timeline compacte), dossiers d'articles avec TOC serveur + copie citation `CC BY 4.0`, et canal de gouvernance réservé aux éditeurs (`Awaiting Sami` / `Handled`).
  - Contenu phare publié sur `wordpress.test` via `./scripts/wp-bridge.sh` (pages `master-plan`, `methodology`, `about`, nouvelle page `media-outreach` avec infographie SVG Édition Pâle + 5 articles phares couvrant synthèse 2-Day CPET, audit Tier C, Media Watch, Research Brief, Daily Log Cycle #042).
  - Validation : symlink `sami-neon-A` créé (`sync-wp-links.sh`), `php -l` OK (16 fichiers PHP), `node --check` OK, zéro `#FFFFFF`, smoke test HTTP 200 live (zéro erreur PHP) sur toutes les routes, `check-git-security.sh` OK. Aucun commit.
  - EN ATTENTE : activation et inspection visuelle par Richard sur `wordpress.test` avant commit.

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
