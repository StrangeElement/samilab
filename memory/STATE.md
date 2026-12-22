# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-22*

## 1. Focus immédiat (Phase 0 — Mode parallèle & exploratoire, ~10 min/jour)
- **Pilote #2 — Étape 1 bis (`/design/`, branche `feat/design-stage-1`) : VERROUILLÉE POST-`/grill-me` (2026-12-22) — PRÊTE POUR `/goal` NOCTURNE (APRÈS INSTALL CHROME/CHROMIUM NAS)**
  - Exécuté sur la branche locale isolée `feat/design-stage-1` (**zéro code HTML encore** — 5 arbitrages `/grill-me` verrouillés avec Richard ; aucun commit ni push) :
    - **Arbitrages `/grill-me` verrouillés (2026-12-22) :** (1) Tester A/B/C comme **3 univers complets distincts** dans `http://design.test` pour évaluer l'esthétique, puis **fusionner leurs patrons complémentaires par rôle** en Étape 2 ; (2) Élever le **coût d'opportunité / dividende économique récupérable qui file entre les doigts des États** (`$36–$51 Md/an` pré-COVID / `$149–$362 Md/an` post-COVID vs `$12M` NIH = `>3 000:1`) en **co-pilier dès le 1er écran (Couche 0)** avec graphique dédié ; (3) Valider les 6 palettes resserrées + 3 logos SVG adaptatifs libérés ; (4) Donner au `/goal` nocturne une **liberté exploratoire ambitieuse dans des rails fermés** (recherches sourcées additionnelles, visuels plus forts, test « Sceptique Hostile », escalade propre sur blocage) ; (5) Installer **Google Chrome / Chromium** sur le NAS Ubuntu 26.04 avant le lancement du `/goal`.
  - **Livrables Étape 1 bis produits et vérifiés :**
    1. `design/mecfs-macro-brief.md` — Portrait macro EM/SFC vérifié via **PubMed/PMC OA XML**, **OpenAlex**, **ClinicalTrials.gov API v2**, **Europe PMC**, **API live NIH RePORT RCDC (`FY2022–FY2025` réels)** et métadonnées factuelles locales (`data/solvingmecfs.org/`, zéro résumé copyright) : prévalence (`1,3 %` / `3,3 M` adultes US `PMID: 38085820`, Canada CCHS `1,4 %` 12+ `PMID: 25811400` & `1,6 %` 25+ `PMID: 28295128` + estimation secondaire IRSC `>580k`, `0,89 %` méta-analyse `PMID: 32093722`, `4,5 %` RECOVER post-COVID `HR 4,93` `PMID: 39804551`), sévérité (`0,469` EQ-5D / `-0,29` désutilité OLS >2× AVC `PMID: 26147503`, SF-36v2 `PCS 26,8` `PMID: 21619607`, emploi `89 % -> 35 %` vs SEP `93 % -> 60 %` `PMID: 29536371`), rémission (`5 %` `PMID: 15699087`), coût (`$36–$51 Md/an` pré-COVID / `$149–$362 Md/an` post-COVID), déficit NIH (`~7 %` du financement juste / `14×` `PMID: 32568148` ; **FY2025 réel : `$12M` EM/SFC vs `$112M` SEP, `$148M` Lupus, `$255M` Parkinson, `$422M` AVC**), pipeline ClinicalTrials.gov v2 live (`289` EM/SFC vs `2 819` SEP ; `9` Ph2/3 uniques [`8` Ph2, `2` Ph3, `1` combiné] vs `73` SEP / `82` Lupus / `63` PR), attrition (`1 034 -> 69`, `24,85 %` non rapportés, `1,06 %` sévères inclus), DecodeME (`8` loci `10.1101/2025.08.06.25333109`), 7 obstacles structurels, leviers IA haut ROI et **6 jeux de données prêts pour SVG (`S1–S6`)** (28 sources primaires vérifiées, 25 PMIDs uniques).
    2. `docs/ia-blog.md` & `design/BRIEF.md` (v3) — Refondation officielle du Pilier 1 (`samilab.io`) en **samilab Observatory** (`Observatory · Wiki · Library`), architecture fractale 4 niveaux (*Couche 0* macro `/` → *Couche 1* 6 dossiers vivants `/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/` → *Couche 2* `/dispatches/` & revues 3 profondeurs préservant 100 % la compatibilité `watch_cli.py`, les contrats HTML/wireframes `/methodology/` & `/corrections/`, les filtres WP, les schémas JSON complets `/wp-json/sami/v1/` et les 6 boutons privés → *Couche 3* Library/Wiki), libération du logo SVG adaptatif et nouvelle enveloppe de luminance resserrée.
    3. `.agents/skills/sami-art-direction/SKILL.md` — Doctrine durable de calibre Webby (OWID, The Pudding, NYT Graphics/Rest of World, Distill.pub, `DESIGN.md`/`getdesign.md`, `designprompts.dev`, `userinterface.wiki`, `dontmakeitugly.com`), enveloppe photophobie/anti-halation (Clair `74–82 %` L sans `#F4–#F5` et `--surface <= 85,0 %`, Sombre `16–22 %` L avec `--surface-alt >= 16,0 %` et `--text 82–88 %`, zéro `#FFFFFF`, prose AAA `>= 7:1`), règles SVG et checklist Anti-AI-Slop.
    4. `design/creative-brief-v2.md` — 3 thèses créatives d'Observatoire à architectures radicalement distinctes (Option A *Scrolled Evidence Atlas* Ardoise Minérale, Option B *Live Telemetry Cockpit* Calcaire Chaud / Graphite, Option C *Investigative Broadsheet & Dossier Deck* Sauge Eucalyptus / Épicéa avec `Atkinson Hyperlegible` `400`/`700`), 3 logos SVG libérés, 6 palettes vérifiées par script Python (Clair `76,5–80,0 %` L, Sombre `--bg 19,0–19,4 %` / `--surface-alt 16,3–16,5 %` / `--text 85,1–87,3 %`, prose AAA `7,60:1`–`9,83:1`, AA `>= 4,84:1`, `--focus-ring >= 4,88:1`, UI/chart `>= 3,81:1`), 4 SVG vérifiés par direction et **prompt `/goal` nocturne clé-en-main**.
  - **Livrables Stage 1 v1 (antérieurs sur `feat/design-stage-1`, à reconstruire lors du `/goal` nocturne) :**
    - `design/benchmark.md`, `design/DECISIONS.md`, `design/index.html`, `design/option-{a,b,c}.html`, `design/assets/*` (incluant les 23 polices OFL-1.1 `.woff2` conservées), `scripts/qa_design_stage1.py`.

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

