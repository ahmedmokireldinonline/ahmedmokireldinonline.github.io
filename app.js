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
    var lines = [head];
    Object.keys(labels).forEach(function (k) {
      var el = form.querySelector('[name="' + k + '"]');
      if (el && el.value.trim()) lines.push(labels[k] + ': ' + el.value.trim());
    });
    var url = wa + '?text=' + encodeURIComponent(lines.join('\n'));
    window.open(url, '_blank', 'noopener');
  });
})();
