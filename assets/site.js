(function(){
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function(s, r){ return (r || document).querySelector(s); };
  var $$ = function(s, r){ return [].slice.call((r || document).querySelectorAll(s)); };

  /* 헤더·진행바 */
  var hd = $('.hd'), bar = $('#bar'), ticking = false;
  function onScroll(){
    var y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.width = (h > 0 ? y / h * 100 : 0) + '%';
    if (hd) hd.classList.toggle('sm', y > 8);
    ticking = false;
  }
  addEventListener('scroll', function(){ if (!ticking){ ticking = true; requestAnimationFrame(onScroll); } }, {passive:true});
  onScroll();

  /* 스크롤 등장 + 숫자 */
  function count(el){
    var raw = el.getAttribute('data-n'); if (!raw || reduce) return;
    var n = +raw, suf = el.getAttribute('data-s') || '', st = null;
    function f(ts){ if (!st) st = ts; var p = Math.min(1, (ts - st) / 1300), e = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(n * e).toLocaleString('ko-KR') + suf; if (p < 1) requestAnimationFrame(f); }
    el.textContent = '0' + suf; requestAnimationFrame(f);
  }
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); $$('[data-n]', e.target).forEach(count); if (e.target.hasAttribute('data-n')) count(e.target); io.unobserve(e.target); } });
  }, {threshold:0, rootMargin:'0px 0px -5% 0px'});
  $$('[data-rv]').forEach(function(box){
    var kids = box.getAttribute('data-rv') === 'kids' ? [].slice.call(box.children) : [box];
    kids.forEach(function(el, i){ el.classList.add('rv'); el.style.setProperty('--d', (Math.min(i, 8) * .07) + 's'); io.observe(el); });
  });

  /* 홈 사진 덱 */
  var deck = $('.deck');
  if (deck){
    var cards = $$('.cd', deck), dots = $$('.dots i', deck), cur = 0, timer;
    function lay(){
      cards.forEach(function(c, i){
        var k = (i - cur + cards.length) % cards.length;
        var rot = [0, 5, -5, 8][k] || 0, tx = [0, 6, -6, 10][k] || 0;
        c.style.zIndex = 10 - k;
        c.style.opacity = k > 3 ? 0 : 1;
        c.style.transform = 'translateX(' + tx + '%) rotate(' + rot + 'deg) scale(' + (1 - k * .05) + ')';
      });
      dots.forEach(function(d, i){ d.classList.toggle('on', i === cur); });
    }
    function go(d){ cur = (cur + d + cards.length) % cards.length; lay(); }
    function auto(){ clearInterval(timer); if (!reduce) timer = setInterval(function(){ go(1); }, 3600); }
    var sx = null;
    deck.addEventListener('pointerdown', function(e){ sx = e.clientX; });
    deck.addEventListener('pointerup', function(e){
      if (sx === null) return; var dx = e.clientX - sx; sx = null;
      go(Math.abs(dx) > 40 ? (dx < 0 ? 1 : -1) : 1); auto();
    });
    lay(); auto();
  }

  /* 필터 */
  $$('.filters').forEach(function(f){
    var target = $(f.getAttribute('data-for'));
    f.addEventListener('click', function(e){
      var b = e.target.closest('button'); if (!b) return;
      $$('button', f).forEach(function(x){ x.setAttribute('aria-pressed', x === b); });
      var v = b.getAttribute('data-v');
      $$('[data-cat]', target).forEach(function(el){ el.classList.toggle('hide', v !== 'all' && el.getAttribute('data-cat').split(' ').indexOf(v) < 0); });
      $$('.yrh', target).forEach(function(h){
        var y = h.getAttribute('data-y'), any = $$('[data-y="' + y + '"][data-cat]:not(.hide)', target).length;
        h.style.display = any ? '' : 'none';
      });
    });
  });

  /* 갤러리 앨범: 고른 행사 사진만 불러옴 */
  var av = $('#albview');
  if (av){
    function route(){
      var h = decodeURIComponent(location.hash.slice(1)), hit = null;
      $$('.alb').forEach(function(s){ var on = s.getAttribute('data-alb') === h; s.hidden = !on; if (on){ hit = s; $$('img[data-src]', s).forEach(function(i){ i.src = i.getAttribute('data-src'); i.removeAttribute('data-src'); }); } });
      av.hidden = !!hit; if (hit) scrollTo(0, 0);
    }
    addEventListener('hashchange', route); route();
    $$('.alb-back').forEach(function(b){ b.addEventListener('click', function(){ history.back(); if (location.hash) location.hash = ''; }); });
  }

  /* 사진 크게 보기 */
  var lb = $('.lb');
  if (lb){
    var items = [], idx = 0, img = $('img', lb), cap = $('p', lb);
    function show(i){ var vis = items.filter(function(x){ return !x.classList.contains('hide') && !x.closest('[hidden]'); }); if (!vis.length) return;
      idx = (i + vis.length) % vis.length; var el = vis[idx]; img.src = el.getAttribute('data-full'); cap.textContent = el.getAttribute('data-cap') || ''; lb.classList.add('on'); document.body.style.overflow = 'hidden'; }
    items = $$('[data-full]');
    items.forEach(function(el){ el.addEventListener('click', function(){ var vis = items.filter(function(x){ return !x.classList.contains('hide') && !x.closest('[hidden]'); }); show(vis.indexOf(el)); }); });
    function close(){ lb.classList.remove('on'); document.body.style.overflow = ''; }
    $('.x', lb).onclick = close; $('.pv', lb).onclick = function(e){ e.stopPropagation(); show(idx - 1); }; $('.nx', lb).onclick = function(e){ e.stopPropagation(); show(idx + 1); };
    lb.addEventListener('click', function(e){ if (e.target === lb) close(); });
    var tx = null; lb.addEventListener('touchstart', function(e){ tx = e.touches[0].clientX; }, {passive:true});
    lb.addEventListener('touchend', function(e){ if (tx === null) return; var d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) show(idx + (d < 0 ? 1 : -1)); tx = null; });
    addEventListener('keydown', function(e){ if (!lb.classList.contains('on')) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowRight') show(idx + 1); if (e.key === 'ArrowLeft') show(idx - 1); });
  }

  /* 참여 제한 안내 팝업 */
  var pop = $('.pop');
  if (pop){
    var KEY = 'mh_rule_hide', today = new Date().toLocaleDateString('sv');
    function open(){ pop.classList.add('on'); document.body.style.overflow = 'hidden'; $('.pbox', pop).focus({preventScroll:true}); }
    function shut(){ if (!pop.classList.contains('on')) return; pop.classList.remove('on'); document.body.style.overflow = ''; dispatchEvent(new Event('mh:hello')); }
    $$('[data-close]', pop).forEach(function(b){ b.addEventListener('click', shut); });
    var t = $('[data-today]', pop); if (t) t.addEventListener('click', function(){ try{ localStorage.setItem(KEY, today); }catch(e){} shut(); });
    pop.addEventListener('click', function(e){ if (e.target === pop) shut(); });
    addEventListener('keydown', function(e){ if (e.key === 'Escape') shut(); });
    if (pop.hasAttribute('data-auto')){ var h = null; try{ h = localStorage.getItem(KEY); }catch(e){} if (h !== today) setTimeout(open, 900); }
  }
})();
