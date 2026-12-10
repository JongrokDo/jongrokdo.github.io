// 움직임과 작은 기능
//  1) 바깥 링크는 새 탭으로 (페이지를 잃지 않게)
//  2) 스크롤하면 아래에서 떠오르기
//  3) 숫자 올라가기
//  4) 논문 인용 수 — OpenAlex 에서 열 때마다 받는다 (실패하면 조용히 숨김)
//  5) 사진 누르면 크게 보기 창(같은 페이지 안, 새 탭 아님)
//  6) 초록 펼치기·접기를 부드럽게
//  7) 위 메뉴: 스크롤 그림자
// 「모션 줄이기」를 켠 사용자에게는 움직임 없이 보여 준다.
(function () {
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;

  // 1) 바깥 링크는 새 탭
  document.querySelectorAll('a[href^="http"]').forEach(function (a) {
    if (a.hostname !== location.hostname) { a.target = '_blank'; a.rel = 'noopener'; }
  });

  // 2) 스크롤하면 떠오르기 — 같은 묶음 안에서는 차례로
  var targets = document.querySelectorAll('section h2, .intro, .note, .news li, .topic-head, .pubs > li, .conf, .timeline li, .plist-h, .plist li, .cv-block h3, .cv-list li, .chips, .cv-note, .cv-text, .stat, .photos figure');
  if (calm || !hasIO) {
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
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    targets.forEach(function (el) { io.observe(el); });
    // 메뉴로 건너뛸 때는 지나가는 구역이 빈 화면으로 보이지 않게 전부 바로 보인다
    function showAll() { targets.forEach(function (el) { el.style.transition = 'none'; el.classList.add('in'); }); }
    document.querySelectorAll('a[href^="#"]').forEach(function (a) { a.addEventListener('click', showAll); });
    if (location.hash) showAll();
  }

  // 3) 숫자 올라가기
  function countUp(el) {
    var end = +el.getAttribute('data-count');
    if (calm) { el.textContent = end; return; }
    var t0 = null, dur = 900;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (hasIO) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { countUp(e.target); co.unobserve(e.target); }
      });
    }, { threshold: 0.6 });
    document.querySelectorAll('[data-count]').forEach(function (el) { co.observe(el); });
  }

  // 4) 인용 수 — 논문 페이지는 논문마다, 첫 페이지 합계는 #total-cites 의 data-dois 로
  var tc = document.getElementById('total-cites');
  if (tc && tc.getAttribute('data-dois')) {
    tc.getAttribute('data-dois').split(' ').forEach(function (d) {
      var s = document.createElement('span');
      s.className = 'cites'; s.hidden = true; s.setAttribute('data-doi', d);
      document.body.appendChild(s);
    });
  }
  var cites = document.querySelectorAll('.cites[data-doi]');
  var total = 0, done = 0;
  cites.forEach(function (el) {
    var doi = el.getAttribute('data-doi');
    fetch('https://api.openalex.org/works/doi:' + encodeURIComponent(doi) + '?select=cited_by_count')
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) {
        var n = j && j.cited_by_count;
        if (n) { el.textContent = 'Cited by ' + n; total += n; }
      })
      .catch(function () {})
      .then(function () {
        done += 1;
        if (done === cites.length && total > 0) {
          var t = document.getElementById('total-cites');
          if (t) { t.setAttribute('data-count', total); t.textContent = total; }
        }
      });
  });

  // 5) 크게 보기 창
  var lb = document.getElementById('lightbox');
  if (lb && lb.showModal) {
    var img = lb.querySelector('img'), cap = lb.querySelector('.lb-cap');
    document.querySelectorAll('[data-full]').forEach(function (b) {
      function open(e) {
        if (e) e.preventDefault();   // 링크(<a>)여도 새 탭 대신 이 창으로
        img.src = b.getAttribute('data-full');
        img.alt = b.querySelector('img') ? b.querySelector('img').alt : '';
        cap.innerHTML = b.getAttribute('data-caption') || '';
        lb.showModal();
      }
      b.addEventListener('click', open);
      b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') open(e); });
    });
    lb.querySelector('.lb-close').addEventListener('click', function () { lb.close(); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });   // 바깥(어두운 곳) 누르면 닫힘
  }

  // 6) 초록(Abstract) 펼치기·접기를 부드럽게 — 높이를 0.3초 동안 바꾼다
  document.querySelectorAll('details.abs').forEach(function (d) {
    var summary = d.querySelector('summary');
    var body = document.createElement('div');
    body.className = 'abs-body';
    Array.prototype.slice.call(d.children).forEach(function (c) { if (c !== summary) body.appendChild(c); });
    d.appendChild(body);
    if (calm || !body.animate) return;
    var anim = null;
    summary.addEventListener('click', function (e) {
      e.preventDefault();
      if (anim) anim.cancel();
      var opening = !d.open;
      if (opening) d.open = true;
      var h = body.scrollHeight;
      body.style.overflow = 'hidden';
      anim = body.animate(
        opening ? [{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }]
                : [{ height: h + 'px', opacity: 1 }, { height: '0px', opacity: 0 }],
        { duration: 300, easing: 'cubic-bezier(.2,.7,.2,1)' });
      anim.onfinish = function () {
        if (!opening) d.open = false;
        body.style.overflow = '';
        anim = null;
      };
    });
  });

  // 7) 위 메뉴 — 지금 페이지 밑줄은 각 HTML 의 class="active" 로 표시한다. 여기서는 스크롤 그림자만
  var nav = document.querySelector('nav.top');
  function onScroll() { nav.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
