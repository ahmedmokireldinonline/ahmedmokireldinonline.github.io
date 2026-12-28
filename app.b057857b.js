(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { nav.classList.remove('open'); toggle.setAttribute('aria-expanded', 'false'); }
    });
    function shut() {
      if (!nav.classList.contains('open')) return;
      nav.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    }
    var startY = 0;
    window.addEventListener('scroll', function () { shut(); }, { passive: true });
    document.addEventListener('click', function (e) {
      if (!nav.contains(e.target) && !toggle.contains(e.target)) shut();
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') shut(); });
  }

  var toast = document.querySelector('.toast');
  var toastTimer;
  function say(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 3600);
  }
  var lang = document.documentElement.lang;
  var MSG_MISSING = lang === 'ar' ? 'الفويس بيتضاف قريب — لسه مش مرفوع.' : 'The voice note is being recorded — not uploaded yet.';
  var MSG_ERR = lang === 'ar' ? 'مش قادر أشغّل الصوت. جرّب تاني.' : 'Could not play the audio. Try again.';

  var current = null, currentBtn = null;
  document.querySelectorAll('.voice').forEach(function (box) {
    var btn = box.querySelector('.voice-btn');
    var bars = box.querySelector('.voice-bars');
    var src = box.getAttribute('data-audio');
    var icon = btn.querySelector('svg');
    var playIcon = icon.outerHTML;
    var label = btn.querySelector('span');
    var base = label.textContent;
    var audio = null;

    function reset() {
      bars.classList.remove('on');
      label.textContent = base;
      btn.querySelector('svg').outerHTML = playIcon;
      if (current === audio) { current = null; currentBtn = null; }
    }

    btn.addEventListener('click', function () {
      if (audio && !audio.paused) { audio.pause(); reset(); return; }
      if (current && current !== audio) { try { current.pause(); } catch (e) {} if (currentBtn) currentBtn.click(); }
      if (!audio) {
        audio = new Audio(src);
        audio.preload = 'none';
        audio.addEventListener('error', function () { say(MSG_MISSING); reset(); });
        audio.addEventListener('ended', reset);
      }
      current = audio; currentBtn = btn;
      var p = audio.play();
      if (p && p.catch) { p.catch(function () { say(MSG_ERR); reset(); }); }
      bars.classList.add('on');
      label.textContent = lang === 'ar' ? 'إيقاف' : 'Pause';
    });
  });
})();

(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var targets = document.querySelectorAll('.sec-head, .card:not(.slider .card), .datarow, .acad-row, .acad-fact, .coverage');
  if (reduce || !('IntersectionObserver' in window)) {
    targets.forEach(function (el) { el.classList.add('in'); });
  } else {
    targets.forEach(function (el) { el.classList.add('reveal'); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    targets.forEach(function (el) { io.observe(el); });
  }

  var slider = document.getElementById('workSlider');
  document.querySelectorAll('.slider-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (!slider) return;
      var dir = parseInt(btn.getAttribute('data-dir'), 10) || 1;
      var card = slider.querySelector('.card');
      var step = card ? card.getBoundingClientRect().width + 16 : 320;
      slider.scrollBy({ left: dir * step, behavior: 'smooth' });
    });
  });
})();

