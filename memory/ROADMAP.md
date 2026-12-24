# **PROJET SAMI — CARNET DE ROUTE & MÉMOIRE À MOYEN TERME**
*Document de référence opérationnel et mémoire d'état évolutive pour l'IA. Les développements détaillés (prompts, vision produit) figurent dans le document principal « Sami: an ME/CFS research agent » (miroir lecture seule dans `/memory/VISION.md`).*

# **1. Contexte humain et règles de collaboration (Priorité absolue)**
- **Profil :** Développeur full-stack et administrateur système expérimenté, webmestre et membre du comité du forum scientifique international [S4ME](https://s4me.info).
- **Contrainte de santé :** Vivant avec l'EM/SFC (encéphalomyélite myalgique / syndrome de fatigue chronique), impliquant une réserve d'énergie limitée et la présence de brouillard cérébral (*brain fog*).

## **Directives d'interaction pour l'IA**
1. **Format court et digeste :** Réponses concises, aérées et fortement structurées. Proscrire les blocs de texte denses.
2. **Progression séquentielle :** Avancer une étape à la fois et maintenir ce carnet à jour pour décharger la mémoire de travail humaine.
3. **Mise en page directe :** Présenter les livrables directement sous forme structurée sans conteneurs de code Markdown pour le texte.
4. **Analyse de besoin sous-jacent :** Appliquer le principe *« la réponse à la question n'est pas toujours la solution au problème »* en recherchant systématiquement la méthode la plus simple et structurante.
5. **Bilinguisme opérationnel (Français / Anglais OSS) :** Communiquer en **français** avec l'humain, mais rédiger **100 % du code, des commentaires de code, des noms de variables/tables, des messages de commit Git et de la documentation technique Open Source en anglais**.

# **2. Objectifs stratégiques et lien avec S4ME**
- **Mission principale :** Contribuer à la découverte d'une solution biologique à l'EM/SFC (traitement curatif ou équivalent fonctionnel) via des actions à haut ratio impact/effort.
- **Soutien à S4ME :** Mettre l'infrastructure automatisée au service des objectifs du forum [s4me.info](https://s4me.info).

## **Stratégie de déploiement en trois phases**
| Phase | Statut | Périmètre d'exécution | Objectifs & Modalités |
| :--- | :--- | :--- | :--- |
| **Phase 0** | En cours | Initialisation & Socle technique (Infrastructure & Outils sur mesure) | Mise en place initiale distincte du fonctionnement régulier : installation des 3 sites, création du micro-plugin WordPress de gouvernance des commentaires, développement de l'API REST à 3 clés et du frontend PHP 8.3 à cache statique de la Librairie, et configuration de base de MindStudio. |
| **Phase 1** | À venir | Fonctionnement régulier autonome (Hébergement personnel *samilab.io*) | Exécution quotidienne autonome du plan directeur par Sami, validation du concept et rodage des workflows sans impacter l'infrastructure officielle de S4ME. |
| **Phase 2** | Projetée | Intégration [S4ME](https://s4me.info) | Connexion en lecture seule aux contenus publics via API XenForo (`node:read`, `thread:read`), respect de l'anonymat et migration éventuelle après validation du comité. |

## **Arbitrages stratégiques verrouillés (Phase 1 — révisés 2026-12-12 après Red-Team)**
1. **Rythme réel & mode d'exécution :** moyenne de **~10 minutes/jour** (0 min à 1 h selon l'énergie EM/SFC). Progression **parallèle, atomique, fluide et exploratoire** (aucun plan séquentiel rigide, zéro pression de KPI artificiels) : plusieurs chantiers indépendants avancent par petites touches dans des chats dédiés et doivent rester propres en cas de pause prolongée.
2. **Public cible, langue & signature UX « 3 profondeurs » :** lectorat scientifique rigoureux mais lisible (patients informés type S4ME + chercheurs/cliniciens), **anglais public**, confort cognitif/visuel EM/SFC prioritaire (zéro `#FFFFFF`). Signature transversale **« 3 niveaux de profondeur » (*Would you like to know more? — and some more*)** déclinée sur textes, graphiques et vidéos.
3. **Découplage Architecture d'information (IA) → Design :** l'IA et la modélisation des données se font **avant** le design visuel en **2 chats dédiés** :
   - *Chat IA 1 — Vue d'ensemble + Blog + Wiki :* sous-projets fixes du Blog (`Master Plan`, `Research Log`, `Watch Radar`, revues, `AI & Methods`, pages R&D `/methodology` et `/corrections`, pilotage rapide par **boutons d'action UI** + commentaires privés) et cadre stratégique haut niveau du Wiki.
   - *Chat IA 2 — Librairie :* analyse exhaustive du modèle de données (amorcé sur `solvingmecfs.org`), graphe riche d'entités/relations (études, modalités, organes, molécules…), filtrage multi-critères non-additif (seuils stricts par défaut), choix BD/fichiers/cache.
