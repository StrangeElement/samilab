(function () {
  'use strict';

  var cfg = window.SamiWatchAlerts;
  if (!cfg) return;

  var root = document.getElementById('swa-root');
  var btn = document.getElementById('swa-bell-btn');
  var panel = document.getElementById('swa-panel');
  var badge = document.getElementById('swa-badge');
  var list = document.getElementById('swa-list');
  var markAllBtn = document.getElementById('swa-mark-all');
  if (!root || !btn || !panel || !badge || !list) return;

  var state = cfg.initial || { unread_count: 0, alerts: [] };

  function escapeHtml(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function render() {
    var unread = Number(state.unread_count || 0);
    root.dataset.unread = String(unread);
    root.classList.toggle('swa-has-unread', unread > 0);

    if (unread > 0) {
      badge.textContent = String(unread);
      badge.hidden = false;
      if (markAllBtn) markAllBtn.hidden = false;
    } else {
      badge.hidden = true;
      if (markAllBtn) markAllBtn.hidden = true;
    }

    var alerts = Array.isArray(state.alerts) ? state.alerts : [];
    if (alerts.length === 0) {
      list.innerHTML = '<p class="swa-empty">No high-signal Watch Alerts yet. Quiet days stay silent by design.</p>';
      return;
    }

    list.innerHTML = alerts
      .map(function (item) {
        var unreadClass = item.is_read ? '' : ' is-unread';
        var markBtn = item.is_read
          ? '<span>Read</span>'
          : '<button type="button" class="swa-link-btn" data-mark-id="' + Number(item.id) + '">Mark read</button>';
        return (
          '<article class="swa-item' + unreadClass + '">' +
            '<div class="swa-item-head">' +
              '<a class="swa-item-title" href="' + escapeHtml(item.url) + '">' + escapeHtml(item.title) + '</a>' +
            '</div>' +
            '<p class="swa-item-excerpt">' + escapeHtml(item.excerpt) + '</p>' +
            '<div class="swa-item-meta">' +
              '<span>' + escapeHtml(item.date) + '</span>' +
              markBtn +
            '</div>' +
          '</article>'
        );
      })
      .join('');
  }

  function postMarkRead(body) {
    return fetch(cfg.restBase + '/mark-read', {
      method: 'POST',
      credentials: 'same-origin',
      headers: {
        'Content-Type': 'application/json',
        'X-WP-Nonce': cfg.nonce,
      },
      body: JSON.stringify(body),
    })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        if (data && typeof data.unread_count !== 'undefined') {
          state = data;
          render();
        }
      })
      .catch(function () {});
  }

  function setOpen(open) {
    panel.hidden = !open;
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  btn.addEventListener('click', function () {
    setOpen(panel.hidden);
  });

  if (markAllBtn) {
    markAllBtn.addEventListener('click', function () {
      postMarkRead({ all: true });
    });
  }

  list.addEventListener('click', function (ev) {
    var target = ev.target;
    if (target && target.dataset && target.dataset.markId) {
      postMarkRead({ post_id: Number(target.dataset.markId) });
    }
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && !panel.hidden) {
      setOpen(false);
      btn.focus();
    }
  });

  document.addEventListener('click', function (ev) {
    if (!panel.hidden && !root.contains(ev.target)) {
      setOpen(false);
    }
  });

  render();
})();