(function () {
  var form = document.getElementById('propForm');
  if (!form) return;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var lang = form.getAttribute('data-lang') || 'en';
    var wa = form.getAttribute('data-wa') || 'https://wa.me/201012025650';
    var labels = lang === 'ar'
      ? { ptype: 'نوع العقار', area: 'المساحة', price: 'السعر', beds: 'غرف النوم', baths: 'الحمامات', loc: 'الموقع', contact: 'التواصل', notes: 'تفاصيل' }
      : { ptype: 'Property type', area: 'Area (m2)', price: 'Asking price', beds: 'Bedrooms', baths: 'Bathrooms', loc: 'Location', contact: 'Contact', notes: 'Notes' };
    var head = lang === 'ar' ? 'عقار للعرض:' : 'Property to list:';
    var T = lang === 'ar'
      ? { need: 'اكتب اسمك ورقمك والموقع قبل الإرسال.', ready: 'رسالتك جاهزة', lead: 'راجع اللي مكتوب، وبعدين افتح واتساب وابعتها. الصور والمستندات تبعتها في نفس المحادثة.', open: 'افتح واتساب وابعت', edit: 'تعديل البيانات' }
      : { need: 'Add your name and number, and the location, before sending.', ready: 'Your message is ready', lead: 'Check what is written, then open WhatsApp and press send. Photos and documents go in the same chat.', open: 'Open WhatsApp and send', edit: 'Edit the details' };
    var required = ['loc', 'contact'];
    var missing = required.filter(function (k) {
      var el = form.querySelector('[name="' + k + '"]');
      return !el || !el.value.trim();
    });
    var note = form.querySelector('.form-error');
    if (missing.length) {
      if (!note) {
        note = document.createElement('p');
        note.className = 'form-error';
        note.setAttribute('role', 'alert');
        form.insertBefore(note, form.querySelector('button[type="submit"]'));
      }
      note.textContent = T.need;
      missing.forEach(function (k) {
        var el = form.querySelector('[name="' + k + '"]');
        if (el) { el.setAttribute('aria-invalid', 'true'); el.focus(); }
      });
      return;
    }
    if (note) note.remove();
    var lines = [head];
    Object.keys(labels).forEach(function (k) {
      var el = form.querySelector('[name="' + k + '"]');
      if (el && el.value.trim()) lines.push(labels[k] + ': ' + el.value.trim());
    });
    var url = wa + '?text=' + encodeURIComponent(lines.join('\n'));
    var done = document.getElementById('propDone');
    if (!done) {
      done = document.createElement('div');
      done.id = 'propDone';
      done.className = 'form-done';
      form.parentNode.insertBefore(done, form.nextSibling);
    }
    done.innerHTML = '<h3></h3><p class="form-done-lead"></p><pre class="form-done-msg"></pre>' +
      '<a class="btn btn-primary" target="_blank" rel="noopener"></a>' +
      '<button type="button" class="btn btn-light form-done-edit"></button>';
    done.querySelector('h3').textContent = T.ready;
    done.querySelector('.form-done-lead').textContent = T.lead;
    done.querySelector('.form-done-msg').textContent = lines.join('\n');
    var openBtn = done.querySelector('a.btn');
    openBtn.href = url;
    openBtn.textContent = T.open;
    var edit = done.querySelector('.form-done-edit');
    edit.textContent = T.edit;
    edit.addEventListener('click', function () { done.remove(); form.querySelector('[name="contact"]').focus(); });
    done.hidden = false;
    done.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
  form.addEventListener('input', function (e) {
    if (e.target && e.target.getAttribute('aria-invalid')) e.target.removeAttribute('aria-invalid');
  });
})();

