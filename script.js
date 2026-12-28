// ── Mobile menu toggle ──
const hamburger = document.getElementById('hamburger');
const navLinks = document.getElementById('navLinks');
if (hamburger && navLinks) {
  hamburger.addEventListener('click', () => {
    const open = navLinks.classList.toggle('open');
    hamburger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  navLinks.querySelectorAll('.nav-link, .nav-sublink').forEach(link => {
    link.addEventListener('click', () => {
      navLinks.classList.remove('open');
      hamburger.setAttribute('aria-expanded', 'false');
    });
  });
}

// ── Scroll reveal ──
const reveals = document.querySelectorAll('.reveal');
if (reveals.length) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e, i) => {
      if (e.isIntersecting) {
        setTimeout(() => e.target.classList.add('visible'), i * 70);
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.12 });
  reveals.forEach(r => io.observe(r));
}

// ── Formspree AJAX submit (only on pages with the form) ──
const contactForm = document.getElementById('contactForm');
if (contactForm) {
  const isEN = (document.documentElement.lang || 'el').toLowerCase().indexOf('en') === 0;
  const T = isEN ? {
    need: 'Please enter at least your name and phone number.',
    sending: 'Sending…',
    error: 'Something went wrong. Please try again or email us at estia.cohousing@gmail.com',
    conn: 'Connection problem. Please try again.'
  } : {
    need: 'Παρακαλώ συμπλήρωσε τουλάχιστον το όνομα και το τηλέφωνό σου.',
    sending: 'Αποστολή…',
    error: 'Κάτι πήγε στραβά. Δοκίμασε ξανά ή γράψε μας στο estia.cohousing@gmail.com',
    conn: 'Πρόβλημα σύνδεσης. Δοκίμασε ξανά.'
  };
  contactForm.addEventListener('submit', async function (e) {
    e.preventDefault();
    const name = (document.getElementById('name') || {}).value?.trim();
    const phone = (document.getElementById('phone') || {}).value?.trim();
    if (!name || !phone) {
      alert(T.need);
      return;
    }
    const btn = this.querySelector('.submit-btn, button[type=submit]');
    const original = btn.textContent;
    btn.textContent = T.sending;
    btn.disabled = true;
    try {
      const res = await fetch(this.action, { method: 'POST', body: new FormData(this), headers: { 'Accept': 'application/json' } });
      if (res.ok) {
        this.style.display = 'none';
        const ok = document.getElementById('successMsg');
        if (ok) ok.style.display = 'block';
      } else {
        btn.textContent = original; btn.disabled = false;
        alert(T.error);
      }
    } catch (err) {
      btn.textContent = original; btn.disabled = false;
      alert(T.conn);
    }
  });
}

// ── Vision heading: word-by-word reveal + accent colour fill ──
(function () {
  const h = document.querySelector('.vis-head');
  if (!h) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const build = [];
  h.childNodes.forEach(node => {
    if (node.nodeType === 3) {
      node.textContent.split(/(\s+)/).forEach(tok => {
        if (!tok) return;
        if (!tok.trim()) { build.push(document.createTextNode(tok)); return; }
        const s = document.createElement('span'); s.className = 'vw'; s.textContent = tok; build.push(s);
      });
    } else if (node.nodeName === 'EM') {
      const em = document.createElement('em');
      node.textContent.split(/(\s+)/).forEach(tok => {
        if (!tok) return;
        if (!tok.trim()) { em.appendChild(document.createTextNode(tok)); return; }
        const s = document.createElement('span'); s.className = 'vw acc'; s.textContent = tok; em.appendChild(s);
      });
      build.push(em);
    } else {
      build.push(node.cloneNode(true));
    }
  });
  h.innerHTML = ''; build.forEach(n => h.appendChild(n));
  const words = h.querySelectorAll('.vw');
  let visShown = false;
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.intersectionRatio >= 0.4 && !visShown) {
        visShown = true;
        words.forEach((w, i) => setTimeout(() => w.classList.add('in'), i * 80));
        setTimeout(() => h.classList.add('filled'), words.length * 80 + 200);
      } else if (e.intersectionRatio === 0 && visShown) {
        visShown = false;
        words.forEach(w => w.classList.remove('in'));
        h.classList.remove('filled');
      }
    });
  }, { threshold: [0, 0.4] });
  io.observe(h);
})();

