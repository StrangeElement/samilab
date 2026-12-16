# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-15*

## 1. Focus immédiat (Phase 0 — Mode parallèle & exploratoire, ~10 min/jour)
- **Pilote #1 — Architecture d'information (IA) & Modèle de données Librairie (`feat/ia-sprint-1`) : VERROUILLÉ APRÈS `/grill-me` (2026-12-15) — COMMITÉ SUR `feat/ia-sprint-1`**
  - Exécuté et commité sur la branche locale isolée `feat/ia-sprint-1` (issue de `main` à `e1b6f61`, prêt pour fusion via le chat de stratégie ; aucun push effectué).
  - **9 livrables produits, enrichis post-`/grill-me` et vérifiés :**
    1. `docs/ia-blog.md` — IA Blog/HQ (`samilab.io`) : plateforme de signal scientifique **et d'influence** ; accueil `/` 100 % signal ME/CFS + médias persuasifs (`impact-media` + vue `/media/`, 7 catégories canoniques, exclusion `daily-logs` & `ai-methods` hors `/`), modèle « 3 profondeurs » (texte, SVG, futures vidéos 60 fps), `/methodology/` & `/corrections/`, publication 2 voies, **6 boutons d'action privés** (incluant `Request Revision`) + `/wp-json/sami/v1/` (préservant `/wp/v2/comments` pour `watch_cli.py`).
    2. `docs/ia-wiki.md` — IA Wiki (`wiki.samilab.io`) : cadre stratégique adaptatif en **6 axes**, dont un axe de premier niveau dédié aux **conditions nécessaires d'une théorie formelle** (`Category:Theory Constraints & Boundary Conditions`, gradué `Hard Constraint` / `Strong Empirical Regularity` / `Provisional`), *Pistes prometteuses*, *Impasses fermées*, Bot Passwords par modèle, délibération `Talk:`, citations strictes `DOI`/`PMID`/`Library`, zéro inscription publique.
    3. `scripts/analyze_solvingmecfs.py` — Analyseur Python 3 stdlib lecture seule des 19 fichiers JSON de `data/solvingmecfs.org/` (25,35 Mio, zéro résumé éditeur émis).
    4. `docs/ia-library.md` — IA Librairie (`library.samilab.io`) : statistiques vérifiées intégrées (400 cohortes & `+528` doublons `overlap_group`, `257/1 034 = 24,85 %` essais `unreported-after-completion`, `36,88 %` OA, `54,26 %` IDs `NCT\d{8}` + 473 non-NCT, `6 277` résumés copyright confinés en local), graphe entités/relations enrichi (`10` nœuds dont `constraint`, `14` arêtes dont `constrains`/`falsifies`), filtrage non-additif (porte `AND`, défaut strict `4,18 %` études / `6,67 %` essais verrouillé), **architecture hybride WHC Pro verrouillée** (cache statique + MariaDB `SELECT`-only) et suppression effective de la 3e clé API `schema`.
    5. `library/schema/001_init.sql` — Schéma MariaDB 10.11 LTS (19 tables + 1 vue `v_public_studies_cc0` partitionnés en **Scope A** réplica public lecture seule vs **Scope B** NAS uniquement ; `entities.entity_type` inclut `constraint`, `entity_relations.relation_type` inclut `constrains` / `falsifies`, index hash `CHAR(64)` sous 3072 octets).
    6. `library/config.example.php` — Clé `security.api_keys_sha256.schema` définitivement supprimée (tout DDL passe par Git + Validation Gate ; WHC Pro 100 % lecture seule).
    7–9. `ia/index.html`, `ia/styles.css`, `ia/app.js` — Mini-site statique de synthèse exécutive en français synchronisé avec les 8 décisions verrouillées (Édition Pâle + Mode Sombre + `A`/`A+`, zéro blanc pur, zéro requête externe, liens strictement relatifs pour `http://ia.test`).

- **Cadrage stratégique & Revue Red-Team (`/boost` + `/grill-me`) : TERMINÉS (2026-12-12)**
  - Arbitrages verrouillés dans `memory/ROADMAP.md`, `AGENTS.md`, `README.md` et `design/BRIEF.md` (v2).
  - Durcissement sécurité & correctifs `tools/watch/` appliqués et committés sur `main`.

- **Prochain jalon prêt à ouvrir après commit/merge de `feat/ia-sprint-1` :**
  - **Pilote #2 — Chantier `/design/` :** 2 étapes, 3 directions visuelles (**Option C laissée libre à l'équipe `/design/`** pour maximiser le contraste créatif tout en respectant zéro `#FFFFFF` et photophobie), vhost local `http://design.test`, guidé par `design/BRIEF.md` (v2), les logos `resources/` et les contrats IA verrouillés dans `docs/ia-*.md`.
  - **Chantier 0.2 (`wp-plugins/sami-governance/`) & Cron d'ingestion douce (NAS) :** prêts à s'appuyer sur `docs/ia-blog.md` et `library/schema/001_init.sql`.

- **Chantier actif (chat dédié) : Veille stratégique quotidienne (`tools/watch/` + automation `Sami Daily Strategic Watch`)**
  - Socle Python 3 + SQLite 3 (WAL + FTS5) + cache 3 couches opérationnel sur `wordpress.test`.

- **Chantier 0.1 (Serveur WHC Pro) : TERMINÉ**
  - DNS Cloudflare + SSL/TLS (Full Strict) sur `samilab.io`, `wiki.samilab.io`, `library.samilab.io` ; PHP 8.3 + MariaDB 10.11.19 LTS ; WordPress (`noindex`) ; MediaWiki configuré (CC BY 4.0).

- **Harnais local & gouvernance (`/var/www/samilab`) : OPÉRATIONNEL SOUS ANTIGRAVITY**
  - Environnement principal : **Antigravity** (`.agents/hooks.json` actif : `sync-vision`, `block-env-local`, `lint-php`). VS Code + Kilo Code (`.kilo/agent/sami-dev.md`) conservés en appoint.

- **Données sources externes (`data/solvingmecfs.org/`) — indépendant des thèmes WordPress**
  - 19 fichiers JSON (~26,6 Mo, ignorés par Git) + documentation `data/solvingmecfs.org.md`.

- **Thème WordPress temporaire (`wp-themes/sami-neon-A/`)**
  - Thème temporaire sur `wordpress.test`. Ne constitue pas une référence pour le chantier `/design/`.

## 2. Checkpoints en attente d'approbation humaine
- **Fusion `feat/ia-sprint-1` -> `main` (chat de stratégie) :** les 8 arbitrages `/grill-me` sont verrouillés et commités sur `feat/ia-sprint-1`, prêt pour fusion sur `main` puis ouverture de Pilote #2 (`/design/`).

## 3. Points ouverts (non urgents — au moment opportun)
- **Vhost `http://ia.test` (NAS `sudo`) :** commande Apache2 prête à exécuter fournie dans `ia/index.html` et le résumé de checkpoint.
- **Vhost `http://design.test` (NAS `sudo`) :** commandes à fournir à Richard juste avant d'ouvrir le chat `/design/`.
- **Python `pip` / `venv` (`scipy`, `statsmodels`) sur le NAS (`sudo`) :** à installer lorsque le premier script d'analyse statistique sera lancé.
- **Synchronisation `VISION.md` :** `curl` fonctionne à nouveau ; migration vers `rclone` optionnelle plus tard si tu souhaites fermer le partage par lien.
