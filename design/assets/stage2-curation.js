/* ==========================================================================
   samilab Design Stage 2 — Dynamic Local NAS Curation & Interactive Hub JS
   Persists votes, tags, notes, custom URLs & mockup feedback to ./api/curation.php
   with automatic localStorage fallback for offline file:// viewing.
   ========================================================================== */

(function () {
  "use strict";

  var API_URL = "./api/curation.php";
  var LS_KEY = "sami-stage2-curation-fallback";
  var THEME_KEY = "sami-design-theme";
  var SCALE_KEY = "sami-design-scale";
  var FAVICON_KEY = "sami-design-favicon-preview";

  var state = {
    storage: "nas-php-json",
    selections: {},
    custom_items: [],
    mockup_feedback: {}
  };

  var toastTimer = null;

  function showToast(msg) {
    var el = document.getElementById("s2-toast");
    if (!el) return;
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () {
      el.hidden = true;
    }, 2400);
  }

  function setSyncPill(mode, text) {
    var pill = document.getElementById("sync-pill");
    if (!pill) return;
    pill.classList.remove("is-saving", "is-offline");
    if (mode === "saving") pill.classList.add("is-saving");
    if (mode === "offline") pill.classList.add("is-offline");
    pill.textContent = text;
  }

  function autoResize(el) {
    if (!el || el.tagName !== "TEXTAREA") return;
    el.style.height = "auto";
    var h = Math.max(36, el.scrollHeight);
    if (h > 260) {
      el.style.height = "260px";
      el.style.overflowY = "auto";
    } else {
      el.style.height = h + "px";
      el.style.overflowY = "hidden";
    }
  }

  /* ------------------------------------------------------------------------
     Theme & Reading Scale Controls (Anti-Flash Sync)
     ------------------------------------------------------------------------ */
  function initDisplayControls() {
    var root = document.documentElement;
    var themeBtn = document.getElementById("theme-toggle");
    var scaleBtn = document.getElementById("scale-toggle");

    function paintButtons() {
      var isDark = root.getAttribute("data-theme") === "dark";
      var isLarge = root.getAttribute("data-scale") === "large";
      if (themeBtn) {
        themeBtn.textContent = isDark ? "Theme: Dark" : "Theme: Light";
        themeBtn.setAttribute("aria-pressed", String(isDark));
      }
      if (scaleBtn) {
        scaleBtn.textContent = isLarge ? "Text: A+" : "Text: A";
        scaleBtn.setAttribute("aria-pressed", String(isLarge));
      }
    }

    if (themeBtn) {
      themeBtn.addEventListener("click", function () {
        var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        try { localStorage.setItem(THEME_KEY, next); } catch (e) {}
        paintButtons();
        syncFaviconToTheme();
      });
    }

    if (scaleBtn) {
      scaleBtn.addEventListener("click", function () {
        var next = root.getAttribute("data-scale") === "large" ? "normal" : "large";
        root.setAttribute("data-scale", next);
        try { localStorage.setItem(SCALE_KEY, next); } catch (e) {}
        paintButtons();
      });
    }

    paintButtons();
  }

  /* ------------------------------------------------------------------------
     Backend Persistence (Native PHP 8.3 JSON API + localStorage Fallback)
     ------------------------------------------------------------------------ */
  function loadLocalFallback() {
    try {
      var raw = localStorage.getItem(LS_KEY);
      if (raw) {
        var parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object") {
          state.selections = parsed.selections || {};
          state.custom_items = Array.isArray(parsed.custom_items) ? parsed.custom_items : [];
          state.mockup_feedback = parsed.mockup_feedback || {};
        }
      }
    } catch (e) {}
  }

  function saveLocalFallback() {
    try {
      localStorage.setItem(LS_KEY, JSON.stringify({
        selections: state.selections,
        custom_items: state.custom_items,
        mockup_feedback: state.mockup_feedback
      }));
    } catch (e) {}
  }

  function fetchState() {
    if (window.location.protocol === "file:") {
      state.storage = "local-browser";
      loadLocalFallback();
      setSyncPill("offline", "Local Browser");
      renderAll();
      return;
    }

    fetch(API_URL, { cache: "no-store" })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then(function (data) {
        if (data && data.ok && data.state) {
          state.storage = data.storage || "nas-php-json";
          state.selections = data.state.selections || {};
          state.custom_items = Array.isArray(data.state.custom_items) ? data.state.custom_items : [];
          state.mockup_feedback = data.state.mockup_feedback || {};
          saveLocalFallback();
          setSyncPill("ok", "NAS Synced");
        } else {
          throw new Error("Bad state payload");
        }
        renderAll();
      })
      .catch(function () {
        state.storage = "local-browser";
        loadLocalFallback();
        setSyncPill("offline", "Local Browser");
        renderAll();
      });
  }

  function postAction(payload, okToast) {
    setSyncPill("saving", "Saving...");
    if (state.storage !== "nas-php-json") {
      applyOfflineAction(payload);
      saveLocalFallback();
      setSyncPill("offline", "Saved Locally");
      renderAll();
      if (okToast) showToast(okToast);
      return Promise.resolve(true);
    }

    return fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        if (data && data.ok && data.state) {
          state.selections = data.state.selections || {};
          state.custom_items = Array.isArray(data.state.custom_items) ? data.state.custom_items : [];
          state.mockup_feedback = data.state.mockup_feedback || {};
          saveLocalFallback();
          setSyncPill("ok", "NAS Synced");
          renderAll();
          if (okToast) showToast(okToast);
          return true;
        }
        throw new Error((data && data.error) || "Save failed");
      })
      .catch(function (err) {
        applyOfflineAction(payload);
        saveLocalFallback();
        setSyncPill("offline", "Saved Locally");
        renderAll();
        showToast("Saved locally (" + err.message + ")");
        return false;
      });
  }

  function applyOfflineAction(p) {
    if (p.action === "set_vote") {
      if (p.status === "unreviewed" && (!p.tags || !p.tags.length) && !p.note) {
        delete state.selections[p.id];
      } else {
        state.selections[p.id] = { status: p.status, tags: p.tags || [], note: p.note || "" };
      }
    } else if (p.action === "add_item") {
      var cid = "custom-" + Date.now();
      state.custom_items.push({
        id: cid, board: p.board || "both", title: p.title, url: p.url,
        page_label: p.page_label || "Submitted reference", tags: p.tags || [], note: p.note || ""
      });
      state.selections[cid] = { status: "adopt", tags: p.tags || [], note: p.note || "" };
    } else if (p.action === "delete_custom") {
      state.custom_items = state.custom_items.filter(function (x) { return x.id !== p.id; });
      delete state.selections[p.id];
    } else if (p.action === "set_mockup_feedback") {
      if (p.status === "unreviewed" && !p.note) {
        delete state.mockup_feedback[p.id];
      } else {
        state.mockup_feedback[p.id] = { status: p.status, note: p.note || "" };
      }
    }
  }

  /* ------------------------------------------------------------------------
     Inspiration Board Interactions (Votes, Tags, Notes, Filters, Custom URLs)
     ------------------------------------------------------------------------ */
  var activeFilter = "all";

  function getSelection(id) {
    var rec = state.selections[id];
    if (!rec) return { status: "unreviewed", tags: [], note: "" };
    return {
      status: rec.status || "unreviewed",
      tags: Array.isArray(rec.tags) ? rec.tags.slice() : [],
      note: rec.note || ""
    };
  }

  function wireCard(card) {
    if (card.dataset.wired === "1") return;
    card.dataset.wired = "1";
    var id = card.getAttribute("data-item-id");

    card.querySelectorAll("[data-vote-action]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var cur = getSelection(id);
        var clicked = btn.getAttribute("data-vote-action");
        var nextStatus = cur.status === clicked ? "unreviewed" : clicked;
        postAction({
          action: "set_vote",
          id: id,
          status: nextStatus,
          tags: cur.tags,
          note: cur.note
        }, nextStatus === "unreviewed" ? "Vote cleared" : "Saved to NAS: " + nextStatus);
      });
    });

    card.querySelectorAll("[data-tag-chip]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        var cur = getSelection(id);
        var tag = chip.getAttribute("data-tag-chip");
        var idx = cur.tags.indexOf(tag);
        if (idx >= 0) {
          cur.tags.splice(idx, 1);
        } else {
          cur.tags.push(tag);
          if (cur.status === "unreviewed") cur.status = "borrow";
        }
        postAction({
          action: "set_vote",
          id: id,
          status: cur.status,
          tags: cur.tags,
          note: cur.note
        }, "Tag updated on NAS");
      });
    });

    var noteInput = card.querySelector("[data-note-input]");
    var noteSaveBtn = card.querySelector("[data-note-save]");
    function commitNote() {
      if (!noteInput) return;
      var cur = getSelection(id);
      var nextNote = noteInput.value.trim();
      if (nextNote === cur.note) return;
      postAction({
        action: "set_vote",
        id: id,
        status: cur.status,
        tags: cur.tags,
        note: nextNote
      }, "Note saved to NAS");
    }
    if (noteInput) {
      noteInput.addEventListener("input", function () { autoResize(noteInput); });
      noteInput.addEventListener("blur", commitNote);
      noteInput.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" && (ev.ctrlKey || ev.metaKey)) {
          ev.preventDefault();
          commitNote();
        }
      });
      autoResize(noteInput);
    }
    if (noteSaveBtn) {
      noteSaveBtn.addEventListener("click", commitNote);
    }

    var delBtn = card.querySelector("[data-delete-custom]");
    if (delBtn) {
      delBtn.addEventListener("click", function () {
        postAction({ action: "delete_custom", id: id }, "Custom reference removed");
      });
    }
  }

  function renderCustomCards() {
    var container = document.getElementById("custom-insp-grid");
    if (!container) return;
    var board = document.body.getAttribute("data-board") || "both";
    var matching = state.custom_items.filter(function (it) {
      return it.board === "both" || it.board === board;
    });

    container.innerHTML = "";
    var section = document.getElementById("custom-insp-section");
    if (section) section.hidden = matching.length === 0;

    matching.forEach(function (it) {
      var art = document.createElement("article");
      art.className = "insp-card";
      art.setAttribute("data-item-id", it.id);
      art.setAttribute("data-overlap", it.board === "both" ? "1" : "0");

      var tagsHtml = (it.tags || []).map(function (t) {
        return '<span class="pill pill-teal">' + escapeHtml(t) + "</span>";
      }).join(" ");

      art.innerHTML =
        '<div class="insp-body">' +
          '<div class="insp-top-meta">' +
            '<div class="insp-pills"><span class="pill pill-blue">Added by Richard</span> ' + tagsHtml + '</div>' +
            '<button type="button" class="ctrl-btn" data-delete-custom="1">Remove</button>' +
          '</div>' +
          '<div>' +
            '<h3 class="insp-title">' + escapeHtml(it.title) + '</h3>' +
            '<p class="insp-page-label">' + escapeHtml(it.page_label || it.url) + '</p>' +
          '</div>' +
          '<div class="curation-controls">' +
            '<div class="vote-row">' +
              '<button type="button" class="vote-btn" data-vote-action="adopt">Adopt</button>' +
              '<button type="button" class="vote-btn" data-vote-action="borrow">Borrow</button>' +
              '<button type="button" class="vote-btn" data-vote-action="reject">Reject</button>' +
              '<a class="live-ext-link" href="' + escapeAttr(it.url) + '" target="_blank" rel="noopener noreferrer">Open Live Page &nearr;</a>' +
            '</div>' +
            '<div class="note-row">' +
              '<textarea class="note-input" rows="1" data-note-input placeholder="Add your note on what to borrow... (Ctrl+Enter to save)" aria-label="Note for ' + escapeAttr(it.title) + '"></textarea>' +
              '<button type="button" class="ctrl-btn" data-note-save>Save</button>' +
            '</div>' +
          '</div>' +
        '</div>';

      container.appendChild(art);
      wireCard(art);
    });
  }

  function renderInspirationCards() {
    renderCustomCards();
    var cards = Array.prototype.slice.call(document.querySelectorAll(".insp-card[data-item-id]"));
    if (!cards.length) return;

    var counts = { all: 0, adopt: 0, borrow: 0, reject: 0, unreviewed: 0, overlap: 0 };

    cards.forEach(function (card) {
      wireCard(card);
      var id = card.getAttribute("data-item-id");
      var sel = getSelection(id);
      var isOverlap = card.getAttribute("data-overlap") === "1";

      counts.all += 1;
      counts[sel.status] = (counts[sel.status] || 0) + 1;
      if (isOverlap) counts.overlap += 1;

      card.setAttribute("data-vote", sel.status);

      card.querySelectorAll("[data-vote-action]").forEach(function (btn) {
        var active = btn.getAttribute("data-vote-action") === sel.status;
        btn.classList.toggle("is-selected", active);
        btn.setAttribute("aria-pressed", String(active));
      });

      card.querySelectorAll("[data-tag-chip]").forEach(function (chip) {
        var active = sel.tags.indexOf(chip.getAttribute("data-tag-chip")) >= 0;
        chip.classList.toggle("is-selected", active);
        chip.setAttribute("aria-pressed", String(active));
      });

      var noteInput = card.querySelector("[data-note-input]");
      if (noteInput && document.activeElement !== noteInput) {
        noteInput.value = sel.note;
        autoResize(noteInput);
      }

      var show = true;
      if (activeFilter === "overlap") {
        show = isOverlap;
      } else if (activeFilter !== "all") {
        show = sel.status === activeFilter;
      }
      card.hidden = !show;
    });

    document.querySelectorAll("[data-filter-count]").forEach(function (el) {
      var k = el.getAttribute("data-filter-count");
      if (typeof counts[k] === "number") el.textContent = String(counts[k]);
    });
  }

  /* ------------------------------------------------------------------------
     Hub Mockup Feedback & Global Counters (index.html)
     ------------------------------------------------------------------------ */
  function renderHubSummaries() {
    var allSel = state.selections || {};
    var adoptCount = 0;
    var borrowCount = 0;
    var rejectCount = 0;
    Object.keys(allSel).forEach(function (k) {
      var s = allSel[k] && allSel[k].status;
      if (s === "adopt") adoptCount++;
      else if (s === "borrow") borrowCount++;
      else if (s === "reject") rejectCount++;
    });

    var elAdopt = document.getElementById("hub-adopt-count");
    var elBorrow = document.getElementById("hub-borrow-count");
    var elCustom = document.getElementById("hub-custom-count");
    if (elAdopt) elAdopt.textContent = String(adoptCount);
    if (elBorrow) elBorrow.textContent = String(borrowCount);
    if (elCustom) elCustom.textContent = String(state.custom_items.length);

    document.querySelectorAll("[data-mockup-id]").forEach(function (block) {
      var mid = block.getAttribute("data-mockup-id");
      var fb = state.mockup_feedback[mid] || { status: "unreviewed", note: "" };

      if (block.dataset.wiredMockup !== "1") {
        block.dataset.wiredMockup = "1";
        block.querySelectorAll("[data-mockup-action]").forEach(function (btn) {
          btn.addEventListener("click", function () {
            var cur = state.mockup_feedback[mid] || { status: "unreviewed", note: "" };
            var clicked = btn.getAttribute("data-mockup-action");
            var next = cur.status === clicked ? "unreviewed" : clicked;
            postAction({
              action: "set_mockup_feedback",
              id: mid,
              status: next,
              note: cur.note || ""
            }, "Mockup status saved to NAS");
          });
        });

        var inp = block.querySelector("[data-mockup-note]");
        var saveBtn = block.querySelector("[data-mockup-save]");
        function commitMockupNote() {
          if (!inp) return;
          var cur = state.mockup_feedback[mid] || { status: "unreviewed", note: "" };
          var val = inp.value.trim();
          if (val === (cur.note || "")) return;
          postAction({
            action: "set_mockup_feedback",
            id: mid,
            status: cur.status || "unreviewed",
            note: val
          }, "Mockup note saved to NAS");
        }
        if (inp) {
          inp.addEventListener("input", function () { autoResize(inp); });
          inp.addEventListener("blur", commitMockupNote);
          inp.addEventListener("keydown", function (ev) {
            if (ev.key === "Enter" && (ev.ctrlKey || ev.metaKey)) { ev.preventDefault(); commitMockupNote(); }
          });
          autoResize(inp);
        }
        if (saveBtn) saveBtn.addEventListener("click", commitMockupNote);
      }

      block.querySelectorAll("[data-mockup-action]").forEach(function (btn) {
        var active = btn.getAttribute("data-mockup-action") === fb.status;
        btn.classList.toggle("is-selected", active);
        btn.setAttribute("aria-pressed", String(active));
      });
      var inp = block.querySelector("[data-mockup-note]");
      if (inp && document.activeElement !== inp) {
        inp.value = fb.note || "";
        autoResize(inp);
      }
    });
  }

  /* ------------------------------------------------------------------------
     Filter Buttons, Add Form, Export Markdown & Lightbox
     ------------------------------------------------------------------------ */
  function initToolbar() {
    document.querySelectorAll("[data-filter-btn]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        activeFilter = btn.getAttribute("data-filter-btn") || "all";
        document.querySelectorAll("[data-filter-btn]").forEach(function (b) {
          var on = b === btn;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-pressed", String(on));
        });
        renderInspirationCards();
      });
    });

    var addForm = document.getElementById("add-inspiration-form");
    if (addForm) {
      addForm.addEventListener("submit", function (ev) {
        ev.preventDefault();
        var title = (document.getElementById("add-title").value || "").trim();
        var url = (document.getElementById("add-url").value || "").trim();
        var pageLabel = (document.getElementById("add-page-label").value || "").trim();
        var board = (document.getElementById("add-board").value || "both").trim();
        var note = (document.getElementById("add-note").value || "").trim();
        if (!title || !url) {
          showToast("Title and URL are required");
          return;
        }
        postAction({
          action: "add_item",
          title: title,
          url: url,
          page_label: pageLabel,
          board: board,
          note: note,
          tags: []
        }, "Added & saved to NAS").then(function (ok) {
          if (ok) addForm.reset();
        });
      });
    }

    var copyBtn = document.getElementById("copy-summary-btn");
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        var lines = ["# samilab Stage 2 — Curation Picks", ""];
        var sel = state.selections || {};
        var keys = Object.keys(sel);
        if (!keys.length) {
          lines.push("No inspirations voted yet.");
        } else {
          ["adopt", "borrow", "reject"].forEach(function (st) {
            var group = keys.filter(function (k) { return sel[k] && sel[k].status === st; });
            if (group.length) {
              lines.push("## " + st.toUpperCase() + " (" + group.length + ")");
              group.forEach(function (k) {
                var r = sel[k];
                var tagStr = r.tags && r.tags.length ? " [" + r.tags.join(", ") + "]" : "";
                var noteStr = r.note ? " — " + r.note : "";
                lines.push("- `" + k + "`" + tagStr + noteStr);
              });
              lines.push("");
            }
          });
        }
        var md = lines.join("\n");
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(md).then(function () {
            showToast("Markdown summary copied to clipboard");
          }).catch(function () {
            showToast("Saved on NAS at design/data/curation-state.json");
          });
        } else {
          showToast("Saved on NAS at design/data/curation-state.json");
        }
      });
    }

    var exportBtn = document.getElementById("export-json-btn");
    if (exportBtn) {
      exportBtn.addEventListener("click", function () {
        var blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
        var a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "samilab-curation-selections.json";
        a.click();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
        showToast("Exported JSON snapshot");
      });
    }
  }

  function initObservatorySwitcher() {
    var btns = document.querySelectorAll("[data-obs-switch]");
    if (!btns.length) return;
    var imgLight = document.getElementById("hub-obs-light");
    var imgDark = document.getElementById("hub-obs-dark");
    var trigger = document.getElementById("hub-obs-zoom");
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        var mode = b.getAttribute("data-obs-switch");
        btns.forEach(function (x) {
          var on = x === b;
          x.classList.toggle("is-active", on);
          x.setAttribute("aria-pressed", String(on));
        });
        if (imgLight) imgLight.hidden = mode !== "light";
        if (imgDark) imgDark.hidden = mode !== "dark";
        if (trigger) {
          trigger.setAttribute(
            "data-lb-src",
            mode === "dark" ? "./brand-book/assets/mockup-observatory-dark.png" : "./brand-book/assets/mockup-observatory-light.png"
          );
          trigger.setAttribute(
            "data-lb-title",
            mode === "dark" ? "Observatory / Layer 0 (Anti-Halation Dark)" : "Observatory / Layer 0 (Low-Glare Light)"
          );
        }
      });
    });
  }

  function initLightbox() {
    var dlg = document.getElementById("s2-lightbox");
    if (!dlg) return;
    var lbImg = document.getElementById("lb-img");
    var lbTitle = document.getElementById("lb-title");
    var lbMeta = document.getElementById("lb-meta");
    var lbCaption = document.getElementById("lb-caption");
    var lbClose = document.getElementById("lb-close");
    var lastFocus = null;

    document.addEventListener("click", function (ev) {
      var btn = ev.target.closest("[data-lb-src]");
      if (!btn) return;
      lastFocus = btn;
      var stage = dlg.querySelector(".lb-stage");
      if (stage) {
        stage.classList.toggle("is-tall", btn.getAttribute("data-lb-tall") === "1");
        stage.scrollTop = 0;
      }
      lbImg.src = btn.getAttribute("data-lb-src") || "";
      lbImg.alt = btn.getAttribute("data-lb-title") || "Preview";
      lbTitle.textContent = btn.getAttribute("data-lb-title") || "Preview";
      lbMeta.textContent = btn.getAttribute("data-lb-meta") || "";
      lbCaption.textContent = btn.getAttribute("data-lb-caption") || "";
      if (typeof dlg.showModal === "function") dlg.showModal();
      else dlg.setAttribute("open", "open");
    });

    if (lbClose) {
      lbClose.addEventListener("click", function () {
        if (typeof dlg.close === "function") dlg.close();
        else dlg.removeAttribute("open");
      });
    }

    dlg.addEventListener("close", function () {
      if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
    });

    dlg.addEventListener("click", function (ev) {
      if (ev.target === dlg && typeof dlg.close === "function") dlg.close();
    });
  }

  function escapeHtml(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function escapeAttr(s) {
    return escapeHtml(s).replace(/'/g, "&#39;");
  }

  /* ------------------------------------------------------------------------
     Live Browser Tab Favicon & Header Emblem Tester
     ------------------------------------------------------------------------ */
  var activeFaviconCfg = null;

  function setBrowserFaviconHref(href) {
    if (!href) return;
    document.querySelectorAll('link[rel~="icon"]').forEach(function (el) {
      el.parentNode.removeChild(el);
    });
    var sep = href.indexOf("?") >= 0 ? "&" : "?";
    var link = document.createElement("link");
    link.rel = "icon";
    link.type = "image/png";
    link.href = href + sep + "v=" + Date.now();
    document.head.appendChild(link);
  }

  function applyFaviconConfig(cfg, announce) {
    activeFaviconCfg = cfg;
    var favHref = cfg.favDark || cfg.favLight;
    setBrowserFaviconHref(favHref);

    var lightEmblem = document.querySelector(".s2-brand-emblem-light");
    var darkEmblem = document.querySelector(".s2-brand-emblem-dark");
    if (lightEmblem && cfg.emblemLight) lightEmblem.src = cfg.emblemLight;
    if (darkEmblem && cfg.emblemDark) darkEmblem.src = cfg.emblemDark;

    document.querySelectorAll("[data-favicon-test-id]").forEach(function (btn) {
      var on = btn.getAttribute("data-favicon-test-id") === cfg.id;
      btn.classList.toggle("ctrl-btn-primary", on);
      btn.setAttribute("aria-pressed", String(on));
      btn.textContent = on ? "Active in Top Bar" : "Preview in Top Bar";
    });

    try { localStorage.setItem(FAVICON_KEY, JSON.stringify(cfg)); } catch (e) {}
    if (announce) showToast("Tab favicon & header set to: " + cfg.label);
  }

  function syncFaviconToTheme() {
    if (activeFaviconCfg) {
      applyFaviconConfig(activeFaviconCfg, false);
    }
  }

  function initFaviconTester() {
    document.querySelectorAll("[data-favicon-test-id]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        applyFaviconConfig({
          id: btn.getAttribute("data-favicon-test-id"),
          label: btn.getAttribute("data-favicon-label") || "Logo",
          favLight: btn.getAttribute("data-fav-light"),
          favDark: btn.getAttribute("data-fav-dark"),
          emblemLight: btn.getAttribute("data-emblem-light"),
          emblemDark: btn.getAttribute("data-emblem-dark")
        }, true);
      });
    });

    try {
      var saved = localStorage.getItem(FAVICON_KEY);
      if (saved) {
        var parsed = JSON.parse(saved);
        if (parsed && parsed.id) {
          applyFaviconConfig(parsed, false);
        }
      }
    } catch (e) {}
  }

  /* ------------------------------------------------------------------------
     Interactive Logo Progression Swapper (Locked-Position Flipbook)
     ------------------------------------------------------------------------ */
  function initLogoSwapper() {
    var root = document.getElementById("logo-swapper");
    if (!root) return;

    var steps = [
      {
        id: "orig-v1",
        short: "01 · Original V1",
        title: "01 / 07 — Original V1 (Equal Weight Baseline)",
        desc: "Baseline silhouette: equal ink weight across the S, dense upper-right graph mesh, and lower DNA rungs.",
        favL: "./assets/logos/samilab-favicon-hd-dark-64.png",
        favD: "./assets/logos/samilab-favicon-hd-dark-64.png",
        lgL: "./assets/logos/samilab-emblem-light-128.png",
        lgD: "./assets/logos/samilab-emblem-dark-128.png"
      },
      {
        id: "v1-contrast",
        short: "02 · Var 1 Contrast",
        title: "02 / 07 — Variation 1: Contrast & Weight Hierarchy",
        desc: "Bold deep teal S leaps forward while thinner muted neural constellations & DNA rungs recede; Dark version achieves the 'starlight' constellation look.",
        favL: "./assets/logos/samilab-v1-contrast-dark-32.png",
        favD: "./assets/logos/samilab-v1-contrast-dark-32.png",
        lgL: "./assets/logos/samilab-v1-contrast-light-256.png",
        lgD: "./assets/logos/samilab-v1-contrast-dark-256.png"
      },
      {
        id: "v1-chromatic",
        short: "03 · Var 2 Chromatic",
        title: "03 / 07 — Variation 2: Two-Tone Chromatic Hero S",
        desc: "Science Navy -> Deep Teal gradient on the exact V1 double-helix S spine with quieter slate neural constellations.",
        favL: "./assets/logos/samilab-v1-chromatic-dark-32.png",
        favD: "./assets/logos/samilab-v1-chromatic-dark-32.png",
        lgL: "./assets/logos/samilab-v1-chromatic-light-256.png",
        lgD: "./assets/logos/samilab-v1-chromatic-dark-256.png"
      },
      {
        id: "v1-breathing",
        short: "04 · Var 3 Breathing",
        title: "04 / 07 — Variation 3: Sculpted Breathing S",
        desc: "Tapered calligraphic S with a subtle hairline breathing gap separating the upper-right neural constellation.",
        favL: "./assets/logos/samilab-v1-breathing-dark-32.png",
        favD: "./assets/logos/samilab-v1-breathing-dark-32.png",
        lgL: "./assets/logos/samilab-v1-breathing-light-256.png",
        lgD: "./assets/logos/samilab-v1-breathing-dark-256.png"
      },
      {
        id: "v1-light-jewel",
        short: "05 · Light A Jewel",
        title: "05 / 07 — Light A: Crisp Jewel Teal S (Dark Locked = Var 1)",
        desc: "Lifts Light S from near-black into vibrant jewel Deep Teal (L=24%) with crisper slate-teal constellations on #C2CBC8.",
        favL: "./assets/logos/samilab-v1-contrast-dark-32.png",
        favD: "./assets/logos/samilab-v1-contrast-dark-32.png",
        tabD: "./assets/logos/samilab-v1-contrast-dark-32.png",
        lgL: "./assets/logos/samilab-v1-light-jewel-256.png",
        lgD: "./assets/logos/samilab-v1-contrast-dark-256.png"
      },
      {
        id: "v1-light-vivid",
        short: "06 · Light B Vivid",
        title: "06 / 07 — Light B: Vivid Blue -> Teal S (Dark Locked = Var 1)",
        desc: "Mirrors Dark Var 1's Sapphire-Blue -> Emerald-Teal gradient onto Light mode for brighter chromatic life on #C2CBC8.",
        favL: "./assets/logos/samilab-v1-contrast-dark-32.png",
        favD: "./assets/logos/samilab-v1-contrast-dark-32.png",
        tabD: "./assets/logos/samilab-v1-contrast-dark-32.png",
        lgL: "./assets/logos/samilab-v1-light-vivid-256.png",
        lgD: "./assets/logos/samilab-v1-contrast-dark-256.png"
      },
      {
        id: "v1-light-stars",
        short: "07 · Light C Starlight",
        title: "07 / 07 — Light C: Jewel S + Frosted Starlight (Dark Locked = Var 1)",
        desc: "Recreates the 'starlight constellation' magic on Light eucalyptus: deep jewel S + glowing frosted mist stars (#EDF4F2).",
        favL: "./assets/logos/samilab-v1-contrast-dark-32.png",
        favD: "./assets/logos/samilab-v1-contrast-dark-32.png",
        tabD: "./assets/logos/samilab-v1-contrast-dark-32.png",
        lgL: "./assets/logos/samilab-v1-light-stars-256.png",
        lgD: "./assets/logos/samilab-v1-contrast-dark-256.png"
      }
    ];

    var idx = 1;
    var syncChk = document.getElementById("swapper-sync-tab");
    var counter = document.getElementById("swapper-counter");
    var titleEl = document.getElementById("swapper-title");
    var descEl = document.getElementById("swapper-desc");
    var pillsWrap = document.getElementById("swapper-pills");

    function renderStep(nextIdx, fromUser) {
      idx = (nextIdx + steps.length) % steps.length;
      var st = steps[idx];
      if (counter) counter.textContent = (idx + 1) + " / " + steps.length;
      if (titleEl) titleEl.textContent = st.title;
      if (descEl) descEl.textContent = st.desc;

      ["swap-l-16", "swap-l-36", "swap-l-96", "swap-l-140"].forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.src = id === "swap-l-16" ? st.favL : st.lgL;
      });
      ["swap-d-16", "swap-d-36", "swap-d-96", "swap-d-140"].forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.src = id === "swap-d-16" ? (st.tabD || st.favD) : st.lgD;
      });

      if (pillsWrap) {
        pillsWrap.querySelectorAll(".swapper-pill").forEach(function (b, bi) {
          var on = bi === idx;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-pressed", String(on));
        });
      }

      if (fromUser && syncChk && syncChk.checked) {
        applyFaviconConfig({
          id: st.id,
          label: st.short,
          favLight: st.favL,
          favDark: st.favD,
          emblemLight: st.lgL,
          emblemDark: st.lgD
        }, true);
      }
    }

    if (pillsWrap) {
      pillsWrap.innerHTML = "";
      steps.forEach(function (st, bi) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "swapper-pill";
        b.textContent = st.short;
        b.addEventListener("click", function () { renderStep(bi, true); });
        pillsWrap.appendChild(b);
      });
    }

    var prevBtn = document.getElementById("swapper-prev");
    var nextBtn = document.getElementById("swapper-next");
    if (prevBtn) prevBtn.addEventListener("click", function () { renderStep(idx - 1, true); });
    if (nextBtn) nextBtn.addEventListener("click", function () { renderStep(idx + 1, true); });

    root.addEventListener("keydown", function (ev) {
      if (ev.key === "ArrowLeft") { ev.preventDefault(); renderStep(idx - 1, true); }
      else if (ev.key === "ArrowRight") { ev.preventDefault(); renderStep(idx + 1, true); }
    });

    renderStep(1, false);
  }

  function renderAll() {
    renderInspirationCards();
    renderHubSummaries();
  }

  document.addEventListener("DOMContentLoaded", function () {
    initDisplayControls();
    initFaviconTester();
    initLogoSwapper();
    initToolbar();
    initObservatorySwitcher();
    initLightbox();
    fetchState();
  });
})();