// ── Stat count-up ──
(function () {
  const nums = document.querySelectorAll('.stat-num');
  if (!nums.length) return;
  const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ease = t => 1 - Math.pow(1 - t, 3);
  function run(el) {
    if (reduce || document.documentElement.classList.contains('a11y-nomotion')) return;
    if (el.__full === undefined) el.__full = el.innerHTML;   // capture the real final ONCE
    const html = el.__full;
    const plain = html.replace(/<[^>]*>/g, '');
    if (/\d\s*[–-]\s*\d/.test(plain)) { el.innerHTML = html; return; }   // ranges (e.g. 8–12) don't count up
    const m = plain.match(/\d[\d.]*/);
    if (!m) return;
    const target = parseInt(m[0].replace(/\./g, ''), 10);
    if (isNaN(target)) return;
    const suffix = html.replace(/^\s*[\d.]+/, '');
    if (el.__raf) cancelAnimationFrame(el.__raf);            // stop any in-flight count
    const dur = 1400, t0 = performance.now();
    function step(now) {
      const p = Math.min((now - t0) / dur, 1);
      el.innerHTML = Math.round(target * ease(p)) + suffix;
      if (p < 1) { el.__raf = requestAnimationFrame(step); }
      else { el.innerHTML = html; el.__raf = null; }
    }
    el.__raf = requestAnimationFrame(step);
  }
  const seen = new WeakSet();
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.intersectionRatio >= 0.5 && !seen.has(e.target)) { seen.add(e.target); run(e.target); }
      else if (e.intersectionRatio === 0) { seen.delete(e.target); }
    });
  }, { threshold: [0, 0.5] });
  nums.forEach(n => io.observe(n));
})();