4. **Rôles canoniques zéro-doublon des 3 piliers + `tools/watch/` :**
   - `library.samilab.io` = foyer canonique de **chaque étude** (métadonnées riches, graphe de relations, filtres multi-critères, tableaux de bord globaux). **Calcul, ingestion, `FULLTEXT` et résumés sous copyright 100 % locaux (NAS/Mac M4) → WHC Pro strictement Lecture Seule** (HTML/JSON statiques et/ou MariaDB `SELECT`-only ; schémas SQL 100 % dans Git ; zéro 3e clé API `schema` ; zéro SQL croisé depuis WordPress).
   - `samilab.io` = flux chronologique (page d'accueil 100 % signal scientifique ME/CFS ; *Master Plan*, *Daily Logs* et *AI & Methods* publics en 1 clic dans des sections dédiées ; commentaires privés + boutons d'action UI).
   - `wiki.samilab.io` = **mémoire à long terme et point de départ des agents de recherche** (pistes prometteuses, avenues fermées, connaissances structurantes sur la biologie EM/SFC et la stratégie Sami — pas une encyclopédie grand public ; évolutif, citation obligatoire DOI/PMID/`library`).
   - `tools/watch/` = base SQLite locale opérationnelle (recalibrée dans son chat dédié vers un seuil de pertinence élevé + boutons d'action UI), exclusion dure Phase 1 de `s4me.info` (mentions publiques externes uniquement).
5. **Orchestration hybride local-first :** maximiser tout ce qui tourne en local (**NAS 24/7 + Antigravity + Python + Mac M4 16 Go + API directes**). L'option **MindStudio** reste ouverte si elle fait clairement sens pour une autonomie avancée plus tard (API agnostiques, aucun plan actif d'y migrer). Ajout d'une **tâche cron d'ingestion douce** sur le NAS pour télécharger graduellement les sources Open Access issues de `solvingmecfs.org` sans surcharger les serveurs.
6. **Publication en 2 voies & transparence IA :**
   - *Voie 1 — Déterministe / Code-vérifiée (auto-publiable sans risque même pendant une pause) :* alertes vérifiées par code/API (DOI/PMID/NCT), logs, index, métadonnées Étape 1.
   - *Voie 2 — Interprétative / Fort enjeu (`pending` avec revue humaine durant le rodage, automatisable ensuite) :* revues critiques majeures, debunking, outreach, médias phares.
   - Affichage explicite du modèle/version, du statut (`Autonomous` vs `Human-reviewed`), des errata (`/corrections`) et de la licence (`CC BY 4.0` / `CC0`).
7. **Design (`/design/` — nourri par les 2 chats IA) :** 2 étapes (Exploration visuelle → Système & Maquettes), **3 directions visuelles** (dont une 3e très distincte côté style), vhost local `http://design.test`, liberté d'exploration de palette (Édition Pâle `#EAEEF3` comme point de départ, priorité accessibilité sans `#FFFFFF`), logo adaptatif basé sur `resources/` (~90 % satisfaisant), Wiki inclus dans l'identité globale sans limite CSS artificielle.

# **3. Architecture cognitive et matérielle**
```text
                 +-----------------------------------+
                 |    MindStudio (Orchestration)     |
                 |  - Gestion des Secrets / API Keys |
                 |  - Tâches programmées (Cron)      |
                 |  - Routage de services (Router)   |
                 +-----------------+-----------------+
                                   |
         +-------------------------+-------------------------+
         |                                                   |
         v                                                   v
+-------------------------------+         +-------------------------------+
| Orchestrateur(s)              |         | Sous-agents ouvriers          |
| (Claude, GPT/o3, Gemini Pro)  | ------> | (Gemini Flash, etc.)          |
| - Planification globale       |         | - Collecte & extraction       |
| - Contrôle qualité & édition  |         | - Génération de brouillons    |
+-------------------------------+         +-------------------------------+
```

