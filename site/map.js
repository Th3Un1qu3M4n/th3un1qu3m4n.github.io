(() => {
  const map = document.querySelector('.map');
  const svg = map.querySelector('.links');
  const doms = [...map.querySelectorAll('.dom')];
  const projs = [...map.querySelectorAll('.proj')];
  const reset = map.querySelector('.reset');
  const NS = 'http://www.w3.org/2000/svg';
  let pinned = null;
  let drawn = false;

  function draw() {
    svg.innerHTML = '';
    if (getComputedStyle(svg).display === 'none') return;
    const box = map.getBoundingClientRect();
    let i = 0;
    projs.forEach(p => {
      const pr = p.getBoundingClientRect();
      p.dataset.d.split(' ').forEach(d => {
        const dom = map.querySelector(`.dom[data-d="${d}"]`);
        const dr = dom.getBoundingClientRect();
        const x1 = dr.right - box.left, y1 = dr.top + dr.height / 2 - box.top;
        const x2 = pr.left - box.left, y2 = pr.top + pr.height / 2 - box.top;
        const mx = (x1 + x2) / 2;
        const path = document.createElementNS(NS, 'path');
        path.setAttribute('d', `M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2},${y2}`);
        path.setAttribute('class', 'lk');
        path.dataset.d = d;
        path.dataset.p = p.dataset.p;
        svg.appendChild(path);
        if (!drawn) {
          path.style.setProperty('--len', path.getTotalLength());
          path.style.setProperty('--delay', `${i * 18}ms`);
        }
        i++;
      });
    });
    if (!drawn) {
      map.classList.add('drawing');
      setTimeout(() => map.classList.remove('drawing'), 1600 + i * 18);
      drawn = true;
    }
    apply(pinned);
  }

  function apply(state) {
    const on = state || {};
    map.classList.toggle('filtering', !!state);
    doms.forEach(b => b.classList.toggle('on', !!state && (on.d ? b.dataset.d === on.d : (on.ds || []).includes(b.dataset.d))));
    projs.forEach(b => b.classList.toggle('on', !!state && (on.d ? b.dataset.d.split(' ').includes(on.d) : b.dataset.p === on.p)));
    svg.querySelectorAll('.lk').forEach(l => l.classList.toggle('on', !!state && (on.d ? l.dataset.d === on.d : l.dataset.p === on.p)));
    doms.forEach(b => b.setAttribute('aria-pressed', pinned && pinned.d === b.dataset.d ? 'true' : 'false'));
    reset.hidden = !pinned;
  }

  doms.forEach(b => {
    const d = b.dataset.d;
    b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && !pinned) apply({ d }); });
    b.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') apply(pinned); });
    b.addEventListener('click', () => { pinned = pinned && pinned.d === d ? null : { d }; apply(pinned); });
  });
  projs.forEach(b => {
    const p = b.dataset.p, ds = b.dataset.d.split(' ');
    b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && !pinned) apply({ p, ds }); });
    b.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') apply(pinned); });
    b.addEventListener('click', () => {
      const dlg = document.getElementById('dlg-' + p);
      if (dlg && dlg.showModal) { dlg.dataset.opener = p; dlg.showModal(); }
    });
  });
  reset.addEventListener('click', () => { pinned = null; apply(null); });

  document.querySelectorAll('dialog.panel').forEach(dlg => {
    dlg.querySelector('[data-close]').addEventListener('click', () => dlg.close());
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', () => {
      const b = map.querySelector(`.proj[data-p="${dlg.dataset.opener}"]`);
      if (b) b.focus();
    });
  });

  let t;
  window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(draw, 120); });
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(draw);
})();
