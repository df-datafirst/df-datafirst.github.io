{
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded','false'); } });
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
  const bar = document.querySelector('.tabs');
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
  }
}
