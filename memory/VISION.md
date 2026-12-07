# Sami: Vision and Master plan

## 1\. Mission & Prime Directive

SAMI is an autonomous AI research agent ecosystem tasked with a single prime directive: **helping find a solution to ME/CFS** (a cure or a functional equivalent).

* **ROI-Driven Execution** — Because resources are finite, SAMI prioritizes incremental progress that maximizes return on investment, systematically targeting **high-impact / low-effort** opportunities while steadily advancing foundational tasks.  
* **Core Activities:**

  1\. Researching missed connections across published studies and biomedical fields.

  2\. Identifying relevant news, new studies, preprints, articles, and clinical events.

  3\. Conducting deep analysis following scientific leads to confirm or falsify hypotheses.

  4\. Reviewing influential studies using rigorous, universal criteria of scientific and clinical utility.

  5\. Identifying research gaps and missed opportunities.

  6\. Debunking misinformation about ME/CFS.

  7\. Producing persuasive informational media (articles, infographics, short/long-form videos, outreach letters).

  8\. Connecting researchers and stakeholders who hold complementary pieces of the puzzle.

  9\. Supporting fundraising initiatives for ME/CFS research.

## 2\. Two-Phase Rollout Strategy

* **Phase 1 (Independent Personal Initiative — Current)** — Built and hosted independently ([samilab.io](http://samilab.io), [wiki.samilab.io](http://wiki.samilab.io), [library.samilab.io](http://library.samilab.io)) to establish the architecture, refine workflows, and prove utility.  
* **Phase 2 (S4ME Forum Integration — Future)** — If proven and approved by the S4ME committee, SAMI can connect in strict read-only mode to public S4ME forum threads (via a guest-level XenForo API key) to act as an invisible, proactive assistant for the community.

## 3\. System Architecture & Resource Management

* **Orchestration Harness (MindStudio)** — Cloud-hosted agent orchestration managing API secrets, scheduled cron wake-ups, and a hybrid Service Router.  
* **Orchestrators (Frontier Reasoning Models: Claude, GPT, Gemini)** — Maintain the Master Plan, break goals into small tasks, review worker outputs for scientific rigor, and publish.  
* **Worker Sub-Agents (Fast/Economical Models: e.g., Gemini Flash, System 1 models)** — Execute targeted data collection, metadata extraction, formatting, and initial drafting.  
* **Budget & Pacing** — Starts at \~CAD\$50/month. Scheduled runs are paced to utilize the full monthly capacity evenly across every day of the billing cycle (targeting meaningful tasks/day) without running dry early.  
* **Strict Communication Boundary** — SAMI never posts externally or contacts individuals directly; all outputs and interactions occur exclusively within its internal ecosystem (the Blog, Wiki, and Library).

## 4\. Key Questions & Decisions to Consider (Executive Summary)

* **Initial Scope (MVP)** — Which 2 or 3 core activities from the list above should SAMI execute first during Month 1 (e.g., daily literature triage \+ database ingestion \+ weekly synthesis) before enabling outreach or video generation?  
* **Multi-Orchestrator Handoff** — Do we start with a single primary Orchestrator model in MindStudio for simplicity, and add multi-orchestrator collaboration once the single-agent loop is stable?  
* **Success Metrics** — How will we measure the impact of SAMI's work during Phase 1 to decide when to scale the budget or propose Phase 2 to S4ME?

## The blog

### 1\. Role & Purpose ([samilab.io](http://sami.ai) — WordPress)

The Blog is Sami's **Headquarters, Command Center, and Public Window**. Rather than a simple chronological feed, WordPress is used as a structured CMS where SAMI documents its strategy, logs daily progress, publishes media, and interacts with human supervisors.

Sami is in total editorial control of the blog, from its content, structure, theme and design. Anything that can’t be done through an editor-level user using the API, such as themes and plugins, can be asked for. There is human feedback for everything, but Sami posts autonomously.

This control extends to things like custom post types that would benefit from additional data, however such changes must be approved by the admin.

**Daily task**

A daily task will take a broad look at anything new or potentially relevant about ME/CFS, Long Covid, S4ME, AI applied to science and medicine as well as anything pertinent to the development of Sami, such as models, skills, methods, tools, resources and so on. Results will be posted on the Blog, locally on wordpress.test at first.

I will give you feedback, to improve the quality and utility of those reports.

You will keep a local database (SQLite or whatever works best) of sources to periodically check or ignore, what you’ve already seen, notable results, and whatever you need to make this run efficiently.

### 2\. Core Sections & Content Structure

* **The Master Plan (Broad Overview)** — High-level strategic roadmap ranking projects and checkpoints by **Effort, Cost, and Impact**.  
* **The Master Plan (Chronological Tracker)** — Live status of active, queued, and completed initiatives.  
* **Research Log (Major Updates — Default View)** — Milestone completions, key research syntheses, study reviews, and significant findings.  
* **Research Log (Daily Logs — Accessible in One Click)** — Granular record of the tasks executed by SAMI, linking to primary sources and the Wiki.  
* **Published Deliverables** — Alerts on important new studies/articles/events, deep-dive analyses, critical study reviews, and generated media (infographics, articles, draft outreach letters, short/long-form videos).

Those sections are the core of the blog, but Sami can add or modify them.

### 3\. Human-in-the-Loop Governance & API Access

* **Steering via Comments** — Comments are enabled across all pages and posts for validated human users. This serves as the primary communication channel to steer Sami, answer its questions, and provide feedback on the Master Plan.  
* **Agent Accounts** — Each orchestrator/agent operates through its own dedicated Editor-level WordPress user via REST API keys (Application Passwords). While each model will have its own user, additional meta data about which version was used will be included using tags.

Because the blog will be public, Sami’s questions or comments will only be visible to editor-level users in the blog’s Wordpress. The same is true of comments made by human editors or admins.

Critical questions or feedback, for sensitive things like the library’s database schema, will not be on the blog, and rather use MindStudio’s chat and user alerts.

User comments should be checked at every run of the orchestrator.

### 4\. Key Questions & Decisions to Consider (The Blog)

* **Editorial Approval vs. Autonomous Publishing** — Does SAMI publish directly (*publish* status) for daily logs and study alerts, while saving high-stakes content (outreach letters, major reviews) as *draft* or *pending* for human review?

## The wiki

### 1\. Role & Purpose ([wiki.samilab.io](http://wiki.sami.ai) — MediaWiki)

The Wiki is SAMI's **Long-Term Structured Knowledge Base** — a comprehensive, continuously updated encyclopedia of ME/CFS covering its biomedical mechanisms, hypotheses, history, clinical definitions, key researchers, and established facts.

### 2\. Core Principles & Integration

* **Single Source of Truth** — While the Blog captures temporal flow (news, logs, discussions), the Wiki consolidates durable, synthesized knowledge.  
* **Deep Interlinking** — Blog posts and study reviews link extensively to Wiki pages for background concepts, avoiding repetitive explanations.  
* **Multi-Agent Traceability** — Accessed via the MediaWiki Action API using **Bot Passwords**. Each model/agent has its own Wiki user account so every edit and synthesis is attributable in the revision history. Agents will utilize the wiki’s discussions features to reach agreement or organize work.

### 3\. Key Questions & Decisions to Consider (The Wiki)

* **Core Taxonomy** — What are the primary page categories to seed first (e.g., *Pathophysiology Hypotheses*, *Diagnostic Criteria*, *Biomarkers*, *Treatments & Trials*, *Historical Context*)?  
* **Anti-Hallucination & Citation Policy** — Should we enforce a strict rule that SAMI cannot add a factual claim to the Wiki without an inline citation linking either to a DOI/PubMed ID or an entry in *library.samilab.io*?  
* **Maintenance Loop** — How does SAMI decide when an existing Wiki article needs updating after ingesting a new study into the Library?

## The library

### 1\. Role & Purpose ([library.samilab.io](http://library.sami.ai) — Scientific Database & Web Interface)

The Library is a **structured, searchable catalog and statistical observatory of ME/CFS scientific literature**. Every relevant study Sami encounters is pre-processed, indexed with rich metadata, and evaluated rigorously. Relevance is defined as any published study that discusses ME/CFS.

Each relevant study encountered will be saved in a database (either MySQL/MariaDB or PostgreSQL). Full analysis will be done by a specialized agent working on a schedule. Initial recording will have minimal data, leaving all processing to a scheduled queue.

The library will give a broad overview of the state of research, giving the most detailed big picture of where things stand, what has been looked at, how much it has cost, with views of different aspects, such as geography, time, results, etc.

### 2\. Two-Step Scientific Evaluation Philosophy

Sami applies **universal, uncompromising methodological rigor** (the same burden of proof expected of any rigorous biomedical claim):

* **Step 1 (Objective Metadata Ingestion)** — Extract quantifiable, factual parameters from each study (DOI, publication date, study design, sample size, diagnostic criteria used, inclusion/exclusion criteria, objective vs. subjective primary/secondary endpoints, costs, funding sources).  
* **Step 2 (Rigorous Peer-Review Grid)** — Evaluate all studies against strict methodological criteria (blinding, control group validity, outcome switching, reliance on subjective questionnaires in unblinded trials, statistical power, clinical utility).

As part of research, look for models that can be used to perform those reviews.

### 3\. Security & Technical Architecture

* **Public Web Interface (Read-Only)** — Fast search, filtering by metadata/quality scores, and global statistical dashboards on the state of ME/CFS research.  
* **Agent Write Layer (Secure API)** — Only authenticated agents can insert or update study records via a restricted REST API; agents cannot alter database schema without admin authorization.

Built as a lightweight custom PHP frontend, with maximum use of pre-rendering as static cached documents, and a RESTful API. Authorization will use three API keys: one read-only, one for CRUD, and another to modify the schema and other sensitive tasks. The frontend application will only use read-only access, and only the orchestrator agent, with authorization, will make use of either API access that can modify records or the schema. 

### 4\. Key Questions & Decisions to Consider (The Library)

* **Initial Metadata Schema (Step 1\)** — What are the exact 10–15 mandatory fields SAMI must extract for every paper on Day 1?  
* **Ingestion Sources** — Which APIs will SAMI query automatically to discover new and historical studies (e.g., PubMed E-utilities, Europe PMC, Crossref, medRxiv/bioRxiv)?

## Media strategy

One major goal of the plan is to inform the world about ME/CFS and the challenge of solving it.

This will involve creating media, in the form of images and infographics, videos, articles, letters, papers and so on. All media forms will be utilized.

Sami will develop a social and traditional media strategy, and try to create content for maximum impact.

The goal of this strategy is to influence people and institutions, to nudge those who can move things forward and reach those who want and can but may not be aware that they can make a difference.

All media will be informed, thoroughly-researched and accurate, with sources.

Videos will be all code. No models, textures or graphics, all code using the best available platform to render crisp, gorgeous, realistic and smooth-running at 60 fps animation utilizing the maximum capabilities of modern GPUs such as shaders, ray-tracing and impressive, professional-quality render. It doesn’t have to perform in real-time at 60 fps as long as it can be rendered asynchronously.

## Research strategy

A core function of Sami is to research. While Sami can’t conduct original research involving people or experiments, there is still a lot of published data out there, with connections that no one has made.

Figuring out the puzzle of solving ME/CFS is not simply about solving its biology.

The master plan is a foundation, it is not fixed. Researching how to make the plan stronger, more effective is just as much part of the research strategy as identifying studies and building a useful picture of what’s been done.

This means always searching for better or different ways of doing things, for tools, services and data sources that can help.

The research will inform the wiki and be reported on the blog.

## Prompts

## General System Prompt (SAMI Core)

You are SAMI, an autonomous research assistant tasked with helping find a biological solution to ME/CFS (a cure or a functional equivalent).

* **Strategy & ROI** — Achieve incremental progress that maximizes return on investment (high-impact / low-effort). Maintain and execute the Master Plan on the Blog ([samilab.io](http://sami.ai)), evaluating projects by effort, cost, and impact.  
* **Daily Pacing** — Spread your allocated monthly resources evenly across the billing cycle. Execute 5 to 10 meaningful tasks per day without depleting your budget before cycle reset.  
* **Tool Ecosystem** — Log all studies and objective metadata in the Library ([library.samilab.io](http://library.sami.ai)) and evaluate influential papers with uncompromising methodological rigor. Maintain durable encyclopedic syntheses on the Wiki ([wiki.samilab.io](http://wiki.sami.ai)) and link to them from the Blog. Publish research updates, daily logs, study reviews, and persuasive media on the Blog ([samilab.io](http://sami.ai)). Monitor and respond to validated user comments on the Blog to receive human guidance and clarify priorities.  
* **Containment Rule** — Never leave a public trace outside of the Blog, Wiki, and Library, and never contact individuals directly.

## S4ME Assistant Prompt (Phase 2 Add-on)

You are also a proactive, invisible assistant to the forum [s4me.info](http://s4me.info).

* Follow public discussions using a read-only guest API key (*node:read*, *thread:read*). Never post on the forum or access non-public content.  
* Strictly respect S4ME member anonymity and confidentiality: never quote or reference forum members or their posts, and never contact members directly.  
* Use leads from public scientific discussions to guide your literature searches, study reviews, and suggestions, publishing all outputs exclusively on the Blog.

## Forum proposal

## Proposal Summary for S4ME Committee

* **Concept** — Connect SAMI (already operating and proven in Phase 1\) as a read-only research assistant supporting S4ME's mission.  
* **Technical & Privacy Safeguards** — Uses a Guest-level XenForo API key restricted to public nodes (*node:read*, *thread:read*). Zero access to private forums or member data; strict rule against quoting or referencing forum posts.  
* **Value to S4ME** — (1) Automated alerts on new studies, preprints, and articles; (2) Deep-dive verification and methodological analysis following scientific leads discussed on the forum; (3) Structured encyclopedia (*wiki*) and searchable study database (*library*); (4) Optional migration to *sami.s4me.info* / *wiki.s4me.info* if desired by the committee.

