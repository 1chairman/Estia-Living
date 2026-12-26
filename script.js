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
    if (reduce) return;
    if (el.__full === undefined) el.__full = el.innerHTML;   // capture the real final ONCE
    const html = el.__full;
    const m = html.replace(/<[^>]*>/g, '').match(/\d[\d.]*/);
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
