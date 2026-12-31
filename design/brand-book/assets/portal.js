/* ==========================================================================
   samilab Brand Book — Stage 2 Phase A Progressive Enhancement JS (ES2020)
   Zero build step · Zero external dependencies
   ========================================================================== */
(function () {
  "use strict";

  var STORAGE_THEME = "sami-design-theme";
  var STORAGE_SCALE = "sami-design-scale";
  var root = document.documentElement;

  var OBSERVATORY_PLATES = {
    light: {
      src: "./assets/mockup-observatory-light.png",
      title: "Mockup 1: Observatory / Layer 0 (Low-Glare Light)",
      caption: "7+5 broadsheet front page on #C2CBC8 canvas pairing clinical severity (EQ-5D -0.29, SF-36 PCS 26.8) against the >3,000:1 fiscal leverage ratio and 6 Living Dossier portals.",
      meta: "Aspect 16:9 | Ground #C2CBC8 | WordPress Classic Theme Target"
    },
    dark: {
      src: "./assets/mockup-observatory-dark.png",
      title: "Mockup 1: Observatory / Layer 0 (Anti-Halation Dark)",
      caption: "Exact structural mirror of the Light Observatory layout rendered on lifted slate #273136, elevated #313D43 plates, and chalk #D4E0DE ink with zero halation bloom.",
      meta: "Aspect 16:9 | Ground #273136 | WordPress Classic Theme Target"
    }
  };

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

  function syncButtons(theme, scale) {
    var themeBtns = document.querySelectorAll("#theme-toggle, [data-theme-toggle]");
    themeBtns.forEach(function (btn) {
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      btn.textContent = theme === "dark" ? "Theme: Dark" : "Theme: Light";
    });

    var scaleBtns = document.querySelectorAll("#scale-toggle, [data-scale-toggle]");
    scaleBtns.forEach(function (btn) {
      btn.setAttribute("aria-pressed", scale === "large" ? "true" : "false");
      btn.textContent = scale === "large" ? "Text: A+" : "Text: A";
    });

    var mirrorBtns = document.querySelectorAll("[data-scale-mirror]");
    mirrorBtns.forEach(function (btn) {
      btn.setAttribute("aria-pressed", scale === "large" ? "true" : "false");
      btn.textContent = scale === "large" ? "Active: A+ (18.4px) · Switch to A" : "Active: A (16px) · Switch to A+";
    });
  }

  function applyPreferences(theme, scale, persist) {
    var nextTheme = isValidTheme(theme) ? theme : (root.getAttribute("data-theme") || "light");
    var nextScale = isValidScale(scale) ? scale : (root.getAttribute("data-scale") || "normal");

    root.setAttribute("data-theme", nextTheme);
    root.setAttribute("data-scale", nextScale);
    syncButtons(nextTheme, nextScale);

    if (persist) {
      safeSetStorage(STORAGE_THEME, nextTheme);
      safeSetStorage(STORAGE_SCALE, nextScale);
    }
  }

  function initThemeAndScale() {
    var currentTheme = root.getAttribute("data-theme");
    if (!isValidTheme(currentTheme)) {
      currentTheme = safeGetStorage(STORAGE_THEME) || "light";
    }
    var currentScale = root.getAttribute("data-scale");
    if (!isValidScale(currentScale)) {
      currentScale = safeGetStorage(STORAGE_SCALE) || "normal";
    }

    applyPreferences(currentTheme, currentScale, false);

    document.querySelectorAll("#theme-toggle, [data-theme-toggle]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var now = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
        applyPreferences(now, root.getAttribute("data-scale"), true);
      });
    });

    document.querySelectorAll("#scale-toggle, [data-scale-toggle], [data-scale-mirror]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var now = root.getAttribute("data-scale") === "large" ? "normal" : "large";
        applyPreferences(root.getAttribute("data-theme"), now, true);
      });
    });

    window.addEventListener("storage", function (event) {
      if (event.key === STORAGE_THEME || event.key === STORAGE_SCALE) {
        var t = safeGetStorage(STORAGE_THEME);
        var s = safeGetStorage(STORAGE_SCALE);
        applyPreferences(
          isValidTheme(t) ? t : root.getAttribute("data-theme"),
          isValidScale(s) ? s : root.getAttribute("data-scale"),
          false
        );
      }
    });
  }

  function initObservatorySwitcher() {
    var btns = document.querySelectorAll("[data-observatory-theme]");
    var lightImg = document.getElementById("observatory-img-light");
    var darkImg = document.getElementById("observatory-img-dark");
    var zoomTrigger = document.getElementById("observatory-zoom-trigger");

    if (!btns.length || !lightImg || !darkImg || !zoomTrigger) {
      return;
    }

    function selectVariant(variant) {
      var mode = variant === "dark" ? "dark" : "light";
      var spec = OBSERVATORY_PLATES[mode];

      lightImg.hidden = mode !== "light";
      darkImg.hidden = mode !== "dark";

      btns.forEach(function (btn) {
        var active = btn.getAttribute("data-observatory-theme") === mode;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-pressed", active ? "true" : "false");
      });

      zoomTrigger.setAttribute("data-plate-src", spec.src);
      zoomTrigger.setAttribute("data-plate-title", spec.title);
      zoomTrigger.setAttribute("data-plate-caption", spec.caption);
      zoomTrigger.setAttribute("data-plate-meta", spec.meta);
    }

    btns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        selectVariant(btn.getAttribute("data-observatory-theme"));
      });
    });
  }

  function initLightbox() {
    var dialog = document.getElementById("plate-lightbox");
    var closeBtn = document.getElementById("lightbox-close");
    var imgEl = document.getElementById("lightbox-img");
    var titleEl = document.getElementById("lightbox-title");
    var captionEl = document.getElementById("lightbox-caption");
    var metaEl = document.getElementById("lightbox-meta");
    var triggers = document.querySelectorAll(".plate-zoom-trigger");

    if (!dialog || !closeBtn || !imgEl || !titleEl || !captionEl || !metaEl || !triggers.length) {
      return;
    }

    var lastTrigger = null;

    function openLightbox(trigger) {
      lastTrigger = trigger;
      var src = trigger.getAttribute("data-plate-src") || "";
      var title = trigger.getAttribute("data-plate-title") || "Plate preview";
      var caption = trigger.getAttribute("data-plate-caption") || "";
      var meta = trigger.getAttribute("data-plate-meta") || "";
      var thumbImg = trigger.querySelector("img:not([hidden])");

      imgEl.setAttribute("src", src);
      imgEl.setAttribute("alt", thumbImg ? (thumbImg.getAttribute("alt") || title) : title);
      titleEl.textContent = title;
      captionEl.textContent = caption;
      metaEl.textContent = meta;

      if (typeof dialog.showModal === "function") {
        dialog.showModal();
      } else {
        dialog.setAttribute("open", "");
      }
      closeBtn.focus();
    }

    function closeLightbox() {
      if (dialog.open) {
        if (typeof dialog.close === "function") {
          dialog.close();
        } else {
          dialog.removeAttribute("open");
          restoreFocus();
        }
      }
    }

    function restoreFocus() {
      if (lastTrigger && typeof lastTrigger.focus === "function") {
        lastTrigger.focus();
        lastTrigger = null;
      }
    }

    triggers.forEach(function (trigger) {
      trigger.addEventListener("click", function () {
        openLightbox(trigger);
      });
    });

    closeBtn.addEventListener("click", closeLightbox);

    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) {
        closeLightbox();
      }
    });

    dialog.addEventListener("close", restoreFocus);
  }

  function init() {
    initThemeAndScale();
    initObservatorySwitcher();
    initLightbox();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
