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

  // Contact form: sends via Formspree once a form ID is set in contact.html;
  // until then it opens the visitor's email app with the message filled in.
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
    var data = new FormData(form);
    var help = data.getAll('help').join(', ') || 'Not given';
    var prefer = data.getAll('prefer').join(', ') || 'Not given';

    if (form.action.indexOf('YOUR-FORM-ID') !== -1) {
      e.preventDefault();
      var body = 'Name: ' + data.get('name') + '\nEmail: ' + data.get('email') +
        '\nPhone: ' + (data.get('phone') || 'Not given') + '\nBest way to reply: ' + (data.get('contact_by') || 'Email') + '\nHelp with: ' + help + '\nPreferences: ' + prefer + '\n\n' + (data.get('message') || '');
      window.location.href = 'mailto:' + form.dataset.email +
        '?subject=' + encodeURIComponent('Free discovery call request') +
        '&body=' + encodeURIComponent(body);
      status.textContent = 'Your email app should open with your message ready to send. If it doesn\u2019t, email ' + form.dataset.email;
      return;
    }

    e.preventDefault();
    status.textContent = 'Sending…';
    fetch(form.action, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw new Error();
        form.reset();
        clearDraft();
        status.textContent = 'Thank you — Mel will be in touch soon.';
      })
      .catch(function () {
        status.textContent = 'Sorry, that didn’t send. Please email ' + form.dataset.email;
      });
  });
});
