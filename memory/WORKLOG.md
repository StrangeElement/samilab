# JOURNAL DE BORD INTER-AGENTS (WORKLOG.md)
*Format obligatoire : Date | Modèle / Rôle | Action réalisée | Fichiers touchés | Notes pour la suite*

---

### 2026-11-23 — Gemini 4 Neon / sami-dev (Ajout des 12 sources JSON GitHub `solvingmecfs.org`) `[model: Gemini 4 Neon]`
- **Action :** Téléchargement et validation des 12 fichiers JSON sources du dépôt `michaeljelly/solvingmecfs` dans `data/solvingmecfs.org/github/` (`site-src/data/{funding,graph,project-counts,projects,treatments,trials-live,trials-watch,trials}.json`, `kb/cohorts.json`, `treatme/{treatme,map}.json`, `lit/library.json`, ~19,7 Mo). Mise à jour de `data/solvingmecfs.org.md` avec l'inventaire, les schémas, le graphe de relations complet, la confirmation du champ `f` (`focus: primary`) et un avertissement explicite de conformité licence/copyright concernant les 6 277 `abstract` éditeurs présents dans `github/lit/library.json`. Contrôle `./scripts/check-git-security.sh` OK. Aucun commit.
- **Fichiers :** `data/solvingmecfs.org/github/**` (12 fichiers JSON), `data/solvingmecfs.org.md`, `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Richard tranche la stratégie Git (`.gitignore` recommandé pour `data/solvingmecfs.org/` à ~26,6 Mo, en particulier pour `github/lit/library.json` qui contient des résumés sous copyright, tout en versionnant `data/solvingmecfs.org.md`).

### 2026-11-23 — Gemini 4 Neon / sami-dev (Téléchargement et documentation des données ouvertes `solvingmecfs.org`) `[model: Gemini 4 Neon]`
- **Action :** Découverte et téléchargement des 7 endpoints JSON publics de `https://solvingmecfs.org/` dans `data/solvingmecfs.org/` (`atlas-data.json`, `catalogue.json`, `cohorts-severity.json`, `library-data.json`, `orgs-data.json`, `research-data.json`, `trials-data.json`, ~6,89 Mo, JSON validé). Analyse programmatique des schémas, cardinaux, valeurs énumérées, clés minifiées (vérifiées dans le JS du site) et relations inter-fichiers, puis rédaction de la documentation technique Open Source en anglais `data/solvingmecfs.org.md`. Validation `./scripts/check-git-security.sh` OK. Aucun commit.
- **Fichiers :** `data/solvingmecfs.org/*.json` (7 fichiers), `data/solvingmecfs.org.md`, `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Revue par Richard (et décision de suivi Git vs `.gitignore` pour les ~6,89 Mo de JSON si souhaité) avant commit.

### 2026-11-23 — Gemini 4 Neon / sami-dev (Création thème WordPress `Sami Neon A` + architecture éditoriale QG) `[model: Gemini 4 Neon]`
- **Action :** Création du thème classique PHP 8.3 `Sami Neon A` (`wp-themes/sami-neon-A/`, 19 fichiers, zéro build, zéro dépendance externe/CDN/Gravatar) conçu autour de la vision `VISION.md` comme Quartier Général & Centre de Commande : palette « Mineral Paper » + « Observatory Night » 100 % WCAG AAA (toutes les paires texte, liens `#0E4B8F` et badges Tier A/B/C vérifiées ≥ 7,1:1 par script PHP, zéro `#FFFFFF`), barre 3 piliers (`samilab.io` / `wiki.samilab.io` / `library.samilab.io`), contrôles ME/CFS anti-flash (`Text: A/A+` + `Dark/Pale Mode`), page d'accueil QG avec télémétrie réelle + bandeau Master Plan auto-synchronisé depuis `/master-plan/` + séparation native *Major Updates* vs *Daily Logs* en 1 clic (timeline opérationnelle compacte), template dédié `page-master-plan.php` (matrice ROI + suivi chronologique en direct), dossiers `single.php` avec TOC généré côté serveur + copie de citation `CC BY 4.0`, et canal de commentaires de gouvernance réservé aux éditeurs avec détection automatique du statut (`Awaiting Sami` / `Handled`). Enrichissement de `wordpress.test` via `./scripts/wp-bridge.sh` (pages `master-plan`, `methodology`, `about`, nouvelle page `media-outreach` avec spécimen d'infographie SVG Édition Pâle, et 5 publications phares datées en tête de flux). Validation : `./scripts/sync-wp-links.sh` (symlink `sami-neon-A` créé), `php -l` OK (16 fichiers PHP), `node --check` OK, zéro `#FFFFFF`, tests HTTP 200 live sur toutes les routes avec zéro erreur PHP, `./scripts/check-git-security.sh` OK. Aucun commit.
- **Fichiers :** `wp-themes/sami-neon-A/*` (19 fichiers), `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Richard active `Sami Neon A` et l'inspecte visuellement sur `wordpress.test` (connecté et déconnecté pour vérifier le canal de gouvernance), puis valide avant commit.

### 2026-11-23 — anthropic/claude-fable-latest / sami-dev (Création thème WordPress `Sami Fable Theme A`) `[model: anthropic/claude-fable-latest]`
- **Action :** Création de la variante A/B `Sami Fable Theme A` (`wp-themes/sami-fable-a/`), thème classique PHP sans build ni dépendance externe : palette Édition Pâle Accessible + Dark Mode (`data-theme="dark"`, bouton `aria-pressed` persistant en `localStorage`, `prefers-color-scheme` à la première visite, script anti-flash inline dans `<head>`, repli CSS sans JS), en-tête `samilab` + slogan, menus `primary` / `footer`, filtres de catégories, badges catégorie / Tier, attribution auteur + modèle, tableaux, citations, pagination, commentaires imbriqués (sans avatars Gravatar), mention `CC BY 4.0`. Contrastes calculés par script PHP (pas de calcul mental) : texte courant ≥ 7:1 dans les deux modes ; liens Science Blue `#1464B8` à 5,08–5,47:1 (AA seulement, palette imposée conservée). Validation : `./scripts/sync-wp-links.sh` (symlink `sami-fable-a` créé), `php -l` OK sur 9 fichiers PHP, `node --check` OK, zéro `#FFFFFF`, `./scripts/check-git-security.sh` OK (seuls les `.example` attendus sont signalés). Aucun commit.
- **Fichiers :** `wp-themes/sami-fable-a/*` (11 fichiers), `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Richard active et inspecte le thème sur `wordpress.test`, tranche le contraste des liens et la convention de tags (`tier-*`, `model-*`), puis autorise le commit.

### 2026-11-23 — google/gemini-4-hydrogen / sami-dev (Création thème WordPress `Sami Theme A`)
- **Action :** Création du thème classique PHP `Sami Theme A` (`wp-themes/sami-a/`) sans build step : palette Édition Pâle Accessible (`#EAEEF3` / `#F4F6F9`, zéro `#FFFFFF`) + Dark Mode (`#121824` / `#1A2333`, toggle `localStorage` + `prefers-color-scheme` avec script anti-flash dans `<head>`), emplacements de menus `primary` et `footer`, filtres de catégories, badges `Tier-A`/`Tier-C`, tableaux responsifs et commentaires imbriqués. Ajout de `scripts/sync-wp-links.sh` (absent du dépôt malgré la référence `AGENTS.md`) et création du symlink vers `/var/www/wordpress/wp-content/themes/sami-a`. Validation : `php -l` OK sur les 9 fichiers PHP, zéro `#FFFFFF` détecté, `./scripts/check-git-security.sh` OK.
- **Fichiers :** `wp-themes/sami-a/*` (11 fichiers), `scripts/sync-wp-links.sh`, `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Richard active et inspecte `Sami Theme A` sur `wordpress.test`, puis autorise le commit.

### 2026-11-21 — Claude Opus / sami-orchestrator (Clôture installation NAS)
- **Action :** Richard confirme l'installation complète du NAS (étapes 1 à 5 du guide). Inbox resynchronisée : aucune nouvelle directive ; chemin des agents corrigé dans la source (point ouvert résolu). Chantier harnais clos.
- **Fichiers :** `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Richard choisit Chantier 0.3 (Librairie) ou 0.2 (`sami-governance`).

