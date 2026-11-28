/* Tinxy Productions — shared interactions */
{
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const canHover = window.matchMedia('(hover: hover)').matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* year */
  $$('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

  /* header: scrolled state + mobile menu */
  const top = $('.top');
  if (top) {
    const onScroll = () => top.classList.toggle('scrolled', window.scrollY > 10);
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
    const burger = $('.burger', top);
    burger?.addEventListener('click', () => {
      const open = top.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && top.classList.contains('open')) { top.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); burger.focus(); }
    });
  }

  /* page transitions between internal pages */
  if (!reduced) {
    document.addEventListener('click', e => {
      const a = e.target.closest('a');
      if (!a || a.target === '_blank' || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin || url.pathname === location.pathname || a.hasAttribute('download')) return;
      e.preventDefault();
      document.body.classList.add('leaving');
      setTimeout(() => { location.href = url.href; }, 230);
    });
    window.addEventListener('pageshow', ev => { if (ev.persisted) document.body.classList.remove('leaving'); });
  }

  /* scroll reveal */
  const items = $$('.reveal');
  if (reduced || !('IntersectionObserver' in window)) items.forEach(el => el.classList.add('in'));
  else {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(el => io.observe(el));
  }

  /* 3D tilt on project previews */
  if (!reduced && canHover) {
    $$('.shot').forEach(card => {
      card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect();
        card.style.setProperty('--ry', (((e.clientX - r.left) / r.width - .5) * 10).toFixed(2) + 'deg');
        card.style.setProperty('--rx', (-((e.clientY - r.top) / r.height - .5) * 8).toFixed(2) + 'deg');
      });
      card.addEventListener('pointerleave', () => { card.style.setProperty('--ry', '0deg'); card.style.setProperty('--rx', '0deg'); });
    });
    /* spotlight on service cards */
    $$('.svc').forEach(card => {
      card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        card.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
    });
  }

  /* team toggles: professional vs specialist */
  $$('.teams').forEach(box => {
    const tabs = $$('[role=tab]', box);
    const pill = $('.pill', box);
    const select = tab => {
      tabs.forEach(t => {
        const on = t === tab;
        t.setAttribute('aria-selected', on);
        t.tabIndex = on ? 0 : -1;
        $('#' + t.getAttribute('aria-controls')).hidden = !on;
      });
      if (pill) { pill.style.width = tab.offsetWidth + 'px'; pill.style.transform = `translateX(${tab.offsetLeft - 5}px)`; }
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t));
      t.addEventListener('keydown', e => {
        if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
          const n = tabs[(i + (e.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length];
          n.focus(); select(n);
        }
      });
    });
    const start = tabs.find(t => t.getAttribute('aria-selected') === 'true') || tabs[0];
    requestAnimationFrame(() => select(start));
    window.addEventListener('resize', () => select(tabs.find(t => t.getAttribute('aria-selected') === 'true')));
  });

  /* work filters */
  const filters = $('.filters');
  if (filters) {
    filters.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('button', filters).forEach(x => x.setAttribute('aria-pressed', x === b));
      const f = b.dataset.f;
      $$('.project').forEach(p => p.classList.toggle('hide', f !== 'all' && !p.dataset.cat.split(' ').includes(f)));
    });
  }

  /* video editor mock */
  const ed = $('#editor');
  if (ed) {
    const scenes = [
      { at: 0,   bg: 'linear-gradient(150deg,#2F45FF,#1A238F)', text: 'Hook: the first 2 seconds', cap: 'Wait for it…' },
      { at: .18, bg: 'linear-gradient(150deg,#121327,#3A3D5C)', text: 'Jump cut to the guest',     cap: '"I nearly quit"' },
      { at: .38, bg: 'linear-gradient(150deg,#8A4BFF,#4B1FB8)', text: 'Punch-in zoom',            cap: 'then THIS happened' },
      { at: .58, bg: 'linear-gradient(150deg,#FF5A4E,#C72F5C)', text: 'B-roll and sound effect',   cap: 'the turning point' },
      { at: .8,  bg: 'linear-gradient(150deg,#FFB020,#FF6A3D)', text: 'Payoff and call to action', cap: 'Follow for part 2' }
    ];
    const viewer = $('.viewer', ed), scene = $('.scene', ed), cap = $('.caption', ed), tc = $('.tc', ed);
    const tl = $('.timeline', ed), play = $('.play', ed);
    const total = 30;
    let p = 0, playing = false, last = 0, current = -1;
    const fmt = s => '0:' + String(Math.floor(s)).padStart(2, '0') + ' / 0:30';
    const render = () => {
      tl.style.setProperty('--p', p);
      tc.textContent = fmt(p * total);
      let i = 0; scenes.forEach((s, k) => { if (p >= s.at) i = k; });
      if (i !== current) {
        current = i;
        viewer.style.background = scenes[i].bg;
        scene.textContent = scenes[i].text;
        cap.textContent = scenes[i].cap;
      }
    };
    const icon = on => play.innerHTML = on
      ? '<svg width="18" height="18" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><rect x="5" y="4" width="5" height="16" rx="1"/><rect x="14" y="4" width="5" height="16" rx="1"/></svg>'
      : '<svg width="18" height="18" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>';
    const tick = t => {
      if (!playing) return;
      const dt = last ? (t - last) / 1000 : 0; last = t;
      p += dt / 12; if (p >= 1) p = 0;
      render(); requestAnimationFrame(tick);
    };
    const setPlay = on => {
      playing = on; last = 0; icon(on);
      play.setAttribute('aria-label', on ? 'Pause preview' : 'Play preview');
      if (on) requestAnimationFrame(tick);
    };
    play.addEventListener('click', () => setPlay(!playing));
    const scrub = e => {
      const r = tl.getBoundingClientRect();
      const pad = parseFloat(getComputedStyle(tl).paddingLeft), padR = parseFloat(getComputedStyle(tl).paddingRight);
      p = Math.min(1, Math.max(0, (e.clientX - r.left - pad) / (r.width - pad - padR)));
      render();
    };
    tl.addEventListener('pointerdown', e => { setPlay(false); tl.setPointerCapture(e.pointerId); scrub(e); tl.onpointermove = scrub; });
    tl.addEventListener('pointerup', () => { tl.onpointermove = null; });
    tl.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); setPlay(false); p = Math.min(1, Math.max(0, p + (e.key === 'ArrowRight' ? .02 : -.02))); render(); }
      if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); setPlay(!playing); }
    });
    render(); icon(false);
    if (!reduced) {
      const vio = new IntersectionObserver(en => { if (en[0].isIntersecting) { setPlay(true); vio.disconnect(); } }, { threshold: .5 });
      vio.observe(ed);
    }
  }

  /* content idea generator */
  const gen = $('#gen');
  if (gen) {
    const ideas = {
      cafe: [
        ['Make the signature dish', 'Close-up, start to finish, no talking. Let the sizzle and the pour do the work.'],
        ['Guess the price', 'Hold up an order and ask customers to guess the total. Comments do the rest.'],
        ['Regulars of the week', 'Ask a regular what they always order and why. People love seeing their local.'],
        ['Opening up at 7am', 'The quiet bit before the doors open: lights on, coffee machine warming up.'],
        ['One thing we never skip', 'The little detail that makes yours different, explained in 20 seconds.'],
        ['Staff pick vs best seller', 'Two team members go head to head. Ask viewers to vote.']
      ],
      trades: [
        ['Before and after', 'The same angle, start and finish. Nothing beats a clean transformation.'],
        ['Is this a bodge?', 'Show a problem you found on a job and explain what should have been done.'],
        ['Day in the van', 'Morning start to last job. Shows you turn up, which is what customers worry about.'],
        ['Tool you can\'t live without', 'A quick one-minute review. Gets saved and shared by other trades.'],
        ['Cost explained', 'Why a job costs what it does, in plain numbers. Builds trust before the quote.'],
        ['Answer a customer question', 'Take a real question you get every week and answer it on camera.']
      ],
      transport: [
        ['Airport run in 30 seconds', 'Pick-up, bags, motorway, drop-off. Shows how easy the booking is.'],
        ['Inside the car', 'A slow walk-around of the vehicle: seats, space, charging, cleanliness.'],
        ['Pet passenger', 'A happy dog on its way to the vet or groomer. Pet content always travels.'],
        ['Late-night pick-up', 'What a 3am job looks like and why booking ahead matters.'],
        ['Local landmarks', 'Driving past places locals know, with a fact about each one.'],
        ['What to expect when you book', 'Walk through the booking step by step so first-timers feel sure.']
      ],
      salon: [
        ['Transformation reveal', 'Start with the before, cut to the spin and the finished look.'],
        ['Client said, I did', 'Show the inspiration picture, then what you actually created.'],
        ['Myth or fact', 'Bust one common beauty myth per video. Easy to make into a series.'],
        ['Product I\'d never use', 'An honest take. Opinions get people commenting.'],
        ['Satisfying close-up', 'Blending, cutting, polishing. No talking, just texture and sound.'],
        ['Meet the team', 'One stylist, three quick questions, their best work.']
      ],
      creator: [
        ['Best moment of the week', 'The one clip that made chat lose it, captioned and cut tight.'],
        ['Stream setup tour', 'What you use and why. Gets saved by people building their own.'],
        ['Reacting to comments', 'Read out the funniest or harshest comments from last week.'],
        ['Behind the stream', 'What happens before you go live. Shows the work people don\'t see.'],
        ['Countdown to a big stream', 'A short teaser that tells people when and why to tune in.'],
        ['Community shout-outs', 'Feature fans and regulars. Makes people want to be in the next one.']
      ],
      shop: [
        ['New in this week', 'Fast cuts of everything that just landed, with prices on screen.'],
        ['Pack an order with me', 'Calm, satisfying and shows the care that goes into every parcel.'],
        ['Three ways to use it', 'One product, three uses. Answers questions before they\'re asked.'],
        ['Under £20 picks', 'A simple round-up that people save for gift ideas.'],
        ['Customer favourite', 'Show the product with a real review read out loud.'],
        ['Shop in 15 seconds', 'A walk through the door to the till so people know what to expect.']
      ]
    };
    const formats = {
      short: { label: 'TikTok / Reels / Shorts', len: '15–45 sec vertical' },
      youtube: { label: 'YouTube', len: '6–12 min, chaptered' },
      insta: { label: 'Instagram feed', len: 'Carousel of 5–8 slides' }
    };
    let biz = 'cafe', plat = 'short', offset = 0;
    const list = $('#idea-list');
    const show = () => {
      const pool = ideas[biz];
      const pick = [0, 1, 2].map(k => pool[(offset + k) % pool.length]);
      list.innerHTML = pick.map((it, k) => `<li class="idea" style="--i:${k}"><span class="n">${k + 1}</span><div><h3>${it[0]}</h3><p>${it[1]}</p><span class="fmt">${formats[plat].label} · ${formats[plat].len}</span></div></li>`).join('');
    };
    const bind = (sel, set) => $(sel).addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('button', $(sel)).forEach(x => x.setAttribute('aria-pressed', x === b));
      set(b.dataset.v); offset = 0; show();
    });
    bind('#biz', v => biz = v);
    bind('#plat', v => plat = v);
    $('#shuffle').addEventListener('click', () => { offset = (offset + 3) % 6; show(); });
    show();
  }

  /* device switcher */
  const dev = $('#devices');
  if (dev) {
    const frame = $('#frame');
    dev.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('button', dev).forEach(x => x.setAttribute('aria-pressed', x === b));
      frame.className = 'frame ' + b.dataset.v;
    });
  }

  /* production set builder */
  const plan = $('#plan');
  if (plan) {
    const kit = {
      backdrop: { x: 300, y: 36,  w: 360, h: 18, shape: 'rect', c: '#3A3D5C', label: '' },
      table:    { x: 300, y: 190, w: 170, h: 70, shape: 'rect', c: '#2A2C40', label: 'Desk' },
      host:     { x: 245, y: 140, r: 22, c: '#FFFFFF', label: 'Host', above: true },
      guest:    { x: 355, y: 140, r: 22, c: '#FFFFFF', label: 'Guest', above: true },
      solo:     { x: 300, y: 130, r: 24, c: '#FFFFFF', label: 'You', above: true },
      product:  { x: 300, y: 175, w: 50, h: 50, shape: 'rect', c: '#FFB020', label: 'Product' },
      camA:     { x: 300, y: 330, w: 46, h: 30, shape: 'rect', c: '#2F45FF', label: 'Camera A' },
      camB:     { x: 140, y: 290, w: 40, h: 26, shape: 'rect', c: '#2F45FF', label: 'Camera B' },
      camC:     { x: 460, y: 290, w: 40, h: 26, shape: 'rect', c: '#2F45FF', label: 'Camera C' },
      key:      { x: 120, y: 120, r: 20, c: '#FFD447', label: 'Key light' },
      fill:     { x: 480, y: 120, r: 16, c: '#FFE9A8', label: 'Fill light' },
      back:     { x: 470, y: 60,  r: 13, c: '#FF5A4E', label: 'Back light' },
      mic1:     { x: 245, y: 178, r: 9,  c: '#1FAA74', label: '' },
      mic2:     { x: 355, y: 178, r: 9,  c: '#1FAA74', label: '' },
      micSolo:  { x: 300, y: 165, r: 9,  c: '#1FAA74', label: 'Mic' },
      monitor:  { x: 300, y: 240, w: 80, h: 10, shape: 'rect', c: '#8A4BFF', label: 'Monitor' },
      pc:       { x: 500, y: 330, w: 50, h: 34, shape: 'rect', c: '#8A4BFF', label: 'Stream PC' }
    };
    const setups = {
      podcast: {
        on: ['backdrop', 'table', 'host', 'guest', 'camA', 'camB', 'camC', 'key', 'fill', 'back', 'mic1', 'mic2'],
        list: [
          ['camA', 'Three cameras', 'A wide shot plus a close-up on each person, so the edit can cut on every reaction.'],
          ['mic1', 'Two dynamic mics on arms', 'One per person, close to the mouth. Cuts out room echo.'],
          ['key', 'Key and fill lights', 'Soft light from both sides keeps faces even on every camera.'],
          ['back', 'Back light', 'Separates you from the background so the shot doesn\'t look flat.'],
          ['backdrop', 'Branded backdrop', 'Shelving, neon or a logo wall so clips are recognisable instantly.']
        ]
      },
      talking: {
        on: ['backdrop', 'solo', 'camA', 'key', 'fill', 'back', 'micSolo'],
        list: [
          ['camA', 'One camera at eye level', 'Shot in 4K so it can be cropped to vertical for Shorts and Reels.'],
          ['micSolo', 'Lapel or shotgun mic', 'Clean voice without a mic in shot.'],
          ['key', 'Key light at 45°', 'The main light, slightly to one side, for shape and depth.'],
          ['fill', 'Fill light', 'Lifts the shadows on the other side of your face.'],
          ['back', 'Back light', 'A rim of light on hair and shoulders.']
        ]
      },
      product: {
        on: ['backdrop', 'table', 'product', 'camA', 'camB', 'key', 'fill', 'back'],
        list: [
          ['product', 'Product on a turntable', 'Clean, repeatable spins for adverts and listings.'],
          ['camA', 'Main camera', 'Locked off for the hero shot.'],
          ['camB', 'Second camera', 'Close-up detail shots from a low angle.'],
          ['key', 'Large softbox', 'Wraps soft light around the product with no harsh glare.'],
          ['back', 'Coloured back light', 'Brand colour on the background for instant recognition.']
        ]
      },
      stream: {
        on: ['backdrop', 'table', 'solo', 'camA', 'key', 'fill', 'back', 'micSolo', 'monitor', 'pc'],
        list: [
          ['pc', 'Stream PC and capture', 'Runs OBS, overlays and alerts without dropping frames.'],
          ['camA', 'Face camera', 'Mirrorless or webcam, set to the right exposure for the room.'],
          ['micSolo', 'Broadcast mic', 'Rich voice that cuts through game audio.'],
          ['monitor', 'Second monitor', 'Chat and alerts in view without looking away from camera.'],
          ['back', 'RGB back light', 'Colours that match your brand and your overlays.']
        ]
      }
    };
    const svgNS = 'http://www.w3.org/2000/svg';
    const svg = $('svg', plan);
    Object.entries(kit).forEach(([id, k]) => {
      const g = document.createElementNS(svgNS, 'g');
      g.setAttribute('class', 'kit'); g.dataset.id = id;
      let shape;
      if (k.shape === 'rect') {
        shape = document.createElementNS(svgNS, 'rect');
        shape.setAttribute('x', k.x - k.w / 2); shape.setAttribute('y', k.y - k.h / 2);
        shape.setAttribute('width', k.w); shape.setAttribute('height', k.h); shape.setAttribute('rx', 6);
      } else {
        shape = document.createElementNS(svgNS, 'circle');
        shape.setAttribute('cx', k.x); shape.setAttribute('cy', k.y); shape.setAttribute('r', k.r);
      }
      shape.setAttribute('fill', k.c);
      g.appendChild(shape);
      if (k.label) {
        const t = document.createElementNS(svgNS, 'text');
        const off = k.shape === 'rect' ? k.h / 2 + 18 : k.r + 18;
        t.setAttribute('x', k.x); t.setAttribute('y', k.above ? k.y - k.r - 8 : k.y + off); t.setAttribute('text-anchor', 'middle');
        t.textContent = k.label;
        g.appendChild(t);
      }
      svg.appendChild(g);
    });
    const list = $('#kitlist');
    const pick = name => {
      const s = setups[name];
      $$('.kit', svg).forEach(g => g.classList.toggle('off', !s.on.includes(g.dataset.id)));
      list.innerHTML = s.list.map(([id, t, d]) => `<li data-id="${id}"><span class="dot" style="background:${kit[id].c}"></span><div><b>${t}</b><span>${d}</span></div></li>`).join('');
    };
    const hot = (id, on) => {
      const g = $(`.kit[data-id="${id}"]`, svg); if (g) g.classList.toggle('hot', on);
      // pair the matching items so both mics / cameras light up together
      if (id === 'mic1') { const g2 = $('.kit[data-id="mic2"]', svg); g2 && g2.classList.toggle('hot', on); }
      if (id === 'camA') ['camB', 'camC'].forEach(c => { if (setupNow === 'podcast') { const g2 = $(`.kit[data-id="${c}"]`, svg); g2 && g2.classList.toggle('hot', on); } });
    };
    let setupNow = 'podcast';
    list.addEventListener('pointerover', e => { const li = e.target.closest('li'); if (li) { $$('li', list).forEach(x => x.classList.toggle('hot', x === li)); $$('.kit', svg).forEach(g => g.classList.remove('hot')); hot(li.dataset.id, true); } });
    list.addEventListener('pointerleave', () => { $$('li', list).forEach(x => x.classList.remove('hot')); $$('.kit', svg).forEach(g => g.classList.remove('hot')); });
    $('#setups').addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('button', $('#setups')).forEach(x => x.setAttribute('aria-pressed', x === b));
      setupNow = b.dataset.v; pick(setupNow);
    });
    pick(setupNow);
  }

  /* enquiry form: opens the visitor's email app with everything filled in */
  const form = $('#enquiry');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const d = new FormData(form);
      const services = d.getAll('service').join(', ') || 'Not sure yet';
      const body = `Name: ${d.get('name')}\nBusiness: ${d.get('business') || '-'}\nInterested in: ${services}\n\n${d.get('message')}`;
      const href = `mailto:tinxyproductionsltd@outlook.com?subject=${encodeURIComponent('Website enquiry from ' + d.get('name'))}&body=${encodeURIComponent(body)}`;
      $('#form-msg').textContent = 'Your email app should open with your message ready to send. If it doesn\'t, email tinxyproductionsltd@outlook.com directly.';
      location.href = href;
    });
  }
}
