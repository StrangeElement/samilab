# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-25*

## 1. Focus immédiat (Phase 0 — Mode parallèle & exploratoire, ~10 min/jour)
- **Pilote #2 — Étape 2 Phase A (`feat/design-stage-2` : Brand Book, Identité Consolidée, 15 Visuels dont 4 Infographies Multidimensionnelles Cold-Reader & Portail `http://design.test/brand-book/`) : TERMINÉE, ENRICHIE, VÉRIFIÉE & PRÊTE POUR `/grill-me` AVANT PHASE B**
  - Exécuté sur la branche locale isolée `feat/design-stage-2` (zéro commit/push, zéro `design/tokens/samilab-tokens.css` encore — réservé Phase B après validation humaine) :
    - **Charte & Identité consolidée (« 1 Système Minéral-Eucalyptus, 3 Densités Canoniques » + Doctrine Cold-Reader Zéro Contexte) :** `design/brand-book/BRAND-BOOK.md` (§4.1 & §6.2 ajoutés) & `IMAGE_BRIEFS.md` unifient Option C (`7+5` + `3×2` Dossiers), Option B (rail `256px` + OWID Grapher + porte conjonctive `AND`) et Option A (3 profondeurs) sur une palette anti-photophobie (`#C2CBC8`/`#CFD8D5`/`#B6C0BC` Clair ; `#273136`/`#313D43`/`#232D31` Sombre, encre `#D4E0DE`), typographie `.woff2` locale (`Newsreader` + `Atkinson Hyperlegible` + `IBM Plex Mono` scopé, `font-synthesis: none`), ton sobre anti-hype, glossaire acronymes et comparaison explicite en **3 scénarios** (*Modèle actuel à rendement négatif actif < Inaction passive << Investissement biomédical gagnant*).
    - **Recherche primaire étendue & Catalogue Librairie (`design/brand-book/RESEARCH-SOURCES.json`, 50 sources CC0 vérifiées, zéro résumé copyright) :** 19 nouvelles études primaires vérifiées via PubMed E-utilities & Europe PMC OA (`Bonuck 2026 PMID: 41917225` `#1` pire sous-financement `<1 %` YLD sur 69 maladies & disparité sexe `5,2×` ; `Zhao 2023 PMID: 38011828` multiplicateur coût `2,27×` en forme sévère ; `Geraghty 2019 PMID: 28847166` `54–74 %` aggravés par GET sur `18 093` répondants ; `Tschopp 2023 PMID: 36852237` délai `6,7 ans` / `90,5 %` renvoyés au psychosomatique ; `Ghali 2022 PMID: 36292229` `OR = 0,98` ; `Bontempo 2025 PMID: 40310228` `N = 11 307` ; `Vyas 2022 PMID: 35501074` `1 418` familles / `30` pays ; `Shan 2026 PMID: 43214507`) intégrées dans `design/mecfs-macro-brief.md` (Datasets S7–S9) + 3 pistes consignées dans `memory/BOARD.jsonl` (`BRD-2026-006..008`).
    - **Architecture hybride de marque & 15 planches visuelles (`design/brand-book/assets/*.png`) :** 3 micro-SVG autonomes dual-mode + 11 planches Nano Banana recalibrées en Pass 2 + **4 nouvelles infographies multidimensionnelles Retina `1920×1280` générées par Python/Chrome (`scripts/render_cold_reader_plates.py`, `78,77 %` luma, `0,0000 %` glare)** : `infographic-three-scenarios.png`, `infographic-negative-return-loop.png`, `infographic-funding-disability-quadrant.png`, `infographic-cold-reader-60s.png`.
    - **Portail de revue & QA complète :** `design/brand-book/index.html` (`portal.css`, `portal.js`), validé par `scripts/qa_design_stage2.py --mode all` (`15/15` PIL pass, `0` blanc pur, `19+19` contrastes AAA/AA/3:1, `0px` overflow `1440×900` & `390×844 A+`, `0` collision SVG, `4/4` tests interactifs) et sans régression sur `scripts/qa_design_stage1.py` (`5/5 PASS`).
    - **Consignation & Checkpoint :** `design/DECISIONS.md` (§5 `D-07..D-11`), `memory/STATE.md`, `memory/BOARD.jsonl` et `memory/WORKLOG.md` mis à jour.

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
- **Pilote #2 — Étape 2 Phase A (`feat/design-stage-2`, `/grill-me` avant Phase B) :** Brand Book (`http://design.test/brand-book/`), 3 micro-SVG, 15 planches visuelles vérifiées (11 Nano Banana + 4 infographies multidimensionnelles Cold-Reader / Rendement Négatif), catalogue 50 sources CC0 (`RESEARCH-SOURCES.json`) et `D-07..D-11` prêts pour revue humaine (~10 min) avant commit Phase A et ouverture de la Phase B (`design/tokens/samilab-tokens.css` + prototypes/implémentations Observatory, Library et Wiki).
- **Fusion `feat/ia-sprint-1` -> `main` (chat de stratégie) :** les 8 arbitrages `/grill-me` sont verrouillés et commités sur `feat/ia-sprint-1`, prêt pour fusion sur `main`.

## 3. Points ouverts (non urgents — au moment opportun)
- **Vhost `http://ia.test` (NAS `sudo`) :** commande Apache2 prête à exécuter fournie dans `ia/index.html` et le résumé de checkpoint.
- **Vhost `http://design.test` (NAS `sudo`) :** commandes à fournir à Richard juste avant d'ouvrir le chat `/design/`.
- **Python `pip` / `venv` (`scipy`, `statsmodels`) sur le NAS (`sudo`) :** à installer lorsque le premier script d'analyse statistique sera lancé.
- **Synchronisation `VISION.md` :** `curl` fonctionne à nouveau ; migration vers `rclone` optionnelle plus tard si tu souhaites fermer le partage par lien.
