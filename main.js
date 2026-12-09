// 움직임: 스크롤할 때 떠오르기 · 숫자 올라가기 · 메뉴에 지금 구역 표시 · 메뉴 그림자
// 「모션 줄이기」를 켠 사용자에게는 움직임 없이 그대로 보여 준다.
(function () {
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1) 스크롤하면 아래에서 떠오르기 — 같은 묶음 안에서는 차례로
  var targets = document.querySelectorAll('section h2, .intro, .news li, .theme, .pubs li, .timeline li, .stat');
  if (calm || !('IntersectionObserver' in window)) {
    targets.forEach(function (el) { el.classList.add('in'); });
  } else {
    targets.forEach(function (el) {
      el.classList.add('reveal');
      var sibs = Array.prototype.filter.call(el.parentNode.children, function (c) { return c.tagName === el.tagName; });
      el.style.transitionDelay = Math.min(sibs.indexOf(el), 5) * 70 + 'ms';
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    targets.forEach(function (el) { io.observe(el); });
  }

  // 2) 숫자 올라가기
  var nums = document.querySelectorAll('[data-count]');
  function countUp(el) {
    var end = +el.getAttribute('data-count'), t0 = null, dur = 900;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (!calm && 'IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { countUp(e.target); co.unobserve(e.target); }
      });
    }, { threshold: 0.6 });
    nums.forEach(function (el) { el.textContent = '0'; co.observe(el); });
  }

  // 3) 위 메뉴: 스크롤하면 그림자, 지금 보는 구역에 밑줄
  var nav = document.querySelector('nav.top');
  var links = document.querySelectorAll('nav.top ul a');
  var sections = Array.prototype.map.call(links, function (a) { return document.querySelector(a.getAttribute('href')); });
  function onScroll() {
    var y = window.scrollY;
    nav.classList.toggle('scrolled', y > 8);
    var cur = -1;
    sections.forEach(function (s, i) { if (s && s.getBoundingClientRect().top < 120) cur = i; });
    links.forEach(function (a, i) { a.classList.toggle('active', i === cur); });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