/* ---------- programs / funding grid ---------- */
(function () {
  var grid = document.getElementById('progGrid');
  if (!grid) return;
  var lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var filtersBox = document.getElementById('progFilters');
  var countEl = document.getElementById('progCount');
  var panel = document.getElementById('progPanel');
  var body = document.getElementById('progPanelBody');
  var WA = 'https://wa.me/201012025650';
  var L = lang === 'ar'
    ? { provider:'الجهة', funding:'اللي بتاخده', deadline:'الموعد / الحالة', stage:'لمين', verified:'آخر تحقق', cta:'اسأل عن البرنامج', close:'إغلاق', count:'برنامج', msg:function(n){return 'مرحباً أحمد، عايز أسأل عن برنامج ' + n + ' ومناسبه لمرحلتي.';} }
    : { provider:'Provider', funding:'What you get', deadline:'Deadline / status', stage:'Who it is for', verified:'Last verified', cta:'Ask about this program', close:'Close', count:'programs', msg:function(n){return 'Hi Ahmed, I want to ask about the ' + n + ' program and whether it fits my stage.';} };
  var FLAGS = { 'Global':'🌍','China':'🇨🇳','Ukraine':'🇺🇦','India':'🇮🇳','France':'🇫🇷','Singapore':'🇸🇬','Chile / Global founders':'🇨🇱','Ontario, Canada':'🇨🇦','United Kingdom':'🇬🇧','United States':'🇺🇸','UAE':'🇦🇪','Saudi Arabia':'🇸🇦','Egypt':'🇪🇬','Germany':'🇩🇪','Europe':'🇪🇺' };
  var all = [], active = 'all';

  function bucket(p) {
    var t = (p.type || '').toLowerCase();
    if (t.indexOf('grant') === 0 || t === 'grant') return 'grants';
    if (t.indexOf('acceler') > -1) return 'accelerators';
    return 'credits';
  }
  function flag(region) {
    for (var k in FLAGS) { if (region && region.indexOf(k) > -1) return FLAGS[k]; }
    return '🌐';
  }
  function card(p) {
    var el = document.createElement('button');
    el.type = 'button';
    el.className = 'prog-card';
    el.innerHTML = '<h3></h3><div class="p-prov"></div><div class="p-fund"></div><div class="p-meta"><span class="p-tag"><span class="p-flag"></span> <span class="p-reg"></span></span><span class="p-tag p-type"></span></div>';
    el.querySelector('h3').textContent = p.name || '';
    el.querySelector('.p-prov').textContent = p.provider || '';
    var A = (lang === 'ar' && p.ar) ? p.ar : {};
    el.querySelector('.p-fund').textContent = A.funding || p.funding || '';
    el.querySelector('.p-flag').textContent = flag(p.region);
    el.querySelector('.p-reg').textContent = A.region || p.region || '';
    el.querySelector('.p-type').textContent = A.type || p.type || '';
    el.addEventListener('click', function () { open(p); });
    return el;
  }
  function open(p) {
    body.innerHTML = '';
    var h = document.createElement('h3'); h.textContent = p.name || ''; body.appendChild(h);
    var prov = document.createElement('div'); prov.className = 'pp-prov'; prov.textContent = p.provider || ''; body.appendChild(prov);
    var dl = document.createElement('dl');
    var AP = (lang === 'ar' && p.ar) ? p.ar : {};
    [[L.funding, AP.funding || p.funding], [L.deadline, AP.deadline || p.deadline], [L.stage, AP.stage || p.stage], [L.provider, p.provider], [L.verified, p.verified]].forEach(function (row) {
      if (!row[1]) return;
      var dt = document.createElement('dt'); dt.textContent = row[0];
      var dd = document.createElement('dd'); dd.textContent = row[1];
      dl.appendChild(dt); dl.appendChild(dd);
    });
    body.appendChild(dl);
    var acts = document.createElement('div'); acts.className = 'pp-actions';
    var wa = document.createElement('a');
    wa.className = 'wa-btn'; wa.href = WA + '?text=' + encodeURIComponent(L.msg(p.name || ''));
    wa.target = '_blank'; wa.rel = 'noopener'; wa.textContent = L.cta;
    var close = document.createElement('button'); close.type = 'button'; close.className = 'pp-close'; close.textContent = L.close;
    close.addEventListener('click', function () { panel.close(); });
    acts.appendChild(wa); acts.appendChild(close); body.appendChild(acts);
    if (typeof panel.showModal === 'function') { panel.showModal(); } else { panel.setAttribute('open', ''); }
  }
  function render() {
    grid.innerHTML = '';
    var list = all.filter(function (p) { return active === 'all' || bucket(p) === active; });
    list.forEach(function (p) { grid.appendChild(card(p)); });
    if (countEl) countEl.textContent = list.length + ' ' + L.count;
  }
  if (filtersBox) {
    var chips = filtersBox.querySelectorAll('.prog-chip');
    var keys = ['all', 'credits', 'grants', 'accelerators'];
    chips.forEach(function (c, i) {
      c.setAttribute('aria-pressed', i === 0 ? 'true' : 'false');
      c.addEventListener('click', function () {
        active = keys[i] || 'all';
        chips.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        c.setAttribute('aria-pressed', 'true');
        render();
      });
    });
  }
  fetch('assets/programs.json').then(function (r) { return r.json(); }).then(function (data) {
    all = data || []; render();
  }).catch(function () { if (countEl) countEl.textContent = ''; });
})();

/* ---------- testimonials: one per service, injected into that service card ---------- */
(function () {
  var FLAGS = { EG:'🇪🇬', SA:'🇸🇦', AE:'🇦🇪', KW:'🇰🇼', QA:'🇶🇦', US:'🇺🇸', GB:'🇬🇧', DE:'🇩🇪', FR:'🇫🇷', IN:'🇮🇳', JO:'🇯🇴', LB:'🇱🇧', MA:'🇲🇦', TN:'🇹🇳', DZ:'🇩🇿', IQ:'🇮🇶', SD:'🇸🇩', OM:'🇴🇲', BH:'🇧🇭', TR:'🇹🇷', CA:'🇨🇦', AU:'🇦🇺' };
  fetch('assets/testimonials.json').then(function (r) { return r.json(); }).then(function (list) {
    if (!Array.isArray(list) || !list.length) return;
    list.forEach(function (t) {
      if (!t || !t.service || !t.quote) return;
      var card = document.getElementById('svc-' + t.service);
      if (!card) return;
      var fig = document.createElement('figure');
      fig.className = 'svc-quote';
      var q = document.createElement('blockquote'); q.textContent = '\u201C' + t.quote + '\u201D';
      var cap = document.createElement('figcaption');
      if (t.photo) { var img = document.createElement('img'); img.src = t.photo; img.alt = ''; img.width = 36; img.height = 36; cap.appendChild(img); }
      var who = document.createElement('span');
      who.innerHTML = '<strong></strong><small></small>';
      who.querySelector('strong').textContent = t.name || '';
      who.querySelector('small').textContent = (FLAGS[t.country] ? FLAGS[t.country] + ' ' : '') + (t.role || '');
      cap.appendChild(who);
      fig.appendChild(q); fig.appendChild(cap);
      card.appendChild(fig);
    });
  }).catch(function () {});
})();