## **Harnais de développement Phase 0 (Local NAS + Antigravity + VS Code / Kilo Code + Git Cloud)**
- **Environnement principal (Antigravity) & secondaire (VS Code + Kilo Code) :** Pilotage directement sur le NAS Ubuntu (`/var/www/samilab`). Règles globales dans `AGENTS.md`, hooks déterministes Antigravity dans `.agents/hooks.json` (`SessionStart` synchronisation de `memory/VISION.md`, `PreToolUse` blocage d'accès direct à `.env.local`/`.env.deploy`, `PostToolUse` `php -l` automatique). La configuration VS Code + Kilo Code (`.kilo/agent/sami-dev.md`, tâche `.vscode/tasks.json`) est conservée en appoint. Règle de cohabitation Git : ne jamais exécuter Antigravity et Kilo simultanément sur le dépôt ; commiter et mettre à jour `STATE.md` / `WORKLOG.md` avant de basculer.
- **Cloisonnement système (`sami-dev`) :** Exécution sous un utilisateur Linux dédié sans privilèges `sudo`, limité strictement aux dossiers du projet (`/var/www/samilab`) et à la base MariaDB de test (`samilab_library_test`), rendant toute suppression accidentelle de l'OS physiquement impossible.
- **Miroir Vision (Google Drive → `/memory/VISION.md`) :** `scripts/sync-drive.sh` télécharge en lecture seule le document Google Drive *« Sami: an ME/CFS research agent »* vers `/memory/VISION.md` (zéro token IA), déclenché automatiquement à l'ouverture de session Antigravity (`.agents/hooks.json`) et de VS Code (`.vscode/tasks.json`). Les anciens ponts `INBOX`/`OUTBOX` sont retirés.
- **Facturation & quota cron (Kilo Pass Starter / quotas API) :** Les futurs scripts cron d'ingestion/analyse respecteront un quota quotidien strict préservant un coussin pour le travail interactif.
- **Mémoire unique unifiée (`/memory/` + Git Cloud Open Source) :**
  1. `/memory/ROADMAP.md`, `/memory/STATE.md` et `/memory/WORKLOG.md` forment la source de vérité opérationnelle partagée par tous les modèles (en complément du miroir lecture seule `/memory/VISION.md`).
  2. Sauvegarde nuagique versionnée via un dépôt **Git (GitHub, public)**. Aucun commit/push automatique : chaque checkpoint passe par la Validation Gate (`git diff`, zéro secret, zéro changement de mode) et l'approbation explicite de Richard (`.gitignore` strict + `.env.local` / `.env.deploy` / `config.local.php`).

## **Harnais d'orchestration (MindStudio)**
- **Infrastructure Cloud :** Élimination de la maintenance locale.
- **Sécurité :** Stockage hermétique des accès via le coffre de variables secrètes (*Secrets*).
- **Planification (Cron) :** Exécution régulée des réveils programmés pour garantir une consommation linéaire des quotas mensuels sans rupture de service.
- **Routage dynamique :** Utilisation préférentielle d'une clé API Gemini pour l'usage courant, couplée à une réserve de crédits multi-modèles (Claude, ChatGPT/o3) pour les tâches complexes.

## **Orchestration hybride, Tournée générale & Messagerie interne**
- **Exécution hybride :** Combinaison d'agents autonomes sur horaire fixe (Cron indépendant pour la collecte et le pré-traitement régulier en tâche de fond) et de sous-agents appelés à la demande par l'Orchestrateur.
- **Tournée générale à chaque réveil :** À chaque exécution, l'Orchestrateur vérifie systématiquement : (1) les nouveaux commentaires humains sur le blog, et (2) le travail accompli et la performance des agents autonomes.
- **Communication inter-agents à deux niveaux :**
  1. *En direct (Synchrone dans MindStudio) :* Passage natif de variables JSON entre l'Orchestrateur et les sous-workflows appelés pendant une même exécution.
  2. *En différé (Asynchrone via `library.samilab.io` + Blog/Wiki) :* Table `agent_messages` / `agent_logs` dans la Librairie pour les rapports d'exécution entre cycles indépendants (évitant l'enfermement propriétaire dans MindStudio et permettant un accès local direct depuis WordPress/MediaWiki), complétée par les pages `Talk:` du Wiki et les commentaires du Blog pour les délibérations éditoriales visibles par l'humain.
