/* wf-totop.v1.js: translucent "back to top" button for wendelfreitas.com. Shows after ~600px of scroll, bottom-right, every page. Load once per page: <script src="/wf-totop.v1.js" defer></script> */
(function () {
  if (window.__wfToTop) return; window.__wfToTop = 1;
  var D = document;
  function init() {
    if (D.getElementById('wf-totop')) return;
    var st = D.createElement('style'); st.id = 'wf-totop-css';
    st.textContent = [
      '#wf-totop{position:fixed;right:max(16px,env(safe-area-inset-right,0px));bottom:max(18px,env(safe-area-inset-bottom,0px));z-index:2147483000;width:46px;height:46px;border-radius:50%;border:1px solid rgba(200,241,53,.45);background:rgba(10,10,10,.55);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);color:#c8f135;display:grid;place-items:center;cursor:pointer;padding:0;opacity:0;transform:translateY(14px) scale(.9);pointer-events:none;transition:opacity .25s ease,transform .25s ease,background .15s;box-shadow:0 6px 24px rgba(0,0,0,.35)}',
      '#wf-totop.on{opacity:1;transform:none;pointer-events:auto}',
      '#wf-totop:hover{background:rgba(200,241,53,.9);color:#0a0a0a}',
      '#wf-totop:focus-visible{outline:2px solid #c8f135;outline-offset:2px}',
      '#wf-totop svg{width:20px;height:20px;display:block}',
      '@media(max-width:760px){#wf-totop{width:44px;height:44px;bottom:max(16px,env(safe-area-inset-bottom,0px))}}',
      '@media(prefers-reduced-motion:reduce){#wf-totop{transition:none}}'
    ].join('\n');
    D.head.appendChild(st);
    var b = D.createElement('button'); b.id = 'wf-totop'; b.type = 'button'; b.setAttribute('aria-label', 'Back to top'); b.title = 'Back to top'; b.setAttribute('translate', 'no');
    b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
    D.body.appendChild(b);
    var min = 600, ticking = false;
    function check() { ticking = false; var y = window.scrollY || D.documentElement.scrollTop || 0; b.classList.toggle('on', y > min); }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(check); } }, { passive: true });
    check();
    b.addEventListener('click', function () {
      var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
      try { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); } catch (e) { window.scrollTo(0, 0); }
      try { if (typeof gtag === 'function') gtag('event', 'back_to_top', { page_path: location.pathname }); } catch (e) {}
      b.blur();
    });
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', init); else init();
})();