/* ---------- PWA: service worker + install ---------- */
(function () {
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('sw.js').catch(function () {});
    });
  }
  var lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var deferred = null;
  var banner = document.createElement('div');
  banner.className = 'install-banner';
  banner.setAttribute('role', 'dialog');
  banner.innerHTML = '<div class="ib-text"><strong></strong><span></span></div><div class="ib-actions"><button type="button" class="btn btn-primary btn-sm ib-yes"></button><button type="button" class="ib-no" aria-label="close">✕</button></div>';
  var T = lang === 'ar'
    ? { title: 'ثبّت الموقع كتطبيق', body: 'افتحه من الشاشة الرئيسية زي أي تطبيق.', yes: 'تثبيت', ios: 'على iPhone: زر المشاركة ثم "إضافة إلى الشاشة الرئيسية".', no: 'مش دلوقتي' }
    : { title: 'Install this site as an app', body: 'Open it from your home screen like any other app.', yes: 'Install', ios: 'On iPhone: tap Share, then "Add to Home Screen".', no: 'Not now' };
  var dismissed = false;
  try { dismissed = localStorage.getItem('installDismissed') === '1'; } catch (e) {}
  function show(ios) {
    if (dismissed || document.querySelector('.install-banner')) return;
    banner.querySelector('strong').textContent = T.title;
    banner.querySelector('span').textContent = ios ? T.ios : T.body;
    banner.querySelector('.ib-yes').textContent = ios ? T.no : T.yes;
    if (ios) banner.querySelector('.ib-yes').style.display = 'none';
    document.body.appendChild(banner);
    banner.querySelector('.ib-no').addEventListener('click', function () { banner.remove(); try { localStorage.setItem('installDismissed', '1'); } catch (e) {} });
    var yes = banner.querySelector('.ib-yes');
    if (!ios) yes.addEventListener('click', function () {
      if (deferred) { deferred.prompt(); deferred = null; }
      banner.remove();
    });
  }
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; setTimeout(function () { show(false); }, 4000); });
  var isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
  var standalone = window.matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  if (isIOS && !standalone) setTimeout(function () { show(true); }, 6000);
})();

/* ---------- download request gate ---------- */
(function () {
  var gate = document.getElementById('dlGate');
  if (!gate) return;
  var form = document.getElementById('gateForm');
  var done = document.getElementById('gateDone');
  var waLink = document.getElementById('gateWa');
  var lastFocus = null;

  function open() {
    lastFocus = document.activeElement;
    gate.hidden = false;
    var first = form.querySelector('input[name="gname"]');
    if (first) first.focus();
  }
  function close() {
    gate.hidden = true;
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  document.querySelectorAll('[data-gate-open]').forEach(function (b) {
    b.addEventListener('click', open);
  });
  gate.addEventListener('click', function (e) {
    if (e.target === gate) close();
  });
  gate.querySelectorAll('[data-gate-close]').forEach(function (b) {
    b.addEventListener('click', close);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !gate.hidden) close();
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var lang = form.getAttribute('data-lang') || 'en';
    var app = form.getAttribute('data-app') || '';
    var name = form.querySelector('input[name="gname"]').value.trim();
    var email = form.querySelector('input[name="gemail"]').value.trim();
    if (!name || !email) return;

    var msg = (lang === 'ar'
      ? 'طلب تحميل: ' + app + '. الاسم: ' + name + '. الإيميل: ' + email + '.'
      : 'Download request: ' + app + '. Name: ' + name + '. Email: ' + email + '.');
    var waUrl = form.getAttribute('data-wa') + '?text=' + encodeURIComponent(msg);
    if (waLink) waLink.setAttribute('href', waUrl);

    try {
      var body = new FormData();
      body.append(form.getAttribute('data-e-app'), app);
      body.append(form.getAttribute('data-e-name'), name);
      body.append(form.getAttribute('data-e-email'), email);
      fetch(form.getAttribute('data-action'), { method: 'POST', mode: 'no-cors', body: body }).catch(function () {});
    } catch (err) {}

    form.hidden = true;
    if (done) done.hidden = false;
  });
})();

// A deploy must not need a manual cache clear: compare this page's build stamp
// with the published one, and reload once when the page is older than the build.
(function () {
  var meta = document.querySelector('meta[name="build"]');
  if (!meta || !window.fetch) return;
  fetch('version.json', { cache: 'no-store' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (v) {
      if (!v || !v.build || v.build === meta.content) return;
      if (sessionStorage.getItem('build-reload') === v.build) return;
      sessionStorage.setItem('build-reload', v.build);
      location.reload();
    })
    .catch(function () {});
})();
