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

  // Close the menu after choosing a link (needed for links to the same page)
  if (nav) {
    nav.addEventListener('click', function (e) {
      if (!e.target.closest('a')) return;
      nav.querySelectorAll('.nav-dropdown[open]').forEach(function (d) { d.removeAttribute('open'); });
      if (toggle && nav.classList.contains('is-open')) toggle.click();
    });
  }

  // Close open menus when clicking elsewhere
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.nav-dropdown[open], .reading[open]').forEach(function (d) {
      if (!d.contains(e.target)) d.removeAttribute('open');
    });
  });

  // Contact form: sends to Mel's inbox through FormSubmit (formsubmit.co).
  // The first message can trigger a one-off activation email that Mel must confirm.
  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('form-status');

  // Keep a draft so nothing is lost if the visitor gets distracted
  var DRAFT = 'mel-contact-draft';
  function saveDraft() {
    var d = {};
    form.querySelectorAll('input:not([name=_honey]), textarea').forEach(function (el) {
      if (el.type === 'checkbox' || el.type === 'radio') { if (el.checked) d[el.name + '=' + el.value] = true; }
      else d[el.name] = el.value;
    });
    try { localStorage.setItem(DRAFT, JSON.stringify(d)); } catch (e) {}
  }
  try {
    var saved = JSON.parse(localStorage.getItem(DRAFT) || 'null');
    if (saved) form.querySelectorAll('input:not([name=_honey]), textarea').forEach(function (el) {
      if (el.type === 'checkbox' || el.type === 'radio') el.checked = !!saved[el.name + '=' + el.value] || (el.type === 'radio' && el.checked && !Object.keys(saved).some(function (k) { return k.indexOf(el.name + '=') === 0; }));
      else if (saved[el.name] != null) el.value = saved[el.name];
    });
  } catch (e) {}
  form.addEventListener('input', saveDraft);
  form.addEventListener('change', saveDraft);
  function clearDraft() { try { localStorage.removeItem(DRAFT); } catch (e) {} }

  // The result box is big, and is moved into view, so nobody has to wonder whether it worked
  function showResult(kind, title, lines, retry) {
    status.textContent = '';
    status.className = 'form-result form-result--' + kind;
    var h = document.createElement('h2');
    h.textContent = title;
    status.append(h);
    lines.forEach(function (parts) {
      var p = document.createElement('p');
      [].concat(parts).forEach(function (x) { p.append(x); });
      status.append(p);
    });
    if (retry) {
      var again = document.createElement('button');
      again.type = 'button';
      again.className = 'btn btn--outline';
      again.textContent = 'Send another message';
      again.addEventListener('click', function () {
        form.classList.remove('is-sent');
        status.className = 'form-note';
        status.textContent = '';
        form.querySelector('[name=name]').focus();
      });
      status.append(again);
    }
    status.tabIndex = -1;
    status.focus({ preventScroll: true });
    status.scrollIntoView({ block: 'center' });
  }
  function emailLink() {
    var a = document.createElement('a');
    a.href = 'mailto:' + form.dataset.email;
    a.textContent = form.dataset.email;
    return a;
  }
  function showFailed() {
    showResult('bad', 'Sorry, your message didn\u2019t send', [['Please email me instead at ', emailLink(), '.'], 'What you typed is still here, so you can copy it.']);
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = new FormData(form);
    if (data.get('_honey')) { showFailed(); return; } // spam trap: say so, in case a browser filled it in by mistake
    var payload = {
      name: data.get('name'),
      email: data.get('email'),
      help_with: data.getAll('help').join(', ') || 'Not given',
      session_preferences: data.getAll('prefer').join(', ') || 'Not given',
      message: data.get('message') || '',
      _subject: data.get('_subject'),
      _template: 'table',
      _replyto: data.get('email')
    };
    var btn = form.querySelector('button[type=submit]');
    var label = btn.textContent;
    btn.disabled = true;
    btn.textContent = 'Sending\u2026';
    status.className = 'form-note';
    status.textContent = 'Sending\u2026';
    var stop = new AbortController();
    var timer = setTimeout(function () { stop.abort(); }, 30000);
    fetch(form.dataset.endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(payload),
      signal: stop.signal
    })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        var msg = String((res.j && res.j.message) || '');
        if (/activat/i.test(msg)) {
          showResult('bad', 'This form isn\u2019t switched on yet', [['Your message hasn\u2019t been sent. Please email me instead at ', emailLink(), '.'], 'What you typed is still here, so you can copy it.']);
          return;
        }
        if (!res.ok || String(res.j.success) !== 'true') throw new Error(msg);
        form.reset();
        clearDraft();
        form.classList.add('is-sent');
        showResult('good', 'Message sent', ['Thank you for getting in touch. I\u2019ll reply by email to arrange a time.', 'If you can\u2019t see my reply, please check your junk folder.'], true);
      })
      .catch(showFailed)
      .then(function () { clearTimeout(timer); btn.disabled = false; btn.textContent = label; });
  });
});