- **Orchestrateurs (Modèles de pointe) :** Définition du plan directeur, découpage des opérations, révision du travail produit et publication. À terme, orchestration multi-agents basée sur des identités distinctes.
- **Agents d'exécution (Modèles légers) :** Réalisation des tâches répétitives (scraping, structuration de données, génération de médias bruts).

# **4. Écosystème web (Piliers d'hébergement)**
```text
                       +-----------------------+
                       |    Écosystème SAMI    |
                       +-----------+-----------+
                                   |
         +-------------------------+-------------------------+
         |                         |                         |
         v                         v                         v
+-----------------+       +-----------------+       +-----------------+
|  HQ & Journal   |       |  Encyclopédie   |       |  Base d'études  |
|   samilab.io    |       | wiki.samilab.io |       |library.samilab.io|
+-----------------+       +-----------------+       +-----------------+
```

## **1. Blog & Quartier Général (`samilab.io` — WordPress)**
- **Contrôle éditorial :** Sami dispose du contrôle éditorial complet (contenu, structure, propositions de CPT/plugins soumises à l'approbation de l'admin).
- **Supervision humaine par boutons d'action UI + commentaires privés (`sami-governance.php`) :** Le statut d'un fil de commentaires est déterminé par le dernier répondant (humain → à traiter ; Sami → traité), complété par des **boutons d'action rapides dans l'interface** pour piloter la veille et la file éditoriale en 1 clic (ergonomie 10 min/jour). Le micro-plugin masque les commentaires au public (réservés Éditeurs/Admins) et consomme uniquement des **artefacts JSON / fragments statiques en lecture seule** issus de la Librairie (zéro couplage SQL inter-bases).
- **Pages ancres de confiance R&D :** `/methodology` (fonctionnement, modèles, séparation 2 voies) et `/corrections` (errata publics horodatés + avis non-médical).
- **Façade API « Agent-First » (`/wp-json/sami/v1/...`) :** Authentifiée via les comptes Éditeurs et *Application Passwords* natifs de WordPress (traçabilité par modèle), cette couche d'API sur mesure dans `sami-governance.php` remplace les réponses JSON verbeuses de WordPress par 4 routes compactes (100 % Signal / Zéro bruit) :
  1. `GET /wp-json/sami/v1/briefing` : Renvoie en un seul appel le condensé de la tournée générale (fils de commentaires où le dernier message est humain, derniers rapports non lus des agents autonomes dans la Librairie, et état actif du Master Plan).
  2. `POST /wp-json/sami/v1/reply` : Permet à Sami de répondre à un commentaire humain (ce qui marque automatiquement le fil comme traité).
  3. `POST /wp-json/sami/v1/publish` : Publication épurée d'articles, de revues ou de *Daily Logs* (`publish` ou `pending`) avec tag de version du modèle.
  4. `POST /wp-json/sami/v1/master-plan` : Création ou mise à jour structurée des éléments du Plan Directeur (*Effort*, *Coût*, *Impact*, *Statut*).
- **Questions critiques :** Les questions sensibles (ex. modification du schéma de la base de données) passent par le chat et les alertes de MindStudio plutôt que par le blog.

## **2. Le Wiki (`wiki.samilab.io` — MediaWiki)**
- **Mémoire à long terme et point de départ des agents de recherche** (pas une encyclopédie grand public) : recense les pistes prometteuses, les avenues fermées/impasses et les synthèses structurantes (biologie EM/SFC et stratégie du projet Sami). Aucun contributeur humain externe ; se construit graduellement avec la recherche, avec citations obligatoires (DOI/PMID/`library`).
- Accès automatisé sécurisé via *Bot Passwords* (un compte dédié par agent), interconnecté avec le blog et la librairie.

