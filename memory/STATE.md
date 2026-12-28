# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-27*

## 1. Focus immédiat (Phase 0 — Mode parallèle & exploratoire, ~10 min/jour)
- **Pilote #2 — Étape 2 (`feat/design-stage-2` — Hub vivant `http://design.test/`, Galerie Stitch locale 1440px, 3 raffinements Logo V1 « S proéminent », Skill portable `sami-inline-feedback` & Tableaux d'inspirations) : COMMITÉ & POUSSÉ, PRÊT POUR CURATION**
  - **Nouveau sur `http://design.test/` (commité et poussé sur `origin/feat/design-stage-2`) :**
    - **Galerie Stitch locale (`design/assets/stitch/` — 3 directions Cold-Reader 1440px) :** rendues localement avec nos polices OFL `.woff2` (`Newsreader`, `Atkinson Hyperlegible`, `IBM Plex Mono`, zéro timeout CDN) en versions *Above the Fold* et *Full Page* défilables en lightbox, avec votes/tags/notes NAS (`projects/10409833953557066709`).
    - **Logo officiel VERROUILLÉ (`D-14` — `Variation 1 : v1-contrast`) :** structure V1 exacte avec `S` central proéminent et ADN/neurones subtils sur fond transparent — **Clair sur page** = `samilab-v1-contrast-light` (`Option 1` sur fond `78 %` Minéral-Eucalyptus `#C2CBC8`/`#CFD8D5` confirmé intact), **Sombre sur page** = `samilab-v1-contrast-dark` (effet constellation d'étoiles), **Favicon universel (tous thèmes OS)** = verrouillé sur `samilab-v1-contrast-dark-{32,64}.png`. Swapper 7 étapes + sélecteur visuel ajoutés sur `http://design.test/`.
    - **Standard réutilisable `.agents/skills/sami-inline-feedback/` + portabilité `AGENTS.md` §2 :** skill standardisé pour la rétroaction intégrée sur page (passé en `<textarea>` multi-lignes auto-extensibles, `2 000` car. avec `\n` préservés, PHP 8.3 atomique `LOCK_EX` + protocole non destructif), pointeur portable ajouté dans `AGENTS.md` §2 pour tout modèle/client (Antigravity, Kilo, GPT, Claude), légende `Adopt / Borrow / Reject` et alignement enums `curation.php`.
  - **Phase A commité et poussé (`0f9ff62` sur `origin/feat/design-stage-2`) :** Brand Book (`http://design.test/brand-book/`), palette Minéral-Eucalyptus, polices OFL locales et logo HD raster approuvés par Richard ; 15 planches vérifiées et catalogue 50 sources CC0 (`RESEARCH-SOURCES.json`).
  - **Phase A (`0f9ff62`) + nouveau Hub vivant & Tableaux d'inspirations + rétrospective `AGENTS.md` validés, commités et poussés sur `origin/feat/design-stage-2` :**
    - **Racine `http://design.test/` (`design/index.html`) :** convertie en Hub vivant de maquettes principales (Observatory Clair/Sombre, Dossier 3 profondeurs, Librairie Cockpit, Wiki Contraintes, Planche Identité, Atlas 4 plaques Cold-Reader) avec emblème **logo HD raster à fond transparent** (`samilab-emblem-{light,dark}-128.png` + favicons adaptatifs `samilab-favicon-hd{,-dark}-64.png`, retrait du SVG artisanal rejeté) et contrôles de retour enregistrés en direct sur le NAS.
    - **2 tableaux dynamiques d'inspirations (`http://design.test/inspirations-style.html` & `http://design.test/inspirations-content.html`) :** 20 meilleures pages intérieures de référence (dont `audit.science/scorecard`, `audit.science/`, `ourworldindata.org`, `epoch.ai`, `press.asimov.com`, `ciechanow.ski/airfoil/`, `pudding.cool`, `distill.pub`, `80000hours.org`, `reports.opensafely.org`, `error.reviews`, `solvingmecfs.org`, `quantamagazine.org`, `worksinprogress.co`, `press.stripe.com`, `restofworld.org` + liens directs `fdaaa.trialstracker.net` et `examine.com/conditions/`), 19 captures live `1200×750` WebP auditées visuellement, badges explicites de chevauchement Style/Contenu.
    - **Persistance PHP 8.3 native sur le NAS (`design/api/curation.php` -> `design/data/curation-state.json`, ignoré par Git) :** votes (`Adopt`/`Borrow`/`Reject`), tags d'éléments, notes inline, ajout d'URLs et retours maquettes persistés atomiquement (`LOCK_EX`) + repli `localStorage`, sans passer par le chat.
    - **Archive Stage 1 & Brand Book préservés :** comparateur Stage 1 archivé proprement sur `http://design.test/stage-1.html` (`scripts/qa_design_stage1.py` `5/5 PASS`) ; Brand Book conservé dans `http://design.test/brand-book/` avec menu unifié (`scripts/qa_design_stage2.py` PASS).
    - **Exploration artistique Stitch & Mobbin :** plugins `Stitch Design` (connecté, projet `projects/10409833953557066709`) et `Mobbin` installés ; pistes consignées dans `design/DECISIONS.md` (`D-12`) et `memory/BOARD.jsonl` (`BRD-2026-009..010`).

- **Pilote #2 — Étape 1 v2 (`/design/`) : TERMINÉE, VÉRIFIÉE & FUSIONNÉE DANS `main` (2026-12-23)**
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

- **Prochain jalon immédiat (après `/grill-me` sur Phase A) :**
  - **Pilote #2 — Étape 2 Phase B (`design-stage-2` après feu vert `/grill-me` sur `http://design.test/brand-book/`) :** verrouiller `design/tokens/samilab-tokens.css`, convertir les 3 infographies conceptuelles en modules `<svg>` déterministes alimentés par Python/JSON et produire les prototypes statiques/PHP **Observatory**, **Librairie** et **Wiki**.
  - **Chantier Librairie (PostgreSQL + `pgvector` NAS → WHC Pro staging/prod MariaDB 10.11 Scope A) & Cron backup chiffré :** consignés dans `memory/BOARD.jsonl` (`BRD-2026-001`, `BRD-2026-002`).
  - **Chantier 0.2 (`wp-plugins/sami-governance/`) & Cron d'ingestion douce (NAS) :** prêts à s'appuyer sur `docs/ia-blog.md` (Observatory) et `library/schema/001_init.sql`.

- **Chantier actif (chat dédié) : Veille stratégique quotidienne (`tools/watch/` + automation `Sami Daily Strategic Watch`)**
  - **Recalibrage v2 (2026-12-28, `[antigravity / Gemini 4 Neon]`) :** veille haute-exigence silencieuse par défaut (`0` billet WP les jours sans signal `impact >= 4`, priorité Gemini/Antigravity & détection d'instructions Sami désuètes, recherche exploratoire des angles morts + audit de sources). Migration SQLite non destructive (`rejection_category`, `calibration_status`), sous-commandes CLI `calibration-audit`, `source-audit`, `backup-db`, micro-plugin WP autonome `wp-plugins/sami-watch-alerts/` activé sur `wordpress.test` (cloche non-lus indépendante du thème + protection `watch-alerts`/`daily-logs`/`watch-radar` + contrat dans `docs/ia-blog.md` §9).
  - **Note pour le chat de planification stratégique (backup global NAS → WHC) :** script chiffré AES-256 `scripts/backup-watch-whc.sh` (`sami_watch.db` + dump `wordpress.test` → WHC `~/backups/samilab-nas/`, rétention 14 j) prêt et vérifié en `--dry-run` ; configuration finale (`BACKUP_PASSPHRASE` dans `.env.deploy` + `crontab` NAS) reportée au chat de planification stratégique (`memory/BOARD.jsonl#BRD-2026-002`).

- **Chantier 0.1 (Serveur WHC Pro) : TERMINÉ**
  - DNS Cloudflare + SSL/TLS (Full Strict) sur `samilab.io`, `wiki.samilab.io`, `library.samilab.io` ; PHP 8.3 + MariaDB 10.11.19 LTS ; WordPress (`noindex`) ; MediaWiki configuré (CC BY 4.0).

- **Harnais local & gouvernance (`/var/www/samilab`) : OPÉRATIONNEL SOUS ANTIGRAVITY**
  - Environnement principal : **Antigravity** (`.agents/hooks.json` actif : `sync-vision`, `block-env-local`, `lint-php`). VS Code + Kilo Code (`.kilo/agent/sami-dev.md`) conservés en appoint.

- **Données sources externes (`data/solvingmecfs.org/`) — indépendant des thèmes WordPress**
  - 19 fichiers JSON (~26,6 Mo, ignorés par Git) + documentation `data/solvingmecfs.org.md`.

- **Thème WordPress temporaire (`wp-themes/sami-neon-A/`)**
  - Thème temporaire sur `wordpress.test`. Ne constitue pas une référence pour le chantier `/design/`.

## 2. Checkpoints en attente d'approbation humaine
- **Pilote #2 — Étape 2 (`feat/design-stage-2`, curation sur `http://design.test/` + exploration artistique Stitch) :** Richard vote/annote sur `http://design.test/inspirations-style.html`, `http://design.test/inspirations-content.html` et `http://design.test/` (`design/data/curation-state.json`) et évalue le premier essai artistique dans Stitch (`projects/10409833953557066709`) avant de converger vers les prototypes finaux / Phase B.
- **Fusion `feat/ia-sprint-1` -> `main` (chat de stratégie) :** les 8 arbitrages `/grill-me` sont verrouillés et commités sur `feat/ia-sprint-1`, prêt pour fusion sur `main`.

## 3. Points ouverts (non urgents — au moment opportun)
- **Vhost `http://ia.test` (NAS `sudo`) :** commande Apache2 prête à exécuter fournie dans `ia/index.html` et le résumé de checkpoint.
- **Vhost `http://design.test` :** actif sur Apache2 (`PHP 8.3` opérationnel sur `design/api/curation.php`).
- **Python `pip` / `venv` (`scipy`, `statsmodels`) sur le NAS (`sudo`) :** à installer lorsque le premier script d'analyse statistique sera lancé.
- **Synchronisation `VISION.md` :** `curl` fonctionne à nouveau ; migration vers `rclone` optionnelle plus tard si tu souhaites fermer le partage par lien.