// ---------- Interactive feelings wheel (original design for this site) ----------
(function () {
  var host = document.getElementById('wheel');
  if (!host) return;

  var DATA = [
    { name: 'Happy', colour: '#F2C14E', help: 'Notice what helped you feel this way, so you can come back to it.',
      kids: [['Joyful', ['Excited', 'Delighted']], ['Content', ['Satisfied', 'Comfortable']], ['Proud', ['Confident', 'Accomplished']], ['Hopeful', ['Optimistic', 'Inspired']]] },
    { name: 'Calm', colour: '#6DBE9C', help: 'Notice how your body feels right now, so you can find your way back here.',
      kids: [['Safe', ['Secure', 'Protected']], ['Relaxed', ['Peaceful', 'Settled']], ['Connected', ['Accepted', 'Understood']], ['Focused', ['Engaged', 'Absorbed']]] },
    { name: 'Sad', colour: '#7FA7DD', help: 'Be gentle with yourself. Rest, or reach out to someone who feels safe.',
      kids: [['Lonely', ['Isolated', 'Left out']], ['Disappointed', ['Let down', 'Discouraged']], ['Hurt', ['Rejected', 'Unwanted']], ['Low', ['Drained', 'Empty']]] },
    { name: 'Scared', colour: '#B096D8', help: 'Slow your breathing down. Longer out-breaths tell your body it is safe.',
      kids: [['Anxious', ['Worried', 'On edge']], ['Insecure', ['Not good enough', 'Unsure']], ['Embarrassed', ['Ashamed', 'Exposed']], ['Panicked', ['Frantic', 'Trapped']]] },
    { name: 'Angry', colour: '#EE8A6A', help: 'Move it out of your body first: walk, stamp, squeeze a cushion. Then name what feels unfair.',
      kids: [['Frustrated', ['Stuck', 'Irritated']], ['Resentful', ['Bitter', 'Treated unfairly']], ['Annoyed', ['Impatient', 'Wound up']], ['Furious', ['Enraged', 'Explosive']]] },
    { name: 'Overwhelmed', colour: '#E99AB8', help: 'Reduce the input: somewhere quieter, fewer demands, one small thing at a time.',
      kids: [['Overloaded', ['Too much', 'Scattered']], ['Shut down', ['Numb', 'Frozen']], ['Exhausted', ['Burnt out', 'Depleted']], ['Overstimulated', ['Noisy inside', 'Prickly']]] }
  ];

  var NS = 'http://www.w3.org/2000/svg';
  var R0 = 92, R1 = 190, R2 = 296;
  function el(tag, attrs) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); return e; }
  function pt(r, deg) { var a = (deg - 90) * Math.PI / 180; return [r * Math.cos(a), r * Math.sin(a)]; }
  function arc(r1, r2, a1, a2) {
    var p1 = pt(r2, a1), p2 = pt(r2, a2), p3 = pt(r1, a2), p4 = pt(r1, a1), big = a2 - a1 > 180 ? 1 : 0;
    if (r1 === 0) return 'M0,0 L' + p1 + ' A' + r2 + ',' + r2 + ' 0 ' + big + ' 1 ' + p2 + ' Z';
    return 'M' + p1 + ' A' + r2 + ',' + r2 + ' 0 ' + big + ' 1 ' + p2 + ' L' + p3 + ' A' + r1 + ',' + r1 + ' 0 ' + big + ' 0 ' + p4 + ' Z';
  }
  function tint(hex, amt) {
    var n = parseInt(hex.slice(1), 16), r = n >> 16, g = (n >> 8) & 255, b = n & 255;
    r = Math.round(r + (255 - r) * amt); g = Math.round(g + (255 - g) * amt); b = Math.round(b + (255 - b) * amt);
    return 'rgb(' + r + ',' + g + ',' + b + ')';
  }
  var SMALL = window.matchMedia('(max-width: 700px)').matches;
  function fit(text, size, room) {
    var want = SMALL ? size * 1.3 : size;
    var max = room / (text.length * 0.56);
    return Math.max(8, Math.min(want, max)).toFixed(1);
  }
  function label(text, r, mid, size, weight) {
    if (r >= R0) size = fit(text, size, r > R1 ? (R2 - R1 - 10) : (R1 - R0 - 10));
    else if (SMALL) size = (size * 1.15).toFixed(1);
    var t = el('text', { 'font-size': size, 'font-weight': weight || 700, fill: '#17322D', 'text-anchor': 'middle', 'dominant-baseline': 'central', 'pointer-events': 'none' });
    if (r < R0) {
      var p = pt(r, mid); t.setAttribute('x', p[0]); t.setAttribute('y', p[1]);
      if (text === 'Overwhelmed') {
        [['Over-', -0.6], ['whelmed', 1.2]].forEach(function (bit, i) {
          var ts = el('tspan', { x: p[0], dy: (i === 0 ? -0.55 : 1.15) + 'em' }); ts.textContent = bit[0]; t.appendChild(ts);
        });
        t.setAttribute('aria-hidden', 'true'); t.setAttribute('font-size', 11.5);
        return t;
      }
    }
    else {
      var rot = mid - 90, flip = mid > 180 ? 180 : 0;
      t.setAttribute('transform', 'rotate(' + (rot + flip) + ') translate(' + (flip ? -r : r) + ',0)');
    }
    t.textContent = text;
    return t;
  }

  var svg = el('svg', { viewBox: '-300 -300 600 600', role: 'group', 'aria-label': 'Feelings wheel. Choose a feeling to narrow it down.', class: 'wheel-svg' });
  var segs = [];
  var step = 360 / DATA.length;

  DATA.forEach(function (core, ci) {
    var a1 = ci * step, a2 = a1 + step;
    addSeg(arc(0, R0, a1, a2), core.colour, [ci], core.name, R0 * 0.6, (a1 + a2) / 2, 13);
    var ms = step / core.kids.length;
    core.kids.forEach(function (kid, ki) {
      var b1 = a1 + ki * ms, b2 = b1 + ms;
      addSeg(arc(R0, R1, b1, b2), tint(core.colour, 0.35), [ci, ki], kid[0], (R0 + R1) / 2, (b1 + b2) / 2, kid[0].length > 11 ? 10 : 11.5);
      var os = ms / kid[1].length;
      kid[1].forEach(function (w, wi) {
        var c1 = b1 + wi * os, c2 = c1 + os;
        addSeg(arc(R1, R2, c1, c2), tint(core.colour, 0.62), [ci, ki, wi], w, (R1 + R2) / 2, (c1 + c2) / 2, w.length > 12 ? 9.5 : 11, 600);
      });
    });
  });

  function addSeg(d, fill, path, text, r, mid, size, weight) {
    var g = el('g', { class: 'wheel-seg', tabindex: '0', role: 'button', 'aria-label': text });
    g.appendChild(el('path', { d: d, fill: fill, stroke: '#fff', 'stroke-width': 2 }));
    g.appendChild(label(text, r, mid, size, weight));
    g.addEventListener('click', function () { choose(path); });
    g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(path); } });
    g._path = path;
    segs.push(g);
    svg.appendChild(g);
  }
  host.appendChild(svg);

  var panel = document.getElementById('wheel-panel');

  function names(path) {
    var c = DATA[path[0]], out = [c.name];
    if (path.length > 1) out.push(c.kids[path[1]][0]);
    if (path.length > 2) out.push(c.kids[path[1]][1][path[2]]);
    return out;
  }

  function choose(path) {
    segs.forEach(function (g) {
      var p = g._path, on = p[0] === path[0] && (p.length < 2 || path.length < 2 || p[1] === path[1] || (p.length === 2 && path.length === 1));
      if (path.length === 1) on = p[0] === path[0];
      else on = p[0] === path[0] && (p.length === 1 || p[1] === path[1]);
      g.classList.toggle('dim', !on);
      g.classList.toggle('chosen', p.join() === path.join());
    });
    var n = names(path), word = n[n.length - 1].toLowerCase(), core = DATA[path[0]];
    var next = '';
    if (path.length === 1) next = core.kids.map(function (k, i) { return [k[0], [path[0], i]]; });
    else if (path.length === 2) next = core.kids[path[1]][1].map(function (w, i) { return [w, [path[0], path[1], i]]; });
    panel.innerHTML = '';
    var crumb = document.createElement('p'); crumb.className = 'wheel-crumb'; crumb.textContent = n.join('  ›  ');
    var h = document.createElement('h3'); h.textContent = 'You might be feeling ' + word;
    var say = document.createElement('p'); say.innerHTML = '<strong>Try saying it:</strong> “I feel ' + word.replace(/[<&>]/g, '') + ' because …”';
    var help = document.createElement('p'); help.innerHTML = '<strong>What might help:</strong> '; help.appendChild(document.createTextNode(core.help));
    panel.append(crumb, h, say, help);
    if (next) {
      var q = document.createElement('p'); q.className = 'wheel-q'; q.textContent = path.length === 1 ? 'Can you get more exact? Which fits best?' : 'Closer still?';
      var row = document.createElement('div'); row.className = 'wheel-chips';
      next.forEach(function (x) { var b = document.createElement('button'); b.type = 'button'; b.textContent = x[0]; b.addEventListener('click', function () { choose(x[1]); }); row.appendChild(b); });
      panel.append(q, row);
    }
    var reset = document.createElement('button'); reset.type = 'button'; reset.className = 'wheel-reset'; reset.textContent = 'Start again';
    reset.addEventListener('click', function () { segs.forEach(function (g) { g.classList.remove('dim', 'chosen'); }); startPanel(); });
    panel.appendChild(reset);
  }
  function startPanel() {
    panel.innerHTML = START;
    var row = document.createElement('div'); row.className = 'wheel-chips wheel-cores';
    DATA.forEach(function (c, ci) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = c.name; b.style.background = c.colour; b.style.borderColor = c.colour;
      b.addEventListener('click', function () { choose([ci]); });
      row.appendChild(b);
    });
    panel.appendChild(row);
  }
  var START = panel.innerHTML;
  startPanel();

})();
