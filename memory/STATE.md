# ÉTAT ACTIF DU PROJET SAMI (STATE.md)
*Dernière mise à jour : 2026-12-22*

## 1. Focus immédiat (Phase 0 — Mode parallèle & exploratoire, ~10 min/jour)
- **Pilote #2 — Étape 1 v2 (`/design/`, branche `feat/design-stage-1`) : TERMINÉE & VÉRIFIÉE (PASS 2 CHROME 159 = 0 DÉFAUT) — PRÊTE POUR CHECKPOINT `/grill-me` SUR `http://design.test`**
  - Exécuté de bout en bout en mode `/goal` sur la branche locale isolée `feat/design-stage-1` (aucun commit ni push ; `design/tokens/samilab-tokens.css` non créé — réservé Étape 2) :
    - **Recherche économique primaire additionnelle vérifiée via Europe PMC OA XML (`design/mecfs-macro-brief.md`, 31 sources primaires) :** ajout d'EUROMENE `Pheby et al. 2020` (`PMID: 32272608`, ~40 Md€/an Europe extrapolé UK), Australie `Close et al. 2020` (`PMID: 32974259`, AUD $14,5 Md/an dont 70 % perte de revenus & AUD $858M dépenses publiques santé) et Allemagne `Gandjour 2024` (`PMID: 39024303`, €2,6 Md valeur sociétale / €676M R&D publique optimale pour 1 médicament = 56× le budget annuel NIH EM/SFC).
    - **Reconstruction complète de `http://design.test` en 3 architectures d'Observatoire radicalement distinctes** dans l'enveloppe de luminance resserrée (zéro `#FFFFFF`, Clair `--bg 76,5–80,0 %` L / `--surface <= 84,7 %` L, Sombre `--bg 19,0–19,4 %` L / `--surface-alt >= 16,3 %` L / `--text 85,1–87,3 %` L, prose AAA `7,60:1–9,83:1`, AA `>= 4,84:1`, UI/chart `>= 3,81:1`, 3 logos `<svg class="sami-brand-mark">` adaptatifs libérés, 4+ SVG vérifiés par direction, 6 dossiers vivants, 6 actions privées éditeurs) :
      1. `design/option-a.html` + `option-a.css` — *The Scrolled Evidence Atlas* (*The Pudding × OWID*, Ardoise Minérale, `Source Serif 4` + `Inter` + `JetBrains Mono`, toggles Hero EQ-5D/SF-36 & Chapitre II Dividende/NIH vs Pipeline CT.gov v2).
      2. `design/option-b.html` + `option-b.css` — *The Live Telemetry Cockpit* (*OWID Grapher × Instrument Suisse*, Calcaire Chaud / Graphite, `IBM Plex Sans/Mono`, rail persistant `256px` + tiroir mobile, OWID Grapher 4 jeux de données × onglets `Chart | Table | Citations` + simulateur de porte `AND` interactif).
      3. `design/option-c.html` + `option-c.css` — *The Investigative Broadsheet & Dossier Deck* (*NYT Graphics × Rest of World × Atkinson Hyperlegible*, Sauge Eucalyptus / Épicéa, `Newsreader` + `Atkinson Hyperlegible` `400`/`700`, Une `7+5` avec `[IN 30 SECONDS · 5 MYTHS DEMOLISHED BY DATA]`, grille `3×2` de 6 plaques dossiers avec mini-SVG `220×56`).
      4. `design/index.html`, `comparator.css`, `base.css`, `app.js` — Comparateur resserré dans la nouvelle enveloppe, isolation iframe, anti-flash `<head>`, sync bidirectionnelle `theme`/`scale` et tous les contrôleurs interactifs v2.
    - **QA impitoyable (100 % PASS) :** `scripts/qa_design_stage1.py` élargi (`5/5 PASS`), `./scripts/check-git-security.sh` (`PASS`), audit rhétorique *« Hostile Skeptic »* (0 titre passif, 5 objections démontées dès la Couche 0), et **QA visuelle Chrome 159 headless CDP en 2 passes** (`16/16` captures `1440×900` & `390×844 A+` Clair/Sombre + `4/4` suites interactives : 14 défauts Pass 1 détectés et corrigés → **Pass 2 = 0 débordement, 0 erreur console/réseau, 0 collision/coupure SVG**). Consigné dans `design/DECISIONS.md`.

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

- **Prochain jalon immédiat (post-Stage 1 v2) :**
  - **Checkpoint `/grill-me` humain sur `http://design.test` :** Richard inspecte les 3 univers reconstruits (Options A, B, C en Clair/Sombre + `A`/`A+` + Split Compare), sélectionne le système esthétique gagnant et tranche la fusion des patrons complémentaires par rôle pour l'Étape 2, puis autorise le commit sur `feat/design-stage-1`.
  - **Pilote #2 — Étape 2 (`/design/` tokens & maquettes 3 piliers) :** verrouiller `design/tokens/samilab-tokens.css` et produire les prototypes statiques **Observatory**, **Librairie** et **Wiki**.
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
- **Pilote #2 — Étape 1 v2 (`/design/` sur `feat/design-stage-1`) :** Reconstruction Webby complète des 3 directions d'Observatoire + comparateur + QA Python (`5/5 PASS`) + QA Chrome 159 Pass 2 (`0` défaut sur `16/16` captures & `4/4` suites interactives) — **en attente d'inspection humaine sur `http://design.test`, de `/grill-me` (sélection esthétique + fusion par rôle Étape 2) et d'approbation `git commit`**.
- **Fusion `feat/ia-sprint-1` -> `main` (chat de stratégie) :** les 8 arbitrages `/grill-me` sont verrouillés et commités sur `feat/ia-sprint-1`, prêt pour fusion sur `main`.

## 3. Points ouverts (non urgents — au moment opportun)
- **Vhost `http://ia.test` (NAS `sudo`) :** commande Apache2 prête à exécuter fournie dans `ia/index.html` et le résumé de checkpoint.
- **Vhost `http://design.test` (NAS `sudo`) :** commandes à fournir à Richard juste avant d'ouvrir le chat `/design/`.
- **Python `pip` / `venv` (`scipy`, `statsmodels`) sur le NAS (`sudo`) :** à installer lorsque le premier script d'analyse statistique sera lancé.
- **Synchronisation `VISION.md` :** `curl` fonctionne à nouveau ; migration vers `rclone` optionnelle plus tard si tu souhaites fermer le partage par lien.
