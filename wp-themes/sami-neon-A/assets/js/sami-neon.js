/**
 * Sami Neon A — Minimal progressive enhancement (zero dependencies).
 * Handles Light/Dark theme persistence, ME/CFS reading comfort scale,
 * mobile navigation drawer, citation copy, and active TOC highlighting.
 */
(function () {
  'use strict';

  var root = document.documentElement;

  /* 1. Light / Dark Mode Toggle */
  var themeBtn = document.getElementById('sn-theme-toggle');
  function getActiveTheme() {
    var attr = root.getAttribute('data-theme');
    if (attr === 'dark' || attr === 'light') {
      return attr;
    }
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches
      ? 'dark'
      : 'light';
  }

  function syncThemeButton() {
    if (!themeBtn) {
      return;
    }
    var isDark = getActiveTheme() === 'dark';
    themeBtn.setAttribute('aria-pressed', isDark ? 'true' : 'false');
    themeBtn.textContent = isDark ? 'Pale Mode' : 'Dark Mode';
  }

  if (themeBtn) {
    syncThemeButton();
    themeBtn.addEventListener('click', function () {
      var next = getActiveTheme() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try {
        localStorage.setItem('sami-neon-theme', next);
      } catch (e) {}
      syncThemeButton();
    });
  }

  /* 2. Reading Comfort Text Scale (A / A+) */
  var scaleBtn = document.getElementById('sn-scale-toggle');
  function syncScaleButton() {
    if (!scaleBtn) {
      return;
    }
    var isLarge = root.getAttribute('data-scale') === 'large';
    scaleBtn.setAttribute('aria-pressed', isLarge ? 'true' : 'false');
    scaleBtn.textContent = isLarge ? 'Text: A+' : 'Text: A';
  }

  if (scaleBtn) {
    syncScaleButton();
    scaleBtn.addEventListener('click', function () {
      var isLarge = root.getAttribute('data-scale') === 'large';
      if (isLarge) {
        root.removeAttribute('data-scale');
        try {
          localStorage.setItem('sami-neon-scale', 'normal');
        } catch (e) {}
      } else {
        root.setAttribute('data-scale', 'large');
        try {
          localStorage.setItem('sami-neon-scale', 'large');
        } catch (e) {}
      }
      syncScaleButton();
    });
  }

  /* 3. Accessible Mobile Navigation Toggle */
  var menuBtn = document.getElementById('sn-menu-toggle');
  var navWrap = document.getElementById('sn-nav-wrap');
  if (menuBtn && navWrap) {
    menuBtn.addEventListener('click', function () {
      var open = navWrap.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });

    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && navWrap.classList.contains('is-open')) {
        navWrap.classList.remove('is-open');
        menuBtn.setAttribute('aria-expanded', 'false');
        menuBtn.focus();
      }
    });
  }

  /* 4. Copy Citation / Permalink Button */
  var copyBtn = document.getElementById('sn-copy-citation');
  if (copyBtn && navigator.clipboard) {
    copyBtn.addEventListener('click', function () {
      var text = copyBtn.getAttribute('data-citation') || window.location.href;
      var original = copyBtn.textContent;
      navigator.clipboard.writeText(text).then(function () {
        copyBtn.textContent = 'Citation Copied';
        setTimeout(function () {
          copyBtn.textContent = original;
        }, 2000);
      }).catch(function () {});
    });
  }

  /* 5. Lightweight Active Heading Observer for Sticky TOC */
  var tocLinks = document.querySelectorAll('.sn-toc-list a[href^="#"]');
  if (tocLinks.length > 0 && 'IntersectionObserver' in window) {
    var linkById = {};
    var headings = [];
    tocLinks.forEach(function (link) {
      var id = link.getAttribute('href').slice(1);
      var el = document.getElementById(id);
      if (el) {
        linkById[id] = link;
        headings.push(el);
      }
    });

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            tocLinks.forEach(function (l) {
              l.classList.remove('is-active');
            });
            var active = linkById[entry.target.id];
            if (active) {
              active.classList.add('is-active');
            }
          }
        });
      },
      { rootMargin: '-15% 0px -70% 0px', threshold: 0 }
    );

    headings.forEach(function (h) {
      observer.observe(h);
    });
  }
})();
