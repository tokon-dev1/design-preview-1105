// 特集（A・B・C 共通）の動き
// - 動く理由がある場所にだけ入れる：最初の画面の視差／想いの一文／3段の線／記事の写真
// - 「視差効果を減らす」設定の人には何もしない（CSS の .sp-motion が付かないので、全部そのまま見える）
// - JavaScript が動かなくても、中身は全部見える（隠すのは .sp-motion が付いたときだけ）
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('sp-motion');

  // 画面に入ったら .is-in を付ける（一度だけ）
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) {
        e.target.classList.add('is-in');
        io.unobserve(e.target);
      }
    });
  }, { rootMargin: '0px 0px -15% 0px' });
  document.querySelectorAll('[data-reveal]').forEach(function (el) { io.observe(el); });

  // 視差：data-parallax の値だけ、画面の中央からの距離に比例してずらす
  var items = Array.prototype.slice.call(document.querySelectorAll('[data-parallax]'));
  var ticking = false;
  function update() {
    var vh = window.innerHeight;
    items.forEach(function (el) {
      var box = el.parentElement.getBoundingClientRect();
      if (box.bottom < -200 || box.top > vh + 200) return; // 画面の外は計算しない
      var center = box.top + box.height / 2 - vh / 2;
      var scale = parseFloat(el.getAttribute('data-scale') || '1.15');
      var room = el.offsetHeight * (scale - 1) / 2; // 拡大したぶんの余白。この範囲でしかずらさない
      var y = Math.max(-room, Math.min(room, center * parseFloat(el.getAttribute('data-parallax'))));
      el.style.transform = 'translate3d(0,' + y.toFixed(1) + 'px,0) scale(' + scale + ')';
    });
    ticking = false;
  }
  function onScroll() {
    if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
})();