/* ── Accessibility: skip link, language labels, toolbar ── */
(function () {
  var root = document.documentElement;
  var isEN = (root.lang || 'el').toLowerCase().indexOf('en') === 0;

  // skip link + main target
  var main = document.querySelector('main') || document.querySelector('.hero') || document.querySelector('header + *') || document.querySelector('section');
  if (main && !document.querySelector('.skip-link')) {
    if (!main.id) main.id = 'main-content';
    if (!main.hasAttribute('tabindex')) main.setAttribute('tabindex', '-1');
    var sl = document.createElement('a');
    sl.className = 'skip-link';
    sl.href = '#' + main.id;
    sl.textContent = isEN ? 'Skip to content' : 'Μετάβαση στο περιεχόμενο';
    document.body.insertBefore(sl, document.body.firstChild);
  }

  // label-in-name fix for language switch
  document.querySelectorAll('.lang-switch a[aria-label]').forEach(function (a) {
    var t = (a.textContent || '').trim();
    if (t && a.getAttribute('aria-label').indexOf(t) === -1) {
      a.setAttribute('aria-label', t + ' — ' + a.getAttribute('aria-label'));
    }
    if (a.classList.contains('active')) a.setAttribute('aria-current', 'true');
  });

  var T = isEN
    ? { title:'Accessibility', size:'Text size', hc:'High contrast', rm:'Reduce motion', reset:'Reset', open:'Accessibility options', on:'On', off:'Off' }
    : { title:'Προσβασιμότητα', size:'Μέγεθος κειμένου', hc:'Υψηλή αντίθεση', rm:'Μείωση κίνησης', reset:'Επαναφορά', open:'Επιλογές προσβασιμότητας', on:'Ναι', off:'Όχι' };

  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="4" r="1.7"/><path d="M4 7.5h16"/><path d="M9 7.5v4l-1.6 6M15 7.5v4l1.6 6M9.4 11.5h5.2"/></svg>';

  var fab = document.createElement('button');
  fab.className = 'a11y-fab';
  fab.type = 'button';
  fab.setAttribute('aria-label', T.open);
  fab.setAttribute('aria-expanded', 'false');
  fab.innerHTML = ICON;

  var panel = document.createElement('div');
  panel.className = 'a11y-panel';
  panel.setAttribute('role', 'dialog');
  panel.setAttribute('aria-label', T.title);
  panel.innerHTML =
    '<h2>' + T.title + '</h2>' +
    '<div class="a11y-group"><span>' + T.size + '</span><div class="a11y-btns">' +
      '<button type="button" data-ts="0" aria-pressed="true">A</button>' +
      '<button type="button" data-ts="1" aria-pressed="false">A+</button>' +
      '<button type="button" data-ts="2" aria-pressed="false">A++</button></div></div>' +
    '<div class="a11y-group"><button type="button" class="a11y-toggle" data-hc aria-pressed="false">' + T.hc + ' <span data-state>' + T.off + '</span></button></div>' +
    '<div class="a11y-group"><button type="button" class="a11y-toggle" data-rm aria-pressed="false">' + T.rm + ' <span data-state>' + T.off + '</span></button></div>' +
    '<button type="button" class="a11y-reset">' + T.reset + '</button>';

  document.body.appendChild(fab);
  document.body.appendChild(panel);

  var SIZES = ['100%', '112.5%', '125%'];
  var st = { ts: 0, hc: false, rm: false };
  try { Object.assign(st, JSON.parse(localStorage.getItem('estia-a11y') || '{}')); } catch (e) {}
  function save() { try { localStorage.setItem('estia-a11y', JSON.stringify(st)); } catch (e) {} }

  function apply() {
    root.style.fontSize = SIZES[st.ts] || '100%';
    root.classList.toggle('a11y-hc', !!st.hc);
    root.classList.toggle('a11y-nomotion', !!st.rm);
    panel.querySelectorAll('[data-ts]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(+b.getAttribute('data-ts') === st.ts));
    });
    var hcBtn = panel.querySelector('[data-hc]');
    hcBtn.setAttribute('aria-pressed', String(!!st.hc));
    hcBtn.querySelector('[data-state]').textContent = st.hc ? T.on : T.off;
    var rmBtn = panel.querySelector('[data-rm]');
    rmBtn.setAttribute('aria-pressed', String(!!st.rm));
    rmBtn.querySelector('[data-state]').textContent = st.rm ? T.on : T.off;
  }
  apply();

  function togglePanel(open) {
    var o = (open === undefined) ? !panel.classList.contains('open') : open;
    panel.classList.toggle('open', o);
    fab.setAttribute('aria-expanded', String(o));
    if (o) { var f = panel.querySelector('button'); if (f) f.focus(); }
  }

  fab.addEventListener('click', function () { togglePanel(); });
  panel.querySelectorAll('[data-ts]').forEach(function (b) {
    b.addEventListener('click', function () { st.ts = +b.getAttribute('data-ts'); apply(); save(); });
  });
  panel.querySelector('[data-hc]').addEventListener('click', function () { st.hc = !st.hc; apply(); save(); });
  panel.querySelector('[data-rm]').addEventListener('click', function () { st.rm = !st.rm; apply(); save(); });
  panel.querySelector('.a11y-reset').addEventListener('click', function () { st.ts = 0; st.hc = false; st.rm = false; apply(); save(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && panel.classList.contains('open')) { togglePanel(false); fab.focus(); }
  });
  document.addEventListener('click', function (e) {
    if (panel.classList.contains('open') && !panel.contains(e.target) && e.target !== fab && !fab.contains(e.target)) togglePanel(false);
  });
})();
