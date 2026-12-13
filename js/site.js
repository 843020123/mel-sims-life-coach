// Mobile menu toggle
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Close' : 'Menu';
    });
  }

  // Reading settings: larger text, spacing, calm colours (remembered on this device)
  var prefs = {};
  try { prefs = JSON.parse(localStorage.getItem('mel-reading') || '{}'); } catch (e) {}
  document.querySelectorAll('[data-pref]').forEach(function (box) {
    var key = box.dataset.pref;
    box.checked = !!prefs[key];
    box.addEventListener('change', function () {
      prefs[key] = box.checked;
      document.documentElement.classList.toggle(key, box.checked);
      try { localStorage.setItem('mel-reading', JSON.stringify(prefs)); } catch (e) {}
    });
  });

  // Close open menus when clicking elsewhere
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.nav-dropdown[open], .reading[open]').forEach(function (d) {
      if (!d.contains(e.target)) d.removeAttribute('open');
    });
  });

  // Contact form: sends to Mel's inbox through FormSubmit (formsubmit.co).
  // The first message triggers a one-off activation email that Mel must confirm.
  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('form-status');

  // Keep a draft so nothing is lost if the visitor gets distracted
  var DRAFT = 'mel-contact-draft';
  function saveDraft() {
    var d = {};
    form.querySelectorAll('input, textarea').forEach(function (el) {
      if (el.type === 'checkbox' || el.type === 'radio') { if (el.checked) d[el.name + '=' + el.value] = true; }
      else d[el.name] = el.value;
    });
    try { localStorage.setItem(DRAFT, JSON.stringify(d)); } catch (e) {}
  }
  try {
    var saved = JSON.parse(localStorage.getItem(DRAFT) || 'null');
    if (saved) form.querySelectorAll('input, textarea').forEach(function (el) {
      if (el.type === 'checkbox' || el.type === 'radio') el.checked = !!saved[el.name + '=' + el.value] || (el.type === 'radio' && el.checked && !Object.keys(saved).some(function (k) { return k.indexOf(el.name + '=') === 0; }));
      else if (saved[el.name] != null) el.value = saved[el.name];
    });
  } catch (e) {}
  form.addEventListener('input', saveDraft);
  form.addEventListener('change', saveDraft);
  function clearDraft() { try { localStorage.removeItem(DRAFT); } catch (e) {} }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = new FormData(form);
    if (data.get('_honey')) return; // spam bot
    var payload = {
      name: data.get('name'),
      email: data.get('email'),
      phone: data.get('phone') || 'Not given',
      best_way_to_reply: data.get('contact_by') || 'Email',
      help_with: data.getAll('help').join(', ') || 'Not given',
      session_preferences: data.getAll('prefer').join(', ') || 'Not given',
      message: data.get('message') || '',
      _subject: data.get('_subject'),
      _template: 'table',
      _replyto: data.get('email')
    };
    var btn = form.querySelector('button[type=submit]');
    btn.disabled = true;
    status.textContent = 'Sending…';
    fetch(form.dataset.endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(payload)
    })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        var msg = String((res.j && res.j.message) || '');
        if (/activat/i.test(msg)) {
          status.textContent = 'Almost there: this form needs a one-off activation. An email has been sent to ' + form.dataset.email + ' from FormSubmit — click the link in it, then send again.';
          return;
        }
        if (!res.ok || String(res.j.success) === 'false') throw new Error(msg);
        form.reset();
        clearDraft();
        status.textContent = 'Thank you — your message has been sent. Mel will be in touch soon.';
      })
      .catch(function () {
        status.innerHTML = '';
        status.append('Sorry, that didn\u2019t send. Please email ');
        var a = document.createElement('a');
        a.href = 'mailto:' + form.dataset.email;
        a.textContent = form.dataset.email;
        status.append(a, ' instead — your message is still saved here so you can copy it.');
      })
      .then(function () { btn.disabled = false; });
  });
});