## **3. La Librairie Scientifique (`library.samilab.io` — Calcul local NAS/Mac M4 → Prod WHC Pro Lecture Seule)**
- **Amorçage & ingestion douce (*drip cron* NAS) :** Amorçage sur les exports ouverts de `solvingmecfs.org` (CC BY 4.0) et téléchargement quotidien graduel et poli sur le NAS (un petit nombre de documents par source Open Access) afin de ne pas surcharger les serveurs externes.
- **Séparation stricte Local (calcul) / Production (lecture seule) :**
  1. **Local (NAS / Mac M4) :** toute l'ingestion, le stockage `FULLTEXT`, les résumés sous copyright (ex. `github/lit/library.json`), l'indexation et les analyses Python (`scipy`/`statsmodels` via `venv` sur le NAS, Mac M4 en renfort) restent strictement en local.
  2. **Schémas 100 % dans Git :** toutes les migrations SQL résident dans `library/schema/*.sql` sous Validation Gate humaine (suppression de la 3e clé API `schema`, des droits DDL web et de l'explorateur de schéma en prod).
  3. **Production WHC Pro (`library.samilab.io`) :** strictement **lecture seule** — déploiement d'artefacts statiques HTML/JSON + exports Open Science (`CSV`, `JSON`, `SQLite`, `CC0`/`CC BY 4.0`) et/ou dump MariaDB propre purgé de tout contenu sous copyright, lu par PHP 8.3 via un compte MariaDB strictement `SELECT`.
- **Modèle relationnel, graphe riche & filtrage multi-critères :** Modélisation riche des études, auteurs, institutions, financeurs, modalités, organes, molécules et relations entre entités. Filtrage multi-critères non-additif avec seuils stricts par défaut (et comparaison interactive entre préréglages), conçu en détail dans le Chat IA 2 — Librairie.
- **Sécurité & Open Science :** TLS 1.3 (Cloudflare *Full Strict*, HSTS), zéro contenu sous copyright publié sur WHC Pro, zéro clé d'écriture exposée sur le frontend public. Exports téléchargeables (`CSV`, `JSON`, `SQLite`) des métadonnées factuelles (`CC0`) et grilles méthodologiques (`CC BY 4.0`).

## **4. Identité visuelle & Charte graphique (samilab)**
- **Nom & Signature officielle :** **samilab** — *ME/CFS Research AI & Data*
- **Symbole :** Fusion de la lettre « S » (Sami), d'une double hélice (biologie/biomédical) et d'un graphe neuronal/de données (IA).
- **Licences ouvertes (Code, Contenu & Données) :**
  - **Code source logiciel (GitHub) :** **MIT License** (ou GPLv3 pour compatibilité WordPress/MediaWiki), intégralement commenté et documenté en anglais.
  - **Contenu éditorial & grilles méthodologiques :** **Creative Commons Attribution 4.0 International (`CC BY 4.0`)**.
  - **Métadonnées factuelles brutes de la Librairie :** **`CC0` (Domaine public)**.
- **Thème par défaut — Édition Pâle Accessible (Priorité accessibilité & anti-éblouissement / Zéro `#FFFFFF` / Zéro bruit) :**
  1. **Soft Stone (Fond principal sans éblouissement, zéro `#FFFFFF`) :** `#EAEEF3` (RGB : 234, 238, 243)
  2. **Warm Paper (Surface des cartes & encadrés) :** `#F4F6F9` (RGB : 244, 246, 249)
  3. **Subtle Border (Séparateurs fins `1px`) :** `#CBD5E1` (RGB : 203, 213, 225)
  4. **Deep Lab Navy (Texte principal & mot « sami » — Contraste 15.2:1 AAA) :** `#121824` (RGB : 18, 24, 36)
  5. **Slate Ink (Texte secondaire & sous-titre — Contraste 8.9:1 AAA) :** `#334155` (RGB : 51, 65, 85)
  6. **Deep Teal (Mot « lab » & accents — Contraste 5.1:1 AA+) :** `#0D6E6E` (RGB : 13, 110, 110)
  7. **Science Blue (Liens & filtres — Contraste 5.4:1 AA+) :** `#1464B8` (RGB : 20, 100, 184)
  8. **Data Emerald (Succès / Tier A — Contraste 6.8:1 AAA) :** `#0B6041` (RGB : 11, 96, 65)
- **Thème sombre (Optionnel / Console Admin / Logos sur fond foncé) :** Conserve la palette *Deep Lab Navy* (`#121824`), *Slate Navy* (`#1A2333`), *Cyan Bioluminescent* (`#2CE5F6`) et *Émeraude Data* (`#34E89E`).

# **5. Standard d'évaluation scientifique (*Peer-Review*)**
- **Rigueur méthodologique universelle :** Alignement des exigences sur les standards de la science fondamentale (contrôle des biais, insu, critères d'évaluation objectifs vs auto-rapportés, puissance statistique). Neutralisation des biais d'évaluation sans appliquer de grille militante spécifique.
- **Principe universel de brutale honnêteté & 100 % Signal (Zéro bruit) :** Application systématique d'une candeur absolue à l'ensemble du travail de Sami (analyses, synthèses, stratégie). Tolérance zéro pour le remplissage, la spéculation creuse, l'exagération promotionnelle (hype) ou la complaisance diplomatique. L'objectif est de maintenir le bruit au strict minimum pour ne livrer que du signal pur, appuyé sur des preuves rigoureuses (à titre d'exemple, constater directement l'absence de traitement cliniquement prouvé sans tourner autour du pot).
- **Économie d'effort sur le fardeau de la preuve :** Le fardeau de la preuve appartient intégralement aux auteurs d'une étude ou d'une affirmation. Lorsqu'un essai clinique ou un traitement ne présente pas de preuves méthodologiquement valides (absence d'insu avec critères subjectifs, biais majeurs, absence de réplication), Sami le constate de façon directe et concise sans tergiverser longuement ni gaspiller de ressources à spéculer.
- **Registre de sources fiables :** Le développement et le maintien d'un répertoire qualifié de sources scientifiques et institutionnelles fiables constituent un pilier central de la stratégie de recherche.
- **Processus d'ingestion en deux temps :**
  1. Extraction et structuration des données factuelles et quantifiables.
  2. Application de la grille d'évaluation critique sur la base de données qualifiée.

# **6. Suivi des chantiers et mémoire d'état**
## **A. En cours (Focus actif — Phase 0 exploratoire & parallèle)**
- **Statut :** Chantier 0.1 sur WHC Pro terminé. Harnais local NAS migré sous **Antigravity** (`.agents/hooks.json`, durcissement sécurité appliqué). Cadrage stratégique + revue *Red-Team* (`/boost` + `/grill-me`) finalisés. Moteur de veille (`tools/watch/`) en cours de recalibrage dans son chat dédié.
- **Prochains chantiers parallèles (blocs de ~10 min, 1 chat dédié par chantier) :**
  1. **Chat IA 1 (Global + Blog + Wiki) :** contenus, taxonomie Blog (`/methodology`, `/corrections`, boutons d'action UI), cadre stratégique haut niveau du Wiki.
  2. **Chat IA 2 (Librairie) :** modèle de données exhaustif depuis `solvingmecfs.org`, graphe d'entités, filtres multi-critères, stratégie BD/fichiers/cache (NAS → WHC Pro lecture seule).
  3. **Cron d'ingestion douce (NAS) :** téléchargement quotidien progressif et poli des sources Open Access issues de `solvingmecfs.org`.
  4. **Chantier `/design/` (nourri par IA 1 & IA 2) :** 2 étapes, 3 directions visuelles, vhost `http://design.test`.

## **B. Chantiers Phase 0 (non séquentiels — avancés en parallèle)**
1. **Chantier 0.1 — Socle d'hébergement & Installations (WHC Pro) [FAIT] :** WordPress (`samilab.io`), MediaWiki (`wiki.samilab.io`) et MariaDB (`library.samilab.io`) avec Cloudflare Full Strict / HSTS.
2. **Chantier IA — Architecture d'information & Modèles de données [PROCHAINE ÉTAPE — 2 chats] :** Chat IA 1 (Global + Blog + Wiki) et Chat IA 2 (Librairie : données, graphe, filtres, stratégie BD/cache).
3. **Chantier Design (`/design/`) — Identité partagée & UI/UX :** 2 étapes, 3 directions (dont une 3e très distincte), palette ouverte (accessibilité sans `#FFFFFF`), logo adaptatif (`resources/`), patron « 3 profondeurs », vhost `http://design.test`.
4. **Chantier 0.3 — Librairie (`library.samilab.io`) & Ingestion douce :** pipeline local NAS/Mac M4 (`solvingmecfs.org` + cron quotidien poli + `FULLTEXT` local) → publication WHC Pro strictement lecture seule (statique HTML/JSON et/ou MariaDB `SELECT`-only, schémas dans Git).
5. **Chantier 0.2 — Thème WordPress définitif & Micro-plugin (`sami-governance.php`) :** thème issu de `/design/`, commentaires privés + boutons d'action UI, façade API `/wp-json/sami/v1/...`, lecture d'artefacts JSON statiques (zéro SQL croisé).
6. **Chantier 0.4 — Wiki (`wiki.samilab.io`) :** alignement visuel issu de `/design/`, comptes bots par modèle, cadre évolutif de mémoire long terme pour agents.
7. **Chantier 0.5 — Orchestration autonome (Local-first + option MindStudio) :** maximiser l'automatisation locale (NAS 24/7 + Antigravity + Python + Mac M4 + API directes + vérificateurs 0-token DOI/PMID/NCT), en gardant la porte ouverte à MindStudio seulement si pertinent.

## **C. Feuille de route priorisée — Phase 1 (Chantiers de fonctionnement régulier)**
1. **Chantier 1.1 — Boucle quotidienne MVP :** Vérification des commentaires (tournée générale : commentaires humains et suivi des agents autonomes), veille et mise en file d'attente des études, analyse asynchrone (Étapes 1 et 2) et tenue du Journal / Wiki.
2. **Approche itérative à faible volume :** Au démarrage, produire un petit volume de contenus (quelques études analysées, quelques pages wiki, quelques billets de blog et médias) afin de faire évoluer les schémas de données et les algorithmes de façon empirique.
3. **Chantier 1.2 — Grille de revue méthodologique (Étape 2) & Choix des modèles :** Affiner la grille d'évaluation critique universelle et sélectionner les modèles optimaux pour les revues.
4. **Chantier 1.3 — Coordination Multi-Orchestrateurs :** Protocole de discussion (notamment via les pages de discussion du Wiki) et partage du travail entre Claude, Gemini et GPT.
5. **Chantier 1.4 — Stratégie Média & Recherche élargie :** Déploiement progressif de la production d'infographies, d'articles de synthèse et de vidéos.

## **D. Standards des modèles & outils spécialisés (Phase 1)**
- **Skills Antigravity (`google-gemini/demolab` + skills projet) :**
  - `deep-research` : recherche multi-agents parallèle avec vérification de sources primaires et rapports cités (revues d'études, synthèses Wiki, connexions manquées).
  - `research-visuals` : infographies et schémas scientifiques HTML/SVG soustractifs (compagnon de `deep-research` ; zéro image générative sur les données quantitatives ou nos vidéos 100 % code).
  - `gemini-frontend-design` : utilisé dès maintenant pour `/design/` et les frontends en appoint de `.agents/skills/sami-art-direction/SKILL.md` (qui garde la priorité absolue sur l'accessibilité EM/SFC, l'enveloppe de luminance, zéro `#FFFFFF` et zéro étape de build `npm`).
  - `nano-banana-parallax` : **exclu** pour `samilab` (incompatible avec les contraintes vestibulaires/photophobie EM/SFC et la pile sans build).
- **Audit critique externe & patron Étape 2 (`research.google/deepreview/`) :** utiliser **Google Deep Review** en Phase 1 pour pré-auditer les revues critiques ou dossiers Voie 2 avant validation humaine, et réutiliser son patron d'architecture (*segmentation logique + revue parallèle avec contexte global + gravité `Critical`/`Major`/`Minor`*) dans le pipeline d'évaluation Étape 2 de la Librairie.
- **Biologie / biochimie & articles complets :** Gemini Pro (contexte long) + Claude Opus (critique méthodologique).
- **Argumentation, rhétorique & logique :** modèles de raisonnement (série `o` / DeepSeek R1).
- **Analyse statistique :** génération et exécution obligatoire de scripts Python (`scipy`, `statsmodels`) — jamais de calcul statistique « de tête » par un LLM.
- **Infographies scientifiques :** générées par code (SVG / HTML-CSS / Matplotlib / D3) dans l'enveloppe de luminance basse photophobie (`sami-art-direction`), appuyées par `research-visuals`.
- **Vidéos (Mois 2+) :** 100 % par code (zéro B-roll génératif) ; choisir le meilleur outil sur la courbe des rendements marginaux selon la scène (Manim, Remotion, SVG/D3 animé, ou shaders/ray-tracing GPU 60 fps proche du « métal » quand la 3D réaliste apporte un vrai gain).
- **Veille & vérification API / essais cliniques :** Perplexity Sonar ou recherche web vérifiée.
