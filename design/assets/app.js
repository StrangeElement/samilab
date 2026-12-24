/* ==========================================================================
   samilab Observatory — Stage 1 v2 Progressive Enhancement JS (ES2020)
   Zero build step · Zero external dependencies · Bidirectional iframe sync
   ========================================================================== */
(function () {
  "use strict";

  const STORAGE_THEME = "sami-design-theme";
  const STORAGE_SCALE = "sami-design-scale";
  const STORAGE_DIR = "sami-design-dir";

  const GATE_PRESETS = {
    strict: {
      label: "Strict Evidence (Default AND Gate)",
      studies: "320 / 7,653",
      studiesPct: "4.18%",
      studiesBar: 4.18,
      trials: "69 / 1,034",
      trialsPct: "6.67%",
      trialsBar: 6.67,
      unreportedNote: "Excluded: 257 unreported-after-completion (24.85%) & 244 unblinded ME/CFS trials.",
      breakdown: "26 positive · 21 null · 19 mixed · 2 feasibility · 1 harm. Severe patients included: 11 / 1,034 (1.06%)."
    },
    blinded: {
      label: "Blinded ME/CFS Trials (b = 1)",
      studies: "3,207 / 7,653",
      studiesPct: "41.91%",
      studiesBar: 41.91,
      trials: "168 / 1,034",
      trialsPct: "16.25%",
      trialsBar: 16.25,
      unreportedNote: "Drops 622 Long COVID-only & 244 unblinded trials, but still includes 63 unverified/unreported & 36 tiny N < 30 trials.",
      breakdown: "Unblinded subjective behavioral/rehab arms (127/412 = 30.8%) removed before outcome audit."
    },
    all: {
      label: "All Indexed Corpus (Unfiltered)",
      studies: "7,653 / 7,653",
      studiesPct: "100.00%",
      studiesBar: 100,
      trials: "1,034 / 1,034",
      trialsPct: "100.00%",
      trialsBar: 100,
      unreportedNote: "Unfiltered noise: 24.85% unreported after completion, 59.2% unblinded ME/CFS trials, 30.8% behavioural/rehab.",
      breakdown: "Never average raw trial counts — 93.33% fail conjunctive methodological rigor (data/solvingmecfs.org)."
    }
  };

  const EDITOR_ACTIONS = {
    approve_publish: {
      label: "Approve & Publish",
      message: "Approved & promoted to Track 2 publication (Human-Reviewed).",
      nextStatus: null
    },
    request_revision: {
      label: "Request Revision",
      message: "Revision requested — returned to agent queue with editorial note.",
      nextStatus: "Awaiting Sami"
    },
    promote_deep_dive: {
      label: "Promote to Deep-Dive",
      message: "Queued for Layer 3 Python statistical audit & Wiki constraint cross-check.",
      nextStatus: null
    },
    demote_low_signal: {
      label: "Demote / Low Signal",
      message: "Demoted as Low Signal — removed from default Observatory stream.",
      nextStatus: null
    },
    flag_erratum: {
      label: "Flag Error / Open Erratum",
      message: "Discrepancy flagged — /corrections/ erratum draft stub queued.",
      nextStatus: "Awaiting Sami"
    },
    mark_handled: {
      label: "Mark Handled",
      message: "Governance steering thread acknowledged and marked Handled.",
      nextStatus: "Handled"
    }
  };

  const root = document.documentElement;

  function safeGetStorage(key) {
    try {
      return window.localStorage.getItem(key);
    } catch (_) {
      return null;
    }
  }

  function safeSetStorage(key, value) {
    try {
      window.localStorage.setItem(key, value);
    } catch (_) {
      /* Ignore storage restrictions */
    }
  }

  function isValidTheme(value) {
    return value === "light" || value === "dark";
  }

  function isValidScale(value) {
    return value === "normal" || value === "large";
  }

  function isValidDirection(value) {
    return value === "a" || value === "b" || value === "c" || value === "split";
  }

  function syncFavicon(theme) {
    const links = document.querySelectorAll('link[rel="icon"]');
    links.forEach((link) => {
      const sizes = link.getAttribute("sizes") || "";
      if (link.hasAttribute("media")) {
        link.removeAttribute("media");
      }
      if (theme === "dark") {
        link.setAttribute("href", "./assets/logos/samilab-favicon-dark-32.png");
      } else if (sizes === "16x16") {
        link.setAttribute("href", "./assets/logos/samilab-favicon-light-16.png");
      } else {
        link.setAttribute("href", "./assets/logos/samilab-favicon-light-32.png");
      }
    });
  }

  function syncPreferenceButtons(theme, scale) {
    document.querySelectorAll("#toggle-theme, [data-toggle-theme]").forEach((btn) => {
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      const labelEl = btn.querySelector("[data-theme-label]");
      const labelText = theme === "dark" ? "Theme: Dark" : "Theme: Light";
      if (labelEl) {
        labelEl.textContent = labelText;
      } else {
        btn.textContent = labelText;
      }
    });

    document.querySelectorAll("#toggle-scale, [data-toggle-scale]").forEach((btn) => {
      btn.setAttribute("aria-pressed", scale === "large" ? "true" : "false");
      const labelEl = btn.querySelector("[data-scale-label]");
      const labelText = scale === "large" ? "Text: A+" : "Text: A";
      if (labelEl) {
        labelEl.textContent = labelText;
      } else {
        btn.textContent = labelText;
      }
    });
  }

  function broadcastToFrames(theme, scale, skipSourceWindow) {
    const frames = document.querySelectorAll("iframe[data-embed-frame]");
    frames.forEach((frame) => {
      try {
        if (frame.contentWindow && frame.contentWindow !== skipSourceWindow) {
          frame.contentWindow.postMessage({ type: "sami-sync", theme, scale }, "*");
        }
      } catch (_) {
        /* Ignore transient frame state before load */
      }
    });
  }

  function applyPreferences(theme, scale, options) {
    const opts = options || {};
    const nextTheme = isValidTheme(theme) ? theme : (root.dataset.theme || "light");
    const nextScale = isValidScale(scale) ? scale : (root.dataset.scale || "normal");

    root.dataset.theme = nextTheme;
    root.dataset.scale = nextScale;

    syncFavicon(nextTheme);
    syncPreferenceButtons(nextTheme, nextScale);

    if (opts.persist !== false) {
      safeSetStorage(STORAGE_THEME, nextTheme);
      safeSetStorage(STORAGE_SCALE, nextScale);
    }

    if (opts.broadcast !== false) {
      broadcastToFrames(nextTheme, nextScale, opts.skipSourceWindow || null);
      if (opts.notifyParent && window.parent && window.parent !== window) {
        try {
          window.parent.postMessage({ type: "sami-sync", theme: nextTheme, scale: nextScale }, "*");
        } catch (_) {
          /* Ignore parent postMessage errors */
        }
      }
    }
  }

  function initThemeAndScaleControls() {
    const params = new URLSearchParams(window.location.search);
    if (params.get("embed") === "1") {
      root.dataset.embed = "1";
    }

    const currentTheme = isValidTheme(root.dataset.theme)
      ? root.dataset.theme
      : (safeGetStorage(STORAGE_THEME) || "light");
    const currentScale = isValidScale(root.dataset.scale)
      ? root.dataset.scale
      : (safeGetStorage(STORAGE_SCALE) || "normal");

    applyPreferences(currentTheme, currentScale, { persist: false, broadcast: false });

    document.querySelectorAll("#toggle-theme, [data-toggle-theme]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const nextTheme = root.dataset.theme === "dark" ? "light" : "dark";
        const scaleNow = root.dataset.scale || "normal";
        applyPreferences(nextTheme, scaleNow, {
          persist: true,
          broadcast: true,
          notifyParent: true
        });
      });
    });

    document.querySelectorAll("#toggle-scale, [data-toggle-scale]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const themeNow = root.dataset.theme || "light";
        const nextScale = root.dataset.scale === "large" ? "normal" : "large";
        applyPreferences(themeNow, nextScale, {
          persist: true,
          broadcast: true,
          notifyParent: true
        });
      });
    });

    const frames = document.querySelectorAll("iframe[data-embed-frame]");
    frames.forEach((frame) => {
      frame.addEventListener("load", () => {
        const themeNow = root.dataset.theme || "light";
        const scaleNow = root.dataset.scale || "normal";
        try {
          if (frame.contentWindow) {
            frame.contentWindow.postMessage({ type: "sami-sync", theme: themeNow, scale: scaleNow }, "*");
          }
        } catch (_) {
          /* Ignore */
        }
      });
    });

    window.addEventListener("message", (event) => {
      const originOk = event.origin === window.location.origin || event.origin === "null";
      if (!originOk || !event.data || event.data.type !== "sami-sync") {
        return;
      }
      const incomingTheme = isValidTheme(event.data.theme) ? event.data.theme : root.dataset.theme;
      const incomingScale = isValidScale(event.data.scale) ? event.data.scale : root.dataset.scale;

      if (incomingTheme === root.dataset.theme && incomingScale === root.dataset.scale) {
        return;
      }

      const hasFrames = document.querySelectorAll("iframe[data-embed-frame]").length > 0;
      applyPreferences(incomingTheme, incomingScale, {
        persist: true,
        broadcast: hasFrames,
        skipSourceWindow: event.source || null,
        notifyParent: false
      });
    });

    window.addEventListener("storage", (event) => {
      if (event.key === STORAGE_THEME || event.key === STORAGE_SCALE) {
        const nextTheme = isValidTheme(safeGetStorage(STORAGE_THEME)) ? safeGetStorage(STORAGE_THEME) : root.dataset.theme;
        const nextScale = isValidScale(safeGetStorage(STORAGE_SCALE)) ? safeGetStorage(STORAGE_SCALE) : root.dataset.scale;
        applyPreferences(nextTheme, nextScale, { persist: false, broadcast: false });
      } else if (event.key === STORAGE_DIR && isValidDirection(event.newValue)) {
        setComparatorDirection(event.newValue, { persist: false });
      }
    });
  }

  function setComparatorDirection(dir, options) {
    const opts = options || {};
    const tabs = document.querySelectorAll("[data-dir-tab]");
    if (tabs.length === 0) {
      return;
    }

    const nextDir = isValidDirection(dir) ? dir : "a";
    root.dataset.direction = nextDir;

    tabs.forEach((tab) => {
      const isSelected = tab.getAttribute("data-dir-tab") === nextDir;
      tab.setAttribute("aria-selected", isSelected ? "true" : "false");
      tab.setAttribute("aria-pressed", isSelected ? "true" : "false");
      tab.classList.toggle("is-active", isSelected);
    });

    document.querySelectorAll("[data-pane]").forEach((pane) => {
      const paneId = pane.getAttribute("data-pane");
      pane.classList.toggle("is-active", nextDir === "split" || paneId === nextDir);
    });

    if (opts.persist !== false) {
      safeSetStorage(STORAGE_DIR, nextDir);
      try {
        window.history.replaceState(null, "", "#dir=" + nextDir);
      } catch (_) {
        /* Ignore history restrictions */
      }
    }

    broadcastToFrames(root.dataset.theme || "light", root.dataset.scale || "normal", null);
  }

  function setComparatorViewport(viewport) {
    const stage = document.querySelector(".comparator-stage");
    const buttons = document.querySelectorAll("[data-viewport-btn]");
    if (!stage || buttons.length === 0) {
      return;
    }

    const allowed = viewport === "desktop" || viewport === "reading" || viewport === "mobile";
    const nextViewport = allowed ? viewport : "desktop";
    root.dataset.viewport = nextViewport;
    stage.dataset.viewport = nextViewport;

    buttons.forEach((btn) => {
      const active = btn.getAttribute("data-viewport-btn") === nextViewport;
      btn.setAttribute("aria-pressed", active ? "true" : "false");
      btn.classList.toggle("is-active", active);
    });
  }

  function initComparatorControls() {
    const tabs = document.querySelectorAll("[data-dir-tab]");
    if (tabs.length > 0) {
      const hashMatch = window.location.hash.match(/dir=(a|b|c|split)/);
      const queryDir = new URLSearchParams(window.location.search).get("dir");
      const initialDir = isValidDirection(queryDir)
        ? queryDir
        : (hashMatch && isValidDirection(hashMatch[1]))
          ? hashMatch[1]
          : isValidDirection(root.dataset.direction)
            ? root.dataset.direction
            : (safeGetStorage(STORAGE_DIR) || "a");

      setComparatorDirection(initialDir, { persist: false });

      tabs.forEach((tab) => {
        tab.addEventListener("click", () => {
          setComparatorDirection(tab.getAttribute("data-dir-tab"), { persist: true });
        });
      });
    }

    const viewportBtns = document.querySelectorAll("[data-viewport-btn]");
    if (viewportBtns.length > 0) {
      setComparatorViewport(root.dataset.viewport || "desktop");
      viewportBtns.forEach((btn) => {
        btn.addEventListener("click", () => {
          const targetVp = btn.getAttribute("data-viewport-btn");
          if (root.dataset.direction === "split") {
            setComparatorDirection("a", { persist: true });
          }
          setComparatorViewport(targetVp);
        });
      });
    }
  }

  /* Generic Interactive Switch Groups (Option A chart toggles, Option B OWID dataset & view tabs) */
  function initSwitchGroups() {
    document.querySelectorAll("[data-switch-group]").forEach((group) => {
      const groupName = group.getAttribute("data-switch-group");
      const buttons = group.querySelectorAll('[data-switch-btn="' + groupName + '"]');
      const panels = group.querySelectorAll('[data-switch-panel="' + groupName + '"]');
      if (buttons.length === 0 || panels.length === 0) {
        return;
      }

      function activate(targetVal) {
        buttons.forEach((btn) => {
          const active = btn.getAttribute("data-switch-target") === targetVal;
          btn.classList.toggle("is-active", active);
          if (btn.getAttribute("role") === "tab") {
            btn.setAttribute("aria-selected", active ? "true" : "false");
          } else {
            btn.setAttribute("aria-pressed", active ? "true" : "false");
          }
        });

        panels.forEach((panel) => {
          const match = panel.getAttribute("data-switch-id") === targetVal;
          panel.hidden = !match;
        });
      }

      buttons.forEach((btn) => {
        btn.addEventListener("click", () => {
          activate(btn.getAttribute("data-switch-target"));
        });
      });
    });
  }

  /* Option B: Live Non-Additive Evidence Gate Simulator */
  function initEvidenceGateSimulator() {
    const presetButtons = document.querySelectorAll("[data-filter-preset]");
    const outputEl = document.querySelector("[data-filter-output]");
    if (presetButtons.length === 0 || !outputEl) {
      return;
    }

    function applyPreset(key) {
      const preset = GATE_PRESETS[key] || GATE_PRESETS.strict;

      presetButtons.forEach((btn) => {
        const active = btn.getAttribute("data-filter-preset") === key;
        btn.setAttribute("aria-pressed", active ? "true" : "false");
        btn.classList.toggle("is-active", active);
      });

      const labelEl = outputEl.querySelector("[data-gate-label]");
      const trialsEl = outputEl.querySelector("[data-gate-trials]");
      const trialsPctEl = outputEl.querySelector("[data-gate-trials-pct]");
      const studiesEl = outputEl.querySelector("[data-gate-studies]");
      const studiesPctEl = outputEl.querySelector("[data-gate-studies-pct]");
      const noteEl = outputEl.querySelector("[data-gate-note]");
      const breakdownEl = outputEl.querySelector("[data-gate-breakdown]");
      const trialsBar = outputEl.querySelector('[data-gate-bar="trials"]');
      const studiesBar = outputEl.querySelector('[data-gate-bar="studies"]');

      if (labelEl) labelEl.textContent = preset.label;
      if (trialsEl) trialsEl.textContent = preset.trials;
      if (trialsPctEl) trialsPctEl.textContent = preset.trialsPct;
      if (studiesEl) studiesEl.textContent = preset.studies;
      if (studiesPctEl) studiesPctEl.textContent = preset.studiesPct;
      if (noteEl) noteEl.textContent = preset.unreportedNote;
      if (breakdownEl) breakdownEl.textContent = preset.breakdown;
      if (trialsBar) trialsBar.style.width = Math.max(preset.trialsBar, 2) + "%";
      if (studiesBar) studiesBar.style.width = Math.max(preset.studiesBar, 2) + "%";
    }

    presetButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        applyPreset(btn.getAttribute("data-filter-preset"));
      });
    });
  }

  /* Option B: Mobile Observatory Rail Drawer */
  function initMobileRailDrawer() {
    const toggleBtn = document.querySelector("[data-rail-toggle]");
    const drawer = document.querySelector("[data-rail-drawer]");
    if (!toggleBtn || !drawer) {
      return;
    }

    function setOpen(open) {
      drawer.classList.toggle("is-open", open);
      toggleBtn.setAttribute("aria-expanded", open ? "true" : "false");
    }

    toggleBtn.addEventListener("click", () => {
      setOpen(!drawer.classList.contains("is-open"));
    });

    drawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        if (window.innerWidth < 960) {
          setOpen(false);
        }
      });
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && drawer.classList.contains("is-open")) {
        setOpen(false);
        toggleBtn.focus();
      }
    });
  }

  /* Option C: Dossier Deck Filter */
  function initDossierDeckFilter() {
    const filterBtns = document.querySelectorAll("[data-dossier-filter]");
    const plates = document.querySelectorAll("[data-dossier-plate]");
    if (filterBtns.length === 0 || plates.length === 0) {
      return;
    }

    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const tag = btn.getAttribute("data-dossier-filter");
        filterBtns.forEach((b) => {
          const active = b === btn;
          b.setAttribute("aria-pressed", active ? "true" : "false");
          b.classList.toggle("is-active", active);
        });
        plates.forEach((plate) => {
          const cat = plate.getAttribute("data-dossier-plate");
          const match = tag === "all" || cat === tag;
          plate.classList.toggle("is-dimmed", !match);
        });
      });
    });
  }

  /* Toggleable Private Editor Steering Dock + 6 Locked Actions */
  function initEditorDock() {
    const dockToggle = document.querySelector("[data-editor-dock-toggle]");
    const dockBody = document.querySelector("[data-editor-dock-body]");
    if (dockToggle && dockBody) {
      dockToggle.addEventListener("click", () => {
        const isHidden = dockBody.hidden;
        dockBody.hidden = !isHidden;
        dockToggle.setAttribute("aria-expanded", isHidden ? "true" : "false");
        dockToggle.textContent = isHidden ? "Hide Private Controls" : "Open Editor Dock (6 Actions)";
      });
    }

    const actionBtns = document.querySelectorAll("[data-editor-action]");
    const statusBadge = document.querySelector("[data-thread-status]");
    const logEl = document.querySelector("[data-editor-log]");
    if (actionBtns.length === 0) {
      return;
    }

    actionBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const actionKey = btn.getAttribute("data-editor-action");
        const spec = EDITOR_ACTIONS[actionKey];
        if (!spec) {
          return;
        }

        if (statusBadge && spec.nextStatus) {
          statusBadge.textContent = spec.nextStatus;
          if (spec.nextStatus === "Handled") {
            statusBadge.setAttribute("data-thread-status", "handled");
            statusBadge.classList.remove("sami-badge--warn", "sami-badge--blue");
            statusBadge.classList.add("sami-badge--teal");
          } else {
            statusBadge.setAttribute("data-thread-status", "needs-sami");
            statusBadge.classList.remove("sami-badge--teal", "sami-badge--blue");
            statusBadge.classList.add("sami-badge--warn");
          }
        }

        if (logEl) {
          const now = new Date();
          const hh = String(now.getUTCHours()).padStart(2, "0");
          const mm = String(now.getUTCMinutes()).padStart(2, "0");
          const ss = String(now.getUTCSeconds()).padStart(2, "0");
          logEl.textContent = "[" + hh + ":" + mm + ":" + ss + " UTC] " + spec.label + ": " + spec.message;
        }
      });
    });
  }

  function init() {
    initThemeAndScaleControls();
    initComparatorControls();
    initSwitchGroups();
    initEvidenceGateSimulator();
    initMobileRailDrawer();
    initDossierDeckFilter();
    initEditorDock();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
