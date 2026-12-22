/* ==========================================================================
   samilab /design/ Stage 1 — Lightweight Progressive Enhancement JS (ES2020)
   Zero build step · Zero external dependencies · Bidirectional iframe sync
   ========================================================================== */
(function () {
  "use strict";

  const STORAGE_THEME = "sami-design-theme";
  const STORAGE_SCALE = "sami-design-scale";
  const STORAGE_DIR = "sami-design-dir";

  const FILTER_PRESETS = {
    strict: {
      label: "Strict Evidence (Default)",
      studies: "320 / 7,653 (4.18%)",
      trials: "69 / 1,034 (6.67%)",
      delta: "Retention delta vs. All Indexed: -95.82% studies / -93.33% trials filtered for bias, preprints, or missing data."
    },
    exploratory: {
      label: "Exploratory / Preprints",
      studies: "3,207 / 7,653 (41.91%)",
      trials: "168 / 1,034 (16.25%)",
      delta: "Retention delta vs. All Indexed: -58.09% studies / -83.75% trials (retains blinded & preliminary cohorts)."
    },
    all: {
      label: "All Indexed",
      studies: "7,653 / 7,653 (100.00%)",
      trials: "1,034 / 1,034 (100.00%)",
      delta: "Retention delta vs. All Indexed: 0.00% (unfiltered corpus; includes 257/1,034 = 24.85% unreported trials)."
    }
  };

  const EDITOR_ACTIONS = {
    approve_publish: {
      label: "Approve & Publish",
      message: "Approved & queued for Track 2 publication (Human-Reviewed).",
      nextStatus: null
    },
    request_revision: {
      label: "Request Revision",
      message: "Revision requested — returned to agent queue with editorial note.",
      nextStatus: "Awaiting Sami"
    },
    promote_deep_dive: {
      label: "Promote to Deep-Dive",
      message: "Promoted to Priority Deep-Dive queue for Layer 3 statistical verification.",
      nextStatus: null
    },
    demote_low_signal: {
      label: "Demote / Low Signal",
      message: "Demoted as Low Signal — excluded from default front-page stream.",
      nextStatus: null
    },
    flag_erratum: {
      label: "Flag Error / Open Erratum",
      message: "Potential methodological discrepancy flagged — erratum draft opened.",
      nextStatus: "Awaiting Sami"
    },
    mark_handled: {
      label: "Mark Handled",
      message: "Governance thread resolved and marked Handled.",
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
    const themeBtn = document.getElementById("toggle-theme");
    if (themeBtn) {
      themeBtn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      const labelEl = themeBtn.querySelector("[data-theme-label]");
      const labelText = theme === "dark" ? "Theme: Dark" : "Theme: Light";
      if (labelEl) {
        labelEl.textContent = labelText;
      } else {
        themeBtn.textContent = labelText;
      }
    }

    const scaleBtn = document.getElementById("toggle-scale");
    if (scaleBtn) {
      scaleBtn.setAttribute("aria-pressed", scale === "large" ? "true" : "false");
      const labelEl = scaleBtn.querySelector("[data-scale-label]");
      const labelText = scale === "large" ? "Text: A+" : "Text: A";
      if (labelEl) {
        labelEl.textContent = labelText;
      } else {
        scaleBtn.textContent = labelText;
      }
    }
  }

  function broadcastToFrames(theme, scale, skipSourceWindow) {
    const frames = document.querySelectorAll("iframe[data-embed-frame]");
    frames.forEach((frame) => {
      try {
        if (frame.contentWindow && frame.contentWindow !== skipSourceWindow) {
          frame.contentWindow.postMessage({ type: "sami-sync", theme, scale }, "*");
        }
      } catch (_) {
        /* Ignore cross-frame transient state before load */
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
          /* Ignore parent postMessage failures */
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

    const themeBtn = document.getElementById("toggle-theme");
    if (themeBtn) {
      themeBtn.addEventListener("click", () => {
        const nextTheme = root.dataset.theme === "dark" ? "light" : "dark";
        const scaleNow = root.dataset.scale || "normal";
        applyPreferences(nextTheme, scaleNow, {
          persist: true,
          broadcast: true,
          notifyParent: true
        });
      });
    }

    const scaleBtn = document.getElementById("toggle-scale");
    if (scaleBtn) {
      scaleBtn.addEventListener("click", () => {
        const themeNow = root.dataset.theme || "light";
        const nextScale = root.dataset.scale === "large" ? "normal" : "large";
        applyPreferences(themeNow, nextScale, {
          persist: true,
          broadcast: true,
          notifyParent: true
        });
      });
    }

    /* Push current state to every embed iframe when it finishes loading */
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

    /* Bidirectional postMessage sync */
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

    /* Cross-tab / iframe localStorage fallback sync */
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

    const panes = document.querySelectorAll("[data-pane], [data-panel]");
    panes.forEach((pane) => {
      const paneId = pane.getAttribute("data-pane") || pane.getAttribute("data-panel");
      const active = nextDir === "split" || paneId === nextDir;
      pane.classList.toggle("is-active", active);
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
          const targetDir = tab.getAttribute("data-dir-tab");
          setComparatorDirection(targetDir, { persist: true });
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

  function initLibraryFilterPreview() {
    const presetButtons = document.querySelectorAll("[data-filter-preset]");
    const outputEl = document.querySelector("[data-filter-output]");
    if (presetButtons.length === 0 || !outputEl) {
      return;
    }

    function applyFilterPreset(presetKey) {
      const preset = FILTER_PRESETS[presetKey] || FILTER_PRESETS.strict;

      presetButtons.forEach((btn) => {
        const active = btn.getAttribute("data-filter-preset") === presetKey;
        btn.setAttribute("aria-pressed", active ? "true" : "false");
        btn.classList.toggle("is-active", active);
      });

      const statsEl = outputEl.querySelector(".sami-filter-stats");
      const deltaClassEl = outputEl.querySelector(".sami-filter-delta");
      const studiesEl = outputEl.querySelector("[data-filter-studies]");
      const trialsEl = outputEl.querySelector("[data-filter-trials]");
      const deltaEl = outputEl.querySelector("[data-filter-delta]");

      if (statsEl && deltaClassEl) {
        statsEl.textContent = "Studies: " + preset.studies + " · Clinical Trials: " + preset.trials;
        deltaClassEl.textContent = preset.delta;
      } else if (studiesEl && trialsEl && deltaEl) {
        studiesEl.textContent = preset.studies;
        trialsEl.textContent = preset.trials;
        deltaEl.textContent = preset.delta;
      } else {
        outputEl.textContent =
          preset.label +
          " — Studies: " + preset.studies +
          " · Trials: " + preset.trials +
          " · " + preset.delta;
      }
    }

    presetButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        applyFilterPreset(btn.getAttribute("data-filter-preset"));
      });
    });
  }

  function initEditorActionBar() {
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
            statusBadge.setAttribute("data-status", "handled");
            statusBadge.classList.remove("sami-badge--warn", "sami-badge--blue");
            statusBadge.classList.add("sami-badge--teal");
          } else {
            statusBadge.setAttribute("data-thread-status", "needs-sami");
            statusBadge.setAttribute("data-status", "awaiting");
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
    initLibraryFilterPreview();
    initEditorActionBar();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