- **Prochain jalon immédiat (post-validation Étape 1 bis) :**
  - **Pilote #2 — Étape 1 v2 (`/goal` nocturne sur `feat/design-stage-1`) :** après validation par Richard des 3–5 points clés de `design/creative-brief-v2.md`, exécuter le prompt `/goal` autonome pour reconstruire `http://design.test` (`index.html` + `option-{a,b,c}.html`) en 3 architectures **samilab Observatory** radicalement distinctes, avec QA Python élargie et QA visuelle Chrome 2 passes (`/browser` ou repli headless CLI/CDP).
  - **Pilote #2 — Étape 2 (`/design/` tokens & maquettes 3 piliers) :** après sélection humaine sur `http://design.test` (Option A, B, C ou hybride), verrouiller `design/tokens/samilab-tokens.css` et produire les prototypes statiques **Observatory**, **Librairie** et **Wiki**.
  - **Chantier 0.2 (`wp-plugins/sami-governance/`) & Cron d'ingestion douce (NAS) :** prêts à s'appuyer sur `docs/ia-blog.md` (Observatory) et `library/schema/001_init.sql`.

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
- **Pilote #2 — Étape 1 bis (`/design/` sur `feat/design-stage-1`) :** **5 arbitrages `/grill-me` verrouillés (2026-12-22)** — prêt pour installation Chrome/Chromium sur le NAS (`sudo`) puis lancement du prompt `/goal` nocturne (§7 de `design/creative-brief-v2.md`).
- **Fusion `feat/ia-sprint-1` -> `main` (chat de stratégie) :** les 8 arbitrages `/grill-me` sont verrouillés et commités sur `feat/ia-sprint-1`, prêt pour fusion sur `main`.

## 3. Points ouverts (non urgents — au moment opportun)
- **Vhost `http://ia.test` (NAS `sudo`) :** commande Apache2 prête à exécuter fournie dans `ia/index.html` et le résumé de checkpoint.
- **Vhost `http://design.test` (NAS `sudo`) :** commandes à fournir à Richard juste avant d'ouvrir le chat `/design/`.
- **Python `pip` / `venv` (`scipy`, `statsmodels`) sur le NAS (`sudo`) :** à installer lorsque le premier script d'analyse statistique sera lancé.
- **Synchronisation `VISION.md` :** `curl` fonctionne à nouveau ; migration vers `rclone` optionnelle plus tard si tu souhaites fermer le partage par lien.
