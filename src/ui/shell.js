// Struttura dell'app: barra HUD, navigazione, modali e notifiche.
import { getSave, subscribe } from '../game/store.js';
import { liveStreak, playerLevel, xpForLevel } from '../game/rules.js';
import { PV, PET } from '../game/config.js';
import { activeBoost, activePet } from '../game/pets.js';
import { sprite } from '../art/sprites.js';
import { avatarCanvas } from '../art/avatar.js';
import { esc } from './markdown.js';
import { sfx } from '../audio/sfx.js';
import { APP_NAME } from '../config.js';
import { isTouch } from './device.js';

const NAV = [
  { href: '#/', label: 'Mondi', icon: 'globe', match: /^#\/(mondo|livello)?/ },
  { href: '#/ripasso', label: 'Ripasso', icon: 'brain', match: /^#\/ripasso/ },
  { href: '#/profilo', label: 'Profilo', icon: 'star', match: /^#\/profilo/ },
  { href: '#/pet', label: 'Pet', icon: 'gem', match: /^#\/pet/ },
  { href: '#/negozio', label: 'Negozio', icon: 'bag', match: /^#\/negozio/ },
  { href: '#/impostazioni', label: 'Opzioni', icon: 'sound', match: /^#\/impostazioni/ },
];

export function mountShell(root) {
  root.innerHTML = `
    <header class="hud" role="banner">
      <a class="logo" href="#/" aria-label="${APP_NAME}: torna ai mondi">${sprite('play', { size: 14 })}<span class="name">${APP_NAME}</span><span class="cursor">_</span></a>
      <nav aria-label="Navigazione principale">${NAV.map((n) => `<a href="${n.href}" data-nav="${n.href}">${n.label}</a>`).join('')}</nav>
      <div class="stats" aria-live="polite"></div>
    </header>
    <main id="main" tabindex="-1"></main>
    <nav class="bottom-nav" aria-label="Navigazione">${NAV.map((n) => `<a href="${n.href}" data-nav="${n.href}">${sprite(n.icon, { size: 18 })}${n.label}</a>`).join('')}</nav>
    <div class="toasts" role="status" aria-live="polite"></div>`;
  const renderStats = () => {
    const s = getSave();
    const lvl = playerLevel(s.xp);
    const next = xpForLevel(lvl + 1);
    const pv = s.fight ? s.fight.pv : s.pv ?? PV.max;
    const pct = Math.round((pv / PV.max) * 100);
    const boost = activeBoost(s);
    const pet = activePet(s);
    const el = root.querySelector('.hud .stats');
    el.innerHTML = `
      <span class="stat" title="Serie giornaliera">${sprite('flame', { size: 16 })}${liveStreak(s)}</span>
      <span class="stat xp" title="Livello ${lvl} · ${s.xp}/${next} XP">LV${lvl} <small class="muted">${s.xp}xp</small></span>
      <span class="stat" title="Punti da spendere nel negozio">${sprite('coin', { size: 16 })}${s.wallet ?? 0}</span>
      ${boost ? `<span class="stat boost" title="Boost di esperienza attivo">XP×${String(boost.mult).replace('.', ',')} <small class="muted">${Math.max(1, Math.ceil((boost.until - Date.now()) / 60000))}m</small></span>` : ''}
      ${pet ? `<a class="stat" href="#/pet" title="Pet attivo: ${esc(pet.name)}">🐾<small class="pet-name">${esc(pet.name)}</small></a>` : ''}
      <span class="stat pv-hud" title="Punti vita${s.fight ? ' (boss fight in corso)' : ''}: ${pv}/${PV.max}" aria-label="PV ${pv} su ${PV.max}">PV<span class="pv-mini"><span style="width:${pct}%"></span></span><small>${pv}</small></span>
      <a href="#/profilo" class="mini-avatar-link" aria-label="Profilo"></a>`;
    const c = avatarCanvas(s.profile.avatar, 2, 'mini-avatar');
    el.querySelector('.mini-avatar-link').appendChild(c);
    document.body.classList.toggle('no-anim', !s.settings.animations);
    document.documentElement.style.setProperty('--ui-zoom', String(s.settings.uiScale || 1));
    const fs = s.settings.fontSize || 15;
    // su telefono e tablet mai sotto i 16px: Safari su iPhone altrimenti ingrandisce la pagina quando scrivi
    document.documentElement.style.setProperty('--code-size', `${isTouch() ? Math.max(16, fs) : fs}px`);
  };
  renderStats();
  subscribe(renderStats);
  setInterval(renderStats, 60000);
  const markNav = () => {
    const h = location.hash || '#/';
    root.querySelectorAll('[data-nav]').forEach((a) => {
      const n = NAV.find((x) => x.href === a.dataset.nav);
      const active = n.href === '#/' ? !/^#\/(ripasso|profilo|pet|negozio|impostazioni)/.test(h) : n.match.test(h);
      a.classList.toggle('active', active);
      if (active) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
  };
  window.addEventListener('hashchange', markNav);
  markNav();
  return root.querySelector('#main');
}

export function toast(html, { icon = 'star', ms = 3200 } = {}) {
  const box = document.querySelector('.toasts');
  if (!box) return;
  const t = document.createElement('div');
  t.className = 'toast';
  t.innerHTML = `${sprite(icon, { size: 22 })}<div>${html}</div>`;
  box.appendChild(t);
  setTimeout(() => t.remove(), ms);
}

export function modal(html, { onClose, label = 'Finestra' } = {}) {
  const back = document.createElement('div');
  back.className = 'modal-back';
  back.innerHTML = `<div class="modal panel" role="dialog" aria-modal="true" aria-label="${esc(label)}">${html}</div>`;
  const prev = document.activeElement;
  const close = () => {
    back.remove();
    document.removeEventListener('keydown', onKey);
    prev?.focus?.();
    onClose?.();
  };
  const onKey = (e) => {
    if (e.key === 'Escape') close();
  };
  document.addEventListener('keydown', onKey);
  back.addEventListener('click', (e) => {
    if (e.target === back) close();
  });
  document.body.appendChild(back);
  const f = back.querySelector('button, a, input');
  f?.focus();
  return { el: back.querySelector('.modal'), close };
}

export function confirmBox(text, { ok = 'Sì', cancel = 'Annulla' } = {}) {
  return new Promise((resolve) => {
    let answered = false;
    const m = modal(`<p>${text}</p><div class="actions"><button class="btn" data-ok>${esc(ok)}</button><button class="btn ghost" data-no>${esc(cancel)}</button></div>`, {
      onClose: () => !answered && resolve(false),
      label: 'Conferma',
    });
    m.el.querySelector('[data-ok]').onclick = () => {
      answered = true;
      sfx('click');
      m.close();
      resolve(true);
    };
    m.el.querySelector('[data-no]').onclick = () => {
      answered = true;
      m.close();
      resolve(false);
    };
  });
}

const EFFECT_STYLE = {
  coriandoli: { colors: ['#ffd35c', '#7ee07a', '#5cc8ff', '#ff6b7f', '#b36bff'] },
  stelle: { colors: ['#ffd35c', '#fff2b8'], glyph: '★' },
  cuori: { colors: ['#ff6b7f', '#ff8fd0'], glyph: '♥' },
  monete: { colors: ['#ffd35c', '#c98f1c'], glyph: '●' },
  fuochi: { colors: ['#ffd35c', '#ff6b7f', '#5cc8ff', '#7ee07a'], glyph: '✸' },
  bit: { colors: ['#7ee07a', '#2f9e55'], glyph: '01' },
};

export function confetti(kind = 'coriandoli') {
  if (!getSave().settings.animations || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const st = EFFECT_STYLE[kind] || EFFECT_STYLE.coriandoli;
  const c = document.createElement('canvas');
  c.className = 'confetti';
  c.width = innerWidth;
  c.height = innerHeight;
  document.body.appendChild(c);
  const ctx = c.getContext('2d');
  ctx.font = '18px monospace';
  const parts = Array.from({ length: 80 }, () => ({
    x: Math.random() * c.width,
    y: -20 - Math.random() * c.height * 0.5,
    vy: 2 + Math.random() * 3,
    vx: -1 + Math.random() * 2,
    s: 6 + Math.floor(Math.random() * 3) * 3,
    c: st.colors[Math.floor(Math.random() * st.colors.length)],
    g: st.glyph ? st.glyph[Math.floor(Math.random() * st.glyph.length)] : null,
  }));
  let frames = 0;
  const tick = () => {
    ctx.clearRect(0, 0, c.width, c.height);
    for (const p of parts) {
      p.x += p.vx;
      p.y += p.vy;
      ctx.fillStyle = p.c;
      if (p.g) ctx.fillText(p.g, Math.round(p.x / 3) * 3, Math.round(p.y / 3) * 3);
      else ctx.fillRect(Math.round(p.x / 3) * 3, Math.round(p.y / 3) * 3, p.s, p.s);
    }
    if (++frames < 150) requestAnimationFrame(tick);
    else c.remove();
  };
  tick();
}
