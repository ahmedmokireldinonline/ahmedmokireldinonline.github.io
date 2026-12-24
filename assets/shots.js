/* Reveal a project's Screens section only once every slot holds a real screenshot.
   Slots ship as small placeholders (390x844 phone, 800x500 desktop). A real capture
   is 1080x2340 or 1440x900, so an image narrower than 1000px is still a placeholder.
   Drop the real file at the same path and the section appears on the next load. */
(function () {
  var MIN_WIDTH = 1000;
  function reveal(sec) {
    var imgs = sec.getElementsByTagName('img');
    if (!imgs.length) return;
    for (var i = 0; i < imgs.length; i++) {
      if (!imgs[i].complete || imgs[i].naturalWidth < MIN_WIDTH) return;
    }
    sec.style.display = '';
  }
  function run() {
    var secs = document.querySelectorAll('[data-shots]');
    for (var i = 0; i < secs.length; i++) reveal(secs[i]);
  }
  run();
  document.addEventListener('load', function (e) {
    var t = e.target;
    if (!t || t.tagName !== 'IMG') return;
    var sec = t.closest ? t.closest('[data-shots]') : null;
    if (sec) reveal(sec);
  }, true);
  window.addEventListener('load', run);
})();
