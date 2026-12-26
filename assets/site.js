{
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', (e) => { const a = e.target.closest('a'); if (a) { nav.classList.remove('open'); btn.setAttribute('aria-expanded','false'); if (a.closest('.sub')) a.blur(); } });
  }
  // D-day badges: data-deadline="2026-12-23T23:59" (local time)
  const today = new Date();
  const startOf = (d) => new Date(d.getFullYear(), d.getMonth(), d.getDate());
  for (const el of document.querySelectorAll('[data-deadline]')) {
    const [d, t] = el.dataset.deadline.split('T');
    const [y, m, day] = d.split('-').map(Number);
    const [hh, mm] = (t || '23:59').split(':').map(Number);
    const end = new Date(y, m - 1, day, hh, mm);
    if (today > end) { el.textContent = '모집 마감'; el.classList.add('closed'); continue; }
    const diff = Math.round((startOf(end) - startOf(today)) / 86400000);
    el.textContent = diff === 0 ? 'D-DAY' : 'D-' + diff;
  }
  // highlight the current week in the schedule
  for (const tr of document.querySelectorAll('tr[data-from]')) {
    const p = (s) => { const [y,m,d] = s.split('-').map(Number); return new Date(y, m-1, d); };
    const from = p(tr.dataset.from), to = p(tr.dataset.to);
    const now = startOf(today);
    if (now >= from && now <= to) tr.classList.add('present');
  }

  // tabs: one panel at a time, plain #name in the URL
  const bar = document.querySelector('.tabs[role=tablist]');
  if (bar) {
    const btns = [...bar.querySelectorAll('button')];
    const show = (id, push) => {
      if (!btns.some(b => b.getAttribute('aria-controls') === id)) id = btns[0].getAttribute('aria-controls');
      for (const b of btns) {
        const on = b.getAttribute('aria-controls') === id;
        b.setAttribute('aria-selected', on ? 'true' : 'false');
        document.getElementById(b.getAttribute('aria-controls')).hidden = !on;
        if (on) b.scrollIntoView({block:'nearest', inline:'nearest'});
      }
      if (push) { try { history.replaceState(null, '', '#' + id); } catch (e) {} window.scrollTo({top:0}); }
    };
    btns.forEach(b => b.addEventListener('click', () => show(b.getAttribute('aria-controls'), true)));
    bar.addEventListener('keydown', (e) => {
      const i = btns.indexOf(document.activeElement); if (i < 0) return;
      const n = e.key === 'ArrowRight' ? i + 1 : e.key === 'ArrowLeft' ? i - 1 : -1;
      if (n >= 0 && n < btns.length) { btns[n].focus(); show(btns[n].getAttribute('aria-controls'), true); }
    });
    show(location.hash.slice(1), false);
    window.addEventListener('hashchange', () => show(location.hash.slice(1), false));
  }

  // slide decks: swipe, buttons, arrow keys
  for (const deck of document.querySelectorAll('.deck')) {
    const track = deck.querySelector('.deck-track');
    const n = +deck.dataset.n;
    const cnt = deck.querySelector('.deck-count b');
    const prev = deck.querySelector('.prev'), next = deck.querySelector('.next');
    const idx = () => Math.round(track.scrollLeft / track.clientWidth);
    const go = (i) => { i = Math.max(0, Math.min(n - 1, i)); track.scrollTo({left: i * track.clientWidth, behavior: 'smooth'}); };
    const upd = () => { const i = idx(); cnt.textContent = i + 1; prev.disabled = i === 0; next.disabled = i === n - 1; };
    prev.addEventListener('click', () => go(idx() - 1));
    next.addEventListener('click', () => go(idx() + 1));
    track.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') { e.preventDefault(); go(idx() + 1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(idx() - 1); } });
    let t; track.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(upd, 60); }, {passive: true});
    upd();
    const imgs = [...track.querySelectorAll('img')];
    deck.querySelector('.zoom').addEventListener('click', () => lightbox(imgs, idx(), go));
    imgs.forEach((im, i) => { im.style.cursor = 'zoom-in'; im.addEventListener('click', () => lightbox(imgs, i, go)); });
  }
  for (const shot of document.querySelectorAll('.shot')) {
    const im = shot.querySelector('img'), b = shot.querySelector('.zoom');
    if (!im || !b) continue;
    im.style.cursor = 'zoom-in';
    const open = () => lightbox([im], 0);
    im.addEventListener('click', open); b.addEventListener('click', open);
  }

  // season flow: highlight the current season by date (편의상 월 기준 자동 전환: 겨울 12~2 · 봄 3~5 · 여름 6~8 · 가을 9~11)
  const sf = document.getElementById('seasons');
  if (sf) {
    const N = [['겨울', '12~2월'], ['봄', '3~5월'], ['여름', '6~8월'], ['가을', '9~11월']];
    const d = new Date(), m = d.getMonth() + 1;
    const y = m === 12 ? d.getFullYear() + 1 : d.getFullYear();
    const cur = m === 12 || m <= 2 ? 0 : m <= 5 ? 1 : m <= 8 ? 2 : 3;
    const chip = (yy, k, c) => '<div class="ss' + (c ? ' ' + c : '') + '"><b>' + yy + ' ' + N[k][0] + '</b></div>';
    const arr = '<i class="arr" aria-hidden="true"></i>';
    const row = [0, 1, 2, 3].map(k => chip(y, k, k === cur ? 'now' : k < cur ? 'past' : '')).join(arr);
    sf.innerHTML = chip(y - 1, 3, 'past') + arr + '<div class="ss-year"><p class="ss-label">DF의 ' + y + '년</p><div class="ss-row">' + row + '</div></div>' + arr + chip(y + 1, 0, '');
  }

  // club page: highlight the section in view on the sticky jump bar
  const jb = document.querySelector('.jumpbar');
  if (jb) {
    const links = [...jb.querySelectorAll('a')];
    const secs = links.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
    const mark = () => {
      let cur = secs[0];
      const line = jb.getBoundingClientRect().bottom + 140;
      for (const s of secs) if (s.getBoundingClientRect().top <= line) cur = s;
      const atEnd = innerHeight + scrollY >= document.documentElement.scrollHeight - 8;
      if (atEnd && jb.dataset.clicked) cur = document.getElementById(jb.dataset.clicked) || cur;
      links.forEach(a => {
        const on = a.getAttribute('href') === '#' + cur.id;
        if (on) { a.setAttribute('aria-current', 'true'); if (a.scrollIntoView && jb.dataset.last !== cur.id) { a.parentElement.scrollTo({ left: a.offsetLeft - 16, behavior: 'smooth' }); jb.dataset.last = cur.id; } }
        else a.removeAttribute('aria-current');
      });
    };
    links.forEach(a => a.addEventListener('click', () => { jb.dataset.clicked = a.getAttribute('href').slice(1); setTimeout(mark, 600); }));
    addEventListener('scroll', mark, { passive: true }); mark();
  }

  // fullscreen viewer
  function lightbox(imgs, start, sync) {
    const n = imgs.length; let i = start;
    const lb = document.createElement('div');
    lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', '크게 보기');
    lb.innerHTML = '<div class="lb-stage"><img alt=""></div>' +
      '<button type="button" class="lb-close" aria-label="닫기">✕</button><p class="lb-hint">휴대폰을 가로로 돌리면 더 크게 볼 수 있습니다</p>' +
      (n > 1 ? '<button type="button" class="lb-prev" aria-label="이전 장">‹</button><button type="button" class="lb-next" aria-label="다음 장">›</button><div class="lb-count"></div>' : '');
    const pic = lb.querySelector('img'), count = lb.querySelector('.lb-count');
    const bp = lb.querySelector('.lb-prev'), bn = lb.querySelector('.lb-next');
    const show = (k) => {
      i = Math.max(0, Math.min(n - 1, k));
      pic.src = imgs[i].currentSrc || imgs[i].src; pic.alt = imgs[i].alt;
      if (count) count.textContent = (i + 1) + ' / ' + n;
      if (bp) { bp.disabled = i === 0; bn.disabled = i === n - 1; }
    };
    const close = () => {
      document.removeEventListener('keydown', key); lb.remove(); document.documentElement.classList.remove('lb-open');
      if (sync) sync(i);
    };
    const key = (e) => {
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowRight') show(i + 1);
      else if (e.key === 'ArrowLeft') show(i - 1);
    };
    lb.querySelector('.lb-close').addEventListener('click', close);
    if (bp) { bp.addEventListener('click', () => show(i - 1)); bn.addEventListener('click', () => show(i + 1)); }
    lb.addEventListener('click', (e) => { if (e.target === lb || e.target.classList.contains('lb-stage')) close(); });
    let x0 = null;
    lb.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, {passive: true});
    lb.addEventListener('touchend', (e) => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1)); x0 = null; });
    document.addEventListener('keydown', key);
    document.body.appendChild(lb); document.documentElement.classList.add('lb-open');
    show(i); lb.querySelector('.lb-close').focus();
  }
}

