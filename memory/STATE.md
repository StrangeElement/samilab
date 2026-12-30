# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-30*

## 1. Focus immédiat (Phase 0 — Mode parallèle & exploratoire, ~10 min/jour)
- **Pilote #2 — Étape 1 v2 (`/design/`) : TERMINÉE, VÉRIFIÉE & FUSIONNÉE DANS `main` (2026-12-23) — PRÊTE POUR NOUVEAU CHAT `design-stage-2`**
  - Exécuté sur `feat/design-stage-1` puis fusionné proprement dans `main` (zéro `design/tokens/samilab-tokens.css` encore — réservé Étape 2) :
    - **Recherche économique primaire additionnelle vérifiée via Europe PMC OA XML (`design/mecfs-macro-brief.md`, 31 sources primaires) :** EUROMENE `Pheby et al. 2020` (`PMID: 32272608`, ~40 Md€/an Europe extrapolé UK), Australie `Close et al. 2020` (`PMID: 32974259`, AUD $14,5 Md/an dont 70 % perte de revenus & AUD $858M dépenses publiques santé) et Allemagne `Gandjour 2024` (`PMID: 39024303`, €2,6 Md valeur sociétale / €676M R&D publique optimale pour 1 médicament = 56× le budget annuel NIH EM/SFC).
    - **3 architectures d'Observatoire radicalement distinctes sur `http://design.test`** (Options A, B, C dans l'enveloppe de luminance resserrée, `scripts/qa_design_stage1.py` `5/5 PASS`, QA visuelle Chrome 159 headless CDP Pass 2 = `0` défaut sur `16/16` captures & `4/4` suites interactives).
    - **Intégration `google-gemini/demolab` + Google Deep Review** consignée dans `.agents/skills/sami-art-direction/SKILL.md` (§1.1), `design/BRIEF.md` (§3.3) et `memory/ROADMAP.md` (§6.D).
    - **Gouvernance & Mémoire agent ajoutées sur `main` :** règle proactive de déblocage à fort levier (`AGENTS.md` §0), tableau de bord structuré inter-agents `memory/BOARD.jsonl` + `scripts/board.py` (incluant l'architecture validée **PostgreSQL + `pgvector` local NAS → pont staging/prod atomique vers WHC Pro MariaDB 10.11 Scope A** + cron de backup chiffré hors-web, et les orientations design pour `design-stage-2` : réduction à 1 design consolidé avec `demolab`, passe DA pure *Brand Book* & visuels Nano Banana, logo image cœur haute résolution, ton sobre anti-hype, glossaire acronymes, retrait emphase « 60 fps »).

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

- **Prochain jalon immédiat (nouveau chat propre `design-stage-2`) :**
  - **Pilote #2 — Étape 2 (`design-stage-2` à partir de `main`) :** consolider Options A, B et C en **un seul design unifié** appuyé par `demolab` (`gemini-frontend-design` / `research-visuals`), mener la passe purement DA (*Brand Book*, logo haute définition, infographies multi-dimensionnelles via Nano Banana), verrouiller `design/tokens/samilab-tokens.css` et produire les prototypes statiques **Observatory**, **Librairie** et **Wiki**.
  - **Chantier Librairie (PostgreSQL + `pgvector` NAS → WHC Pro staging/prod MariaDB 10.11 Scope A) :** consigné dans `memory/BOARD.jsonl` (`BRD-2026-001`) ; le backup chiffré 3-2-1 unifié (`BRD-2026-002`) est implémenté sur `main` via `scripts/backup-sami.sh` (`restic 0.18.1`).
  - **Chantier 0.2 (`wp-plugins/sami-governance/`) & Cron d'ingestion douce (NAS) :** prêts à s'appuyer sur `docs/ia-blog.md` (Observatory) et `library/schema/001_init.sql`.

- **Chantier actif (chat dédié) : Veille stratégique quotidienne (`tools/watch/` + automation `Sami Daily Strategic Watch`)**
  - **Recalibrage v2 (2026-12-28, `[antigravity / Gemini 4 Neon]`) :** veille haute-exigence silencieuse par défaut (`0` billet WP les jours sans signal `impact >= 4`, priorité Gemini/Antigravity & détection d'instructions Sami désuètes, recherche exploratoire des angles morts + audit de sources). Migration SQLite non destructive (`rejection_category`, `calibration_status`), sous-commandes CLI `calibration-audit`, `source-audit`, `backup-db`, micro-plugin WP autonome `wp-plugins/sami-watch-alerts/` activé sur `wordpress.test` (cloche non-lus indépendante du thème + protection `watch-alerts`/`daily-logs`/`watch-radar` + contrat dans `docs/ia-blog.md` §9).
  - **Sauvegarde chiffrée 3-2-1 unifiée (`scripts/backup-sami.sh`, `restic 0.18.1`) + surveillance zéro-jeton (`scripts/health-check.py`) :** remplace `scripts/backup-watch-whc.sh` directement sur `main`. **Activée et opérationnelle en production sous `richard`** (`crontab` quotidien `03:15`, log `/home/richard/.local/state/samilab-backup/cron.log`, ACL lecture seule sur `.env.local`, `/srv/disks/backup/samilab-restic` → copie dédupliquée SFTP WHC `~/backups/samilab-restic`, `7d/4w/12m`, `PRAGMA quick_check` + snapshot WAL à chaud + `design/curation-state.json` + `configs/`, commutateurs `BACKUP_INCLUDE_LOCAL_DBS=0` & `BACKUP_INCLUDE_WP_UPLOADS=0` prêts pour MariaDB/PG et médias prod, `cache-prune` et `restic check 5%` le dimanche). Écrit un statut non-secret `data/backup-status.json` (`644`, ignoré par Git) vérifié chaque matin à coût quasi nul par `scripts/health-check.py` depuis `tools/watch/RUNBOOK.md` (silencieux si `HEALTH OK`, bloc `⚠️ SYSTEM HEALTH ALERT` dans le chat épinglé si anomalie backup / disque externe / espace NAS / intégrité `sami_watch.db`) (`memory/BOARD.jsonl#BRD-2026-002`).

- **Chantier 0.1 (Serveur WHC Pro) : TERMINÉ**
  - DNS Cloudflare + SSL/TLS (Full Strict) sur `samilab.io`, `wiki.samilab.io`, `library.samilab.io` ; PHP 8.3 + MariaDB 10.11.19 LTS ; WordPress (`noindex`) ; MediaWiki configuré (CC BY 4.0).

- **Harnais local & gouvernance (`/var/www/samilab`) : OPÉRATIONNEL SOUS ANTIGRAVITY**
  - Environnement principal : **Antigravity** (`.agents/hooks.json` actif : `sync-vision`, `block-env-local`, `lint-php`). VS Code + Kilo Code (`.kilo/agent/sami-dev.md`) conservés en appoint.

- **Données sources externes (`data/solvingmecfs.org/`) — indépendant des thèmes WordPress**
  - 19 fichiers JSON (~26,6 Mo, ignorés par Git) + documentation `data/solvingmecfs.org.md`.

- **Thème WordPress temporaire (`wp-themes/sami-neon-A/`)**
  - Thème temporaire sur `wordpress.test`. Ne constitue pas une référence pour le chantier `/design/`.

## 2. Checkpoints en attente d'approbation humaine
- **Pilote #2 — Étape 2 (`design-stage-2`) :** Stage 1 v2 fusionné dans `main` ; prêt à ouvrir un nouveau chat propre pour la fusion A/B/C en un seul design (`demolab`) + Brand Book Nano Banana.
- **Fusion `feat/ia-sprint-1` -> `main` (chat de stratégie) :** les 8 arbitrages `/grill-me` sont verrouillés et commités sur `feat/ia-sprint-1`, prêt pour fusion sur `main`.

## 3. Points ouverts (non urgents — au moment opportun)
- **Vhost `http://ia.test` (NAS `sudo`) :** commande Apache2 prête à exécuter fournie dans `ia/index.html` et le résumé de checkpoint.
- **Vhost `http://design.test` (NAS `sudo`) :** commandes à fournir à Richard juste avant d'ouvrir le chat `/design/`.
- **Python `pip` / `venv` (`scipy`, `statsmodels`) sur le NAS (`sudo`) :** à installer lorsque le premier script d'analyse statistique sera lancé.
- **Synchronisation `VISION.md` :** `curl` fonctionne à nouveau ; migration vers `rclone` optionnelle plus tard si tu souhaites fermer le partage par lien.
