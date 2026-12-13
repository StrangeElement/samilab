# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-12*

## 1. Focus immédiat (Phase 0 — Mode parallèle & exploratoire, ~10 min/jour)
- **Cadrage stratégique & Revue Red-Team (`/boost` + `/grill-me`) : TERMINÉS (2026-12-12)**
  - Tous les arbitrages sont verrouillés dans `memory/ROADMAP.md`, `AGENTS.md`, `README.md` et `design/BRIEF.md` (v2) : rythme ~10 min/jour en parallèle, découplage **IA & Modèles de données avant `/design/`**, Librairie en **calcul/FULLTEXT 100 % local (NAS/Mac M4) → WHC Pro lecture seule**, Wiki comme mémoire long terme des agents de recherche, orchestration hybride local-first, publication en 2 voies, signature UX « 3 profondeurs », vidéos 100 % code selon la courbe des rendements marginaux.
  - **Durcissement sécurité & correctifs scripts/watch appliqués (2026-12-12) :** hooks `block-env-local.sh` + `check-git-security.sh` étendus (`config.local.php`, `wp-config.php`, `*.secrets`, détection `data/**/*.json`), `setup-nas-sami-dev.sh` et `deploy-whc.sh` corrigés, `wp-bridge.sh` (payload `stdin` + contrôle HTTP) et `watch_cli.py` durcis (whitelist auteurs `sync-comments`, `source-mark-checked`, `--status pending`, canonicalisation URL `source-upsert`, retrait mention publique `s4me.info` dans `/watch-radar/`).

- **Prochains chantiers parallèles prêts à ouvrir (1 chat dédié par chantier) :**
  1. **Chat IA 1 — Vue d'ensemble + Blog + Wiki :** contenus et structure du Blog (`/methodology`, `/corrections`, boutons d'action UI + commentaires privés) et cadre stratégique haut niveau du Wiki.
  2. **Chat IA 2 — Librairie (`library.samilab.io`) :** modèle de données exhaustif (amorcé sur `solvingmecfs.org`), graphe entités/relations, filtrage multi-critères non-additif, stratégie BD/fichiers/cache (NAS → WHC Pro lecture seule).
  3. **Cron d'ingestion douce (NAS) :** téléchargement quotidien graduel et poli des sources Open Access issues de `solvingmecfs.org`.
  4. **Chantier `/design/` (après IA 1 & IA 2) :** 2 étapes, 3 directions visuelles (Option C très distincte), vhost local `http://design.test`, guidé par `design/BRIEF.md` (v2) et les logos existants dans `resources/`.

- **Chantier actif (chat dédié) : Veille stratégique quotidienne (`tools/watch/` + automation `Sami Daily Strategic Watch`)**
  - Socle Python 3 + SQLite 3 (WAL + FTS5) + cache 3 couches + automation `Sami Daily Strategic Watch` (10h00 `America/Toronto`) opérationnels sur `wordpress.test`.
  - En cours dans son chat dédié : recalibrage du seuil de pertinence et ajout d'une rétroaction par boutons d'action UI.

- **Chantier 0.1 (Serveur WHC Pro) : TERMINÉ**
  - DNS Cloudflare + SSL/TLS (Full Strict) sur `samilab.io`, `wiki.samilab.io`, `library.samilab.io` ; PHP 8.3 + MariaDB 10.11.19 LTS ; WordPress (`noindex`) ; MediaWiki configuré (CC BY 4.0).

- **Harnais local & gouvernance (`/var/www/samilab`) : OPÉRATIONNEL SOUS ANTIGRAVITY**
  - Environnement principal : **Antigravity** (`.agents/hooks.json` actif : `sync-vision`, `block-env-local`, `lint-php`). VS Code + Kilo Code (`.kilo/agent/sami-dev.md`) conservés en appoint.

- **Données sources externes (`data/solvingmecfs.org/`) — indépendant des thèmes WordPress**
  - 19 fichiers JSON (~26,6 Mo, ignorés par Git) + documentation complète `data/solvingmecfs.org.md`. Point de départ pour Chat IA 2 (Librairie) et le futur cron d'ingestion douce.

- **Thème WordPress temporaire (`wp-themes/sami-neon-A/`)**
  - Thème temporaire sur `wordpress.test` (recentré sur la veille après purge des faux contenus de démo, déjà commité et poussé). Ne constitue pas une référence pour le chantier `/design/`.

## 2. Checkpoints en attente d'approbation humaine
- Aucun blocage en cours (dossier non suivi `resources/` laissé intact en local selon décision de Richard).

## 3. Points ouverts (non urgents — au moment opportun)
- **Vhost `http://design.test` (NAS `sudo`) :** commandes à fournir à Richard juste avant d'ouvrir le chat `/design/`.
- **Python `pip` / `venv` (`scipy`, `statsmodels`) sur le NAS (`sudo`) :** à installer lorsque le premier script d'analyse statistique sera lancé.
- **Synchronisation `VISION.md` :** `curl` fonctionne à nouveau ; migration vers `rclone` optionnelle plus tard si tu souhaites fermer le partage par lien.
