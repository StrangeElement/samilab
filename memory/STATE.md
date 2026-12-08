# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-07*

## 1. Focus immédiat (Phase 0 — Socle technique & gouvernance)
- **Prochaine priorité : Chantier Design, Marque & Architecture d'information (`/design/`)**
  - Pas encore démarré. Objectif : définir un système visuel unifié (« 1 système, 3 densités » : Blog, Wiki, Librairie) priorisant l'accessibilité et le confort visuel (Édition Pâle sans `#FFFFFF` + mode foncé) avant de coder les thèmes définitifs et les chantiers 0.2 / 0.3.

- **Chantier actif : Veille stratégique quotidienne (`tools/watch/` + automation `Sami Daily Strategic Watch`)**
  - FAIT (2026-12-06, `[antigravity / Gemini 4 Neon]`) : socle Open Source Python 3 sans dépendance (`tools/watch/schema.sql`, `seed_sources.json`, `watch_cli.py`, `RUNBOOK.md`, `README.md`, `tests/test_watch_cli.py`) avec mémoire SQLite 3 (WAL + FTS5 + graphe d'entités/relations), cache local 3 couches (SQLite ETag/304 + `data/watch/.cache/` TTL + hash SHA-256 incrémental de `/watch-radar/`), exclusion dure Phase 1 de `s4me.info`, mandat permanent d'optimisation qualité exceptionnelle (`High-Leverage Upgrades`), et boucle de rétroaction via commentaires WordPress (FR/EN, pagination descendante). Base locale `data/watch/` ignorée par `.gitignore`.
  - FAIT (2026-12-07, `[antigravity / Gemini 4 Neon]`) : automation **`Sami Daily Strategic Watch`** opérationnelle (1er run automatique 10h03 OK : `#374`). Suppression définitive des scripts de réinitialisation/seed (`scripts/seed-wp-dev.php`, `scripts/reset-wp-dev.php`) et de leur référence dans `AGENTS.md`. Purge complète du contenu de test sur `wordpress.test` (95 faux articles, 4 pages fictives, 30 commentaires de démo supprimés ; seuls `/watch-radar/` `#373` et les 3 entrées réelles de la veille `#374`, `#372`, `#371` conservés). Réorganisation du thème temporaire `wp-themes/sami-neon-A/` pour placer `/watch-radar/` (bandeau temps réel auto-synchronisé + CTA) et toutes les entrées de la veille comme contenu principal par défaut (`All Watch` + filtres `Daily Radars` / `AI & Methods`, zéro lien mort ni mention `s4me.info`). Validation : `php -l` OK (5 fichiers), zéro `#FFFFFF`, 6/6 routes HTTP 200, `check-git-security.sh` OK. Aucun commit.
  - EN ATTENTE : inspection visuelle par Richard sur `wordpress.test` et feu vert avant `git commit`.

- **Chantier 0.1 (Serveur WHC Pro) : TERMINÉ**
  - DNS Cloudflare + SSL/TLS (Full Strict) sur `samilab.io`, `wiki.samilab.io`, `library.samilab.io`.
  - PHP 8.3 + MariaDB 10.11.19 LTS ; WordPress (`noindex`) ; MediaWiki configuré (CC BY 4.0, palette Pâle).

- **Harnais local & gouvernance (`/var/www/samilab`) : TERMINÉ & MIGRÉ SOUS ANTIGRAVITY**
  - Environnement principal : **Antigravity** (avec hooks natifs corrigés dans `.agents/hooks.json` : `SessionStart` sync `VISION.md`, `PreToolUse` blocage `.env.local`/`.env.deploy`, `PostToolUse` `php -l` automatique).
  - Environnement secondaire conservé : **VS Code + Kilo Code** (`.kilo/agent/sami-dev.md`, tâche `.vscode/tasks.json` pour `sync-drive.sh`).
  - Protocole `INBOX`/`OUTBOX` supprimé (travail direct sur les fichiers du dépôt ; `scripts/sync-drive.sh` synchronise uniquement le miroir lecture seule `memory/VISION.md`).

- **Données sources externes pour analyse (`data/solvingmecfs.org/`) — indépendant des thèmes WordPress**
  - FAIT (2026-11-23, `[kilo / Gemini 4 Neon]`) : téléchargement des 7 fichiers JSON publiés sur `https://solvingmecfs.org/` (~6,89 Mo) + 12 fichiers JSON sources du dépôt GitHub `michaeljelly/solvingmecfs` dans `data/solvingmecfs.org/github/` (total 19 fichiers, ~26,6 Mo, ignorés par Git) et documentation complète en anglais `data/solvingmecfs.org.md` (schémas, clés minifiées, graphe inter-fichiers, licences et alerte copyright sur les résumés d'éditeurs dans `github/lit/library.json`). Usage prévu : amorçage et analyses de la future Librairie scientifique (`library.samilab.io`).

- **Thème WordPress temporaire (`wp-themes/sami-neon-A/`)**
  - `wp-themes/sami-a/` et `wp-themes/sami-fable-a/` ont été supprimés et les symlinks WordPress nettoyés via `scripts/sync-wp-links.sh`.
  - `wp-themes/sami-neon-A/` reste présent uniquement à titre **temporaire** sur `wordpress.test` (ne constitue pas une référence pour le chantier `/design/`).

## 2. Checkpoints en attente d'approbation humaine
- Validation visuelle sur `wordpress.test` et approbation du `git commit` pour la suppression des scripts de seed et la réorganisation du blog autour de la veille stratégique.

## 3. Points ouverts (à trancher par Richard)
- **Synchronisation `VISION.md` :** conserver `curl` (lien de partage Drive) ou migrer `scripts/sync-drive.sh` vers `rclone` plus tard pour fermer le partage par lien.
- **Lancement du chantier `/design/` :** définir le format et les critères de départ dans la prochaine étape.