### 2026-11-21 — Claude Opus / sami-orchestrator (Validation Gate : convention test + garde-fous)
- **Action :** Revue `git status` / `git diff` : zéro secret, périmètre conforme. Ajout `AGENTS.md` §0 (garde-fous tokens/périmètre, exception « vérifier et commiter+pousser ») et convention mot de passe `test` limitée au NAS de test ; `setup-nas-sami-dev.sh` applique `test` par défaut (surchargeable, rejet quotes/backslashes, `ALTER USER` idempotent) ; guide NAS aligné ; `INBOX.md` synchronisé ; nouveau `scripts/check-git-security.sh` (755) ; `.gitkeep` pour `library/exports/` et `library/static_cache/` ; `.kilo/kilo.jsonc` (schéma seul).
- **Fichiers :** `AGENTS.md`, `README-INSTALLATION-NAS.md`, `memory/INBOX.md`, `scripts/setup-nas-sami-dev.sh`, `scripts/check-git-security.sh`, `.kilo/kilo.jsonc`, `library/exports/.gitkeep`, `library/static_cache/.gitkeep`, `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Richard exécute `README-INSTALLATION-NAS.md` ; puis Chantier 0.3 ou 0.2.

### 2026-11-20 — Fable / sami-orchestrator (Intégration Inbox + audit de sécurité Git)
- **Action :** Directives [ID: 2026-11-18-01] et [ID: 2026-11-20-01] complétées : source unique des rôles (`.kilo/agent/<slug>.md`), délégation automatique Opus → Sonnet (outil `task`, ex-`new_task`), tag A/B du Fast Worker, standards des modèles spécialisés Phase 1 et quota cron ajoutés à `AGENTS.md` (§6). Aucun fichier `.kilocodemodes` ; aucune référence hors mentions historiques.
- **Audit Git :** aucun secret suivi (`.env.local` / `.env.deploy` ignorés, mode 600 ; seuls les `.example` sont suivis ; aucune clé privée). Écarts : pas de `.gitattributes` racine (`eol=lf` limité à `scripts/`), `LICENSE` et `.vscode/tasks.json` en CRLF localement, `scripts/*.sh` en 755 non commité.
- **Correctifs approuvés par Richard :** `.gitattributes` racine (`* text=auto eol=lf`) ajouté ; bit exécutable (755) des `scripts/*.sh` commité.
- **Fichiers :** `AGENTS.md`, `.gitattributes` (nouveau), `scripts/*.sh` (mode), `memory/ROADMAP.md`, `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Corriger le chemin des agents dans le Google Doc Inbox ; Richard exécute `README-INSTALLATION-NAS.md` ; puis Chantier 0.3 ou 0.2.

### 2026-11-20 — Claude Opus / sami-architect-opus (Port SSH de production)
- **Action :** Port SSH de l'hébergement retiré des fichiers suivis : `WHC_PORT` devient obligatoire dans `.env.deploy` (plus de valeur par défaut) ; précision que le NAS de dev utilise le port 22.
- **Fichiers :** `.env.deploy.example`, `scripts/deploy-whc.sh`, `memory/ROADMAP.md`, `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Validation Gate par `sami-orchestrator`.

### 2026-11-20 — Fable / sami-orchestrator (Validation Gate du checkpoint harnais)
- **Action :** Synchronisation de `memory/INBOX.md` ; directive [ID: 2026-11-20-01] vérifiée et consignée ; revue complète de `git status` / `git diff` (zéro secret ajouté, zéro changement de mode, périmètre conforme) ; commit du checkpoint.
- **Fichiers :** `memory/INBOX.md`, `memory/STATE.md`, `memory/WORKLOG.md`.
- **Suite :** Richard exécute `README-INSTALLATION-NAS.md` (étapes 1 à 5) ; trancher le point ouvert sur le port SSH dans les fichiers suivis ; puis Chantier 0.3 ou 0.2.

### 2026-11-20 — Claude Opus / sami-architect-opus (Audit de cohérence du harnais)
- **Action :** Audit complet ; intégration de la directive Inbox [ID: 2026-11-18-01] ; suppression du push automatique (cron) au profit d'une Validation Gate de l'Orchestrateur (seul committer, approbation explicite de Richard) ; fiabilisation de `setup-nas-sami-dev.sh` (idempotent, permissions ciblées sans pollution Git, secrets en 600/640, mot de passe DB via variable d'environnement, utilisateur DB `localhost` + `127.0.0.1`) ; garde HTML dans `sync-inbox.sh` ; mot de passe admin en Argon2id.
- **Migration agents :** `.kilocodemodes` (format legacy) remplacé par `.kilo/agent/<slug>.md` (frontmatter `mode` + `permission`) : `git add/commit/push` refusés (`deny`) pour architect/coder/fast-worker, Challenger sans édition, Orchestrator avec commit/push sur confirmation (`ask`).
- **Fichiers :** `AGENTS.md`, `.kilo/agent/*.md` (nouveau), `.kilocodemodes` (supprimé), `.gitignore`, `.env.local.example` (nouveau), `README-INSTALLATION-NAS.md`, `library/config.example.php`, `scripts/setup-nas-sami-dev.sh`, `scripts/sync-inbox.sh`, `scripts/deploy-whc.sh`, `scripts/auto-git-sync.sh` (supprimé), `memory/STATE.md`, `memory/ROADMAP.md`, `memory/WORKLOG.md`.
- **Suite :** Validation Gate par `sami-orchestrator`, puis exécution du guide d'installation par Richard.

### 2026-11-19 — Richard (manuel)
- **Action :** Migration Roo Code → Kilo Code (`.roorules` → `AGENTS.md`, `.roomodes` → `.kilocodemodes`), ajout du pont Inbox (`scripts/sync-inbox.sh`, `memory/INBOX.md`, `.vscode/tasks.json`), dépôt relié à GitHub.

### 2026-11-16 — Gemini Pro (Initialisation Phase 0 — v3 OSS)
- **Action :** Mise à jour intégrale de l'archive d'initialisation (`/var/www/samilab`) pour intégrer la règle universelle Open Source : code, commentaires de code, schémas SQL et commits Git 100 % en anglais (tout en maintenant les échanges avec Richard en français), ajout de la licence MIT + CC BY 4.0 + CC0 (`LICENSE`, `README.md`) et isolation des identifiants de déploiement dans `.env.deploy` (ignoré par Git).
- **Fichiers créés :** `README.md`, `LICENSE`, `README-INSTALLATION-NAS.md`, `/memory/ROADMAP.md`, `/memory/STATE.md`, `/memory/WORKLOG.md`, `.roorules`, `.roomodes`, `.gitignore`, `.env.deploy.example`, `library/config.example.php`, `scripts/setup-nas-sami-dev.sh`, `scripts/auto-git-sync.sh`, `scripts/deploy-whc.sh`.
- **Notes pour l'Orchestrateur :** L'architecture de la Librairie (`library/`) est en **PHP 8.3 natif (PDO, sans framework lourd)** sur **MariaDB 10.11**. Tout code et commentaire de code doit être rédigé en anglais. Zéro secret ou information privée dans les fichiers suivis par Git.