// Q&A: opening one answer closes the others
document.querySelectorAll('.faq').forEach(faq => faq.querySelectorAll('details').forEach(d => d.addEventListener('toggle', () => {
  if (!d.open) return;
  faq.querySelectorAll('details[open]').forEach(o => { if (o !== d) o.open = false; });
})));

// recruitment schedule: switch statuses by date (KST) in the visitor's browser
(function () {
  var now = Date.now(), t = function (x) { return x ? Date.parse(x) : null; };
  document.querySelectorAll('[data-show-from],[data-show-to]').forEach(function (el) {
    var f = t(el.dataset.showFrom), to = t(el.dataset.showTo);
    el.hidden = !((f === null || now >= f) && (to === null || now <= to));
  });
  document.querySelectorAll('.steps.tl li[data-to]').forEach(function (li) {
    var f = t(li.dataset.from), to = t(li.dataset.to);
    var st = now > to ? 'done' : ((f === null || now >= f) ? 'hot' : '');
    li.className = st;
    var b = li.querySelector('b'); if (!b) return;
    b.querySelectorAll('.live,.tag-done').forEach(function (x) { x.remove(); });
    var label = st === 'hot' ? li.dataset.live : st === 'done' ? li.dataset.done : '';
    if (label) { var s = document.createElement('span'); s.className = st === 'hot' ? 'live' : 'tag-done'; s.textContent = label; b.appendChild(document.createTextNode(' ')); b.appendChild(s); }
  });
})();
