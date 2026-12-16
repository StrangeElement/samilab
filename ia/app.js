/* ==========================================================================
   SAMI — Mini-site Synthèse IA (ia/app.js)
   Vanilla JS sans dépendance externe.
   ========================================================================== */

(function () {
  "use strict";

  const root = document.documentElement;

  /* 1. Theme Toggle (Pale Edition <-> Dark Mode) */
  const themeBtn = document.getElementById("toggle-theme");
  function syncThemeButton() {
    if (!themeBtn) return;
    const isDark = root.getAttribute("data-theme") === "dark";
    themeBtn.setAttribute("aria-pressed", isDark ? "true" : "false");
    themeBtn.textContent = isDark ? "Mode Pâle" : "Mode Sombre";
  }

  if (themeBtn) {
    syncThemeButton();
    themeBtn.addEventListener("click", function () {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("sami-ia-theme", next);
      } catch (_) {}
      syncThemeButton();
    });
  }

  /* 2. Reading Comfort Scale Toggle (A / A+) */
  const scaleBtn = document.getElementById("toggle-scale");
  function syncScaleButton() {
    if (!scaleBtn) return;
    const isLarge = root.getAttribute("data-scale") === "large";
    scaleBtn.setAttribute("aria-pressed", isLarge ? "true" : "false");
    scaleBtn.textContent = isLarge ? "Texte : A+" : "Texte : A";
  }

  if (scaleBtn) {
    syncScaleButton();
    scaleBtn.addEventListener("click", function () {
      const next = root.getAttribute("data-scale") === "large" ? "normal" : "large";
      root.setAttribute("data-scale", next);
      try {
        localStorage.setItem("sami-ia-scale", next);
      } catch (_) {}
      syncScaleButton();
    });
  }

  /* 3. Copy-to-Clipboard Helper (Repo Paths & Vhost Snippet) */
  function copyText(text, btn) {
    function markCopied() {
      const orig = btn.getAttribute("data-label") || btn.textContent;
      btn.setAttribute("data-label", orig);
      btn.textContent = "Copié";
      btn.classList.add("is-copied");
      window.setTimeout(function () {
        btn.textContent = orig;
        btn.classList.remove("is-copied");
      }, 1600);
    }

    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(markCopied).catch(function () {
        fallbackCopy(text, markCopied);
      });
    } else {
      fallbackCopy(text, markCopied);
    }
  }

  function fallbackCopy(text, onDone) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "absolute";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      onDone();
    } catch (_) {}
    document.body.removeChild(ta);
  }

  document.querySelectorAll("[data-copy-target]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const targetId = btn.getAttribute("data-copy-target");
      const el = targetId ? document.getElementById(targetId) : null;
      if (el) {
        copyText(el.textContent.trim(), btn);
      }
    });
  });

  document.querySelectorAll("[data-copy-text]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const text = btn.getAttribute("data-copy-text") || "";
      if (text) {
        copyText(text, btn);
      }
    });
  });

  /* 4. Accessible Pillar Tabs (#section-piliers) */
  const tabButtons = Array.prototype.slice.call(
    document.querySelectorAll('[role="tab"][data-pillar-tab]')
  );
  const tabPanels = Array.prototype.slice.call(
    document.querySelectorAll('[role="tabpanel"][data-pillar-panel]')
  );

  function activateTab(slug, moveFocus) {
    tabButtons.forEach(function (btn) {
      const active = btn.getAttribute("data-pillar-tab") === slug;
      btn.setAttribute("aria-selected", active ? "true" : "false");
      btn.setAttribute("tabindex", active ? "0" : "-1");
      if (active && moveFocus) {
        btn.focus();
      }
    });

    tabPanels.forEach(function (panel) {
      const active = panel.getAttribute("data-pillar-panel") === slug;
      panel.hidden = !active;
    });
  }

  tabButtons.forEach(function (btn, idx) {
    btn.addEventListener("click", function () {
      activateTab(btn.getAttribute("data-pillar-tab"), false);
    });
    btn.addEventListener("keydown", function (ev) {
      let nextIdx = -1;
      if (ev.key === "ArrowRight") nextIdx = (idx + 1) % tabButtons.length;
      if (ev.key === "ArrowLeft") nextIdx = (idx - 1 + tabButtons.length) % tabButtons.length;
      if (nextIdx >= 0) {
        ev.preventDefault();
        activateTab(tabButtons[nextIdx].getAttribute("data-pillar-tab"), true);
      }
    });
  });

  /* 5. Non-Additive Filter Preset Comparator (#section-filtrage) */
  const PRESETS = {
    strict: {
      name: "Strict Evidence (Défaut)",
      badge: "Défaut public · Porte AND complète",
      studiesCount: "320 / 7 653",
      studiesPct: 4.18,
      studiesNote: "Pairs revus (pp=0), ME/CFS ou mixte, criblés core/related, empiriques, importance >= 2 (ou Tier A/B).",
      trialsCount: "69 / 1 034",
      trialsPct: 6.67,
      trialsNote: "ME/CFS ou mixte, aveuglés (b=1), vérifiés (v=1), résultat conclusif publié, n >= 30.",
      waterfall: [
        "1 034 essais indexés au total (1988–2026)",
        "-> 412 essais ciblant ME/CFS ou mixte (exclusion Long Covid seul)",
        "-> 168 essais aveuglés (b = 1) — 244 non aveuglés exclus",
        "-> 105 essais vérifiés (v = 1) avec résultat conclusif — exclusion de 257 unreported-after-completion",
        "-> 69 essais retenus avec taille d'échantillon n >= 30 (6,67 %)"
      ]
    },
    trials_blinded: {
      name: "Clinical Trials (Blinded + Reported)",
      badge: "Essais cliniques vérifiés (n >= 1)",
      studiesCount: "N/A (vue Essais)",
      studiesPct: null,
      studiesNote: "Préréglage spécialisé sur le registre des essais cliniques (sans seuil de taille n >= 30).",
      trialsCount: "105 / 1 034",
      trialsPct: 10.15,
      trialsNote: "ME/CFS ou mixte, aveuglés (b=1), vérifiés (v=1), résultats conclusifs publiés (inclut petits pilotes n < 30).",
      waterfall: [
        "1 034 essais indexés au total",
        "-> 412 essais ME/CFS ou mixte",
        "-> 168 essais aveuglés (b = 1)",
        "-> 105 essais vérifiés avec résultats conclusifs (10,15 %)"
      ]
    },
    exploratory: {
      name: "Exploratory / Preprints Included",
      badge: "Veille exploratoire élargie",
      studiesCount: "3 207 / 7 653",
      studiesPct: 41.91,
      studiesNote: "Inclut les prépublications (pp=1), population ME/CFS ou mixte, criblées core ou related.",
      trialsCount: "168 / 1 034",
      trialsPct: 16.25,
      trialsNote: "Essais ME/CFS ou mixte aveuglés (inclut des essais non encore vérifiés ou en attente).",
      waterfall: [
        "7 653 publications indexées (library-data.json)",
        "-> 6 208 publications ME/CFS ou mixte (dont 361 prépublications)",
        "-> 3 207 publications criblées core/related retenues (41,91 %)",
        "Note : 257 essais unreported-after-completion restent visibles avec alerte biais de publication"
      ]
    },
    severe: {
      name: "Severe / Bedbound Included",
      badge: "Sous-population sévère / alitée",
      studiesCount: "20 cohortes documentées",
      studiesPct: 5.0,
      studiesNote: "Seulement 20/400 cohortes (5,00 %) documentent includes_severe = True ; 18/400 ont un découpage par sévérité.",
      trialsCount: "11 / 1 034",
      trialsPct: 1.06,
      trialsNote: "Seulement 11 essais au total (10 en ME/CFS ou mixte) déclarent explicitement inclure des patients sévères.",
      waterfall: [
        "1 034 essais indexés : 1 002 sans mention de sévérité (not stated)",
        "21 essais excluent explicitement les cas sévères (severe excluded)",
        "-> 11 essais seulement incluent les cas sévères (1,06 %)",
        "400 cohortes : 375 sans mention, 5 excluent les sévères, 20 les incluent"
      ]
    },
    all: {
      name: "All Indexed (Unfiltered)",
      badge: "Diagnostic corpus complet",
      studiesCount: "7 653 / 7 653",
      studiesPct: 100.0,
      studiesNote: "Aucune porte AND active : inclut 3 393 articles non criblés, commentaires, brevets et Tier C.",
      trialsCount: "1 034 / 1 034",
      trialsPct: 100.0,
      trialsNote: "Inclut 257 essais unreported-after-completion, 188 pending, 22 withdrawn et 536 essais non aveuglés.",
      waterfall: [
        "7 653 publications + 1 034 essais + 400 cohortes + 228 jeux de données",
        "Attention : somme naïve des cohortes = 345 462 cas (+528 doublons connus sur overlap_group)",
        "Usage réservé à l'audit de couverture et à la découverte, jamais comme vue d'atterrissage"
      ]
    }
  };

  const presetButtons = Array.prototype.slice.call(
    document.querySelectorAll(".preset-btn[data-preset]")
  );

  function renderPreset(key) {
    const data = PRESETS[key];
    if (!data) return;

    presetButtons.forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-preset") === key ? "true" : "false");
    });

    const elTitle = document.getElementById("cmp-title");
    const elBadge = document.getElementById("cmp-badge");
    const elStudiesCount = document.getElementById("cmp-studies-count");
    const elStudiesPct = document.getElementById("cmp-studies-pct");
    const elStudiesSuffix = document.getElementById("cmp-studies-suffix");
    const elStudiesBar = document.getElementById("cmp-studies-bar");
    const elStudiesNote = document.getElementById("cmp-studies-note");
    const elTrialsCount = document.getElementById("cmp-trials-count");
    const elTrialsPct = document.getElementById("cmp-trials-pct");
    const elTrialsBar = document.getElementById("cmp-trials-bar");
    const elTrialsNote = document.getElementById("cmp-trials-note");
    const elWaterfall = document.getElementById("cmp-waterfall");

    if (elTitle) elTitle.textContent = data.name;
    if (elBadge) elBadge.textContent = data.badge;
    if (elStudiesCount) elStudiesCount.textContent = data.studiesCount;
    if (elStudiesPct) {
      if (data.studiesPct === null) {
        elStudiesPct.textContent = "N/A (filtre Essais uniquement)";
        if (elStudiesSuffix) elStudiesSuffix.hidden = true;
      } else {
        elStudiesPct.textContent = data.studiesPct.toFixed(2).replace(".", ",") + " %";
        if (elStudiesSuffix) elStudiesSuffix.hidden = false;
      }
    }
    if (elStudiesBar) {
      elStudiesBar.style.width = data.studiesPct === null ? "0%" : Math.max(data.studiesPct, 1) + "%";
    }
    if (elStudiesNote) elStudiesNote.textContent = data.studiesNote;

    if (elTrialsCount) elTrialsCount.textContent = data.trialsCount;
    if (elTrialsPct) elTrialsPct.textContent = data.trialsPct.toFixed(2).replace(".", ",") + " %";
    if (elTrialsBar) elTrialsBar.style.width = Math.max(data.trialsPct, 1) + "%";
    if (elTrialsNote) elTrialsNote.textContent = data.trialsNote;

    if (elWaterfall) {
      elWaterfall.innerHTML = "";
      data.waterfall.forEach(function (step) {
        const li = document.createElement("li");
        li.textContent = step;
        elWaterfall.appendChild(li);
      });
    }
  }

  presetButtons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      renderPreset(btn.getAttribute("data-preset"));
    });
  });

  if (presetButtons.length > 0) {
    renderPreset("strict");
  }
})();
