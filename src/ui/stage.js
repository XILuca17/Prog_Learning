// Palco animato in cima a ogni livello: il personaggio (con il suo compagno) entra in scena,
// esulta quando vinci, si fa male quando sbagli e combatte i boss (3 vite).
import { getSave } from '../game/store.js';
import { drawAvatar, drawPet } from '../art/avatar.js';
import { drawBoss, bossFor } from '../art/bosses.js';
import { sprite } from '../art/sprites.js';
import { esc } from './markdown.js';
import { PV, PET } from '../game/config.js';
import { sfx } from '../audio/sfx.js';

const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const animOn = () => getSave().settings.animations && !matchMedia('(prefers-reduced-motion: reduce)').matches;

export function createStage(container, { world, lesson, bossLives = 3, bossLivesLeft = 3, power = 0, pv = PV.max }) {
  const save = getSave();
  const av = save.profile.avatar;
  const isBoss = !!lesson.isBoss && lesson.phases?.length;
  const boss = bossFor(lesson);
  const design = boss.index;
  const el = document.createElement('div');
  // livelli normali: solo la barra della vita; il personaggio animato resta nelle boss fight
  el.className = `stage bg-${av.bg || 'nessuno'}${isBoss ? ' boss-stage' : ' compact'}`;
  el.setAttribute('aria-hidden', 'true');
  el.innerHTML = `
    <div class="stage-floor"></div>
    <div class="hero-pv" title="I tuoi punti vita"></div>
    <div class="actor hero"><canvas class="hero-cv"></canvas><canvas class="pet-cv"></canvas></div>
    ${isBoss ? `<div class="actor boss"><div class="boss-hp" title="Punti vita del boss"></div><canvas class="boss-cv"></canvas><div class="boss-name">${esc(boss.name)}</div></div>` : ''}
    <div class="stage-banner"></div>
    <div class="fx"></div>
    ${isBoss ? `<div class="power">${sprite('sword', { size: 12 })} Potenza ${power}</div>` : ''}`;
  container.prepend(el);
  const heroCv = el.querySelector('.hero-cv');
  const petCv = el.querySelector('.pet-cv');
  const hero = el.querySelector('.hero');
  const banner = el.querySelector('.stage-banner');
  const fx = el.querySelector('.fx');
  const bossEl = el.querySelector('.boss');
  const bossCv = el.querySelector('.boss-cv');
  let lives = bossLivesLeft;
  let walkTimer = null;
  let petTimer = null;

  const pose = (p) => drawAvatar(heroCv, av, 4, { pose: p, wide: true });
  pose('idle');
  if (!drawPet(petCv, av.pet, 3)) petCv.remove();
  else {
    let f = 0;
    petTimer = setInterval(() => drawPet(petCv, av.pet, 3, ++f), 450);
  }
  const pvBar = (cur, max, cls) => {
    const pct = Math.max(0, Math.min(100, (cur / max) * 100));
    const low = pct <= 25 ? ' low' : pct <= 50 ? ' mid' : '';
    return `<div class="pvbar ${cls}${low}" role="img" aria-label="PV ${cur} su ${max}"><span class="pv-fill" style="width:${pct}%"></span><span class="pv-text">PV ${cur}/${max}</span></div>`;
  };
  let heroPv = pv;
  const pvEl = el.querySelector('.hero-pv');
  const drawHeroPv = () => (pvEl.innerHTML = pvBar(heroPv, PV.max, 'hero-bar'));
  drawHeroPv();
  const bossPv = () => Math.round((PV.bossMax * lives) / Math.max(1, bossLives));
  const drawHp = () => {
    if (!bossEl) return;
    bossEl.querySelector('.boss-hp').innerHTML = pvBar(bossPv(), PV.bossMax, 'boss-bar');
  };
  if (bossEl) {
    drawBoss(bossCv, design, boss.color, 4);
    drawHp();
    if (lives <= 0) bossEl.classList.add('defeated');
  }

  const say = async (html, ms = 1400) => {
    banner.innerHTML = html;
    banner.classList.add('show');
    await wait(ms);
    banner.classList.remove('show');
  };

  const particles = (kind, x, y, n = 14) => {
    if (!animOn()) return;
    const glyphs = { stelle: ['★', '✦'], cuori: ['♥'], monete: ['●'], bit: ['0', '1'], fuochi: ['✸', '✺', '✦'], coriandoli: ['■', '▪'], colpo: ['✸', '✦', '■'] }[kind] || ['■'];
    const colors = ['#ffd35c', '#7ee07a', '#5cc8ff', '#ff6b7f', '#b36bff'];
    for (let i = 0; i < n; i++) {
      const p = document.createElement('span');
      p.className = 'particle';
      p.textContent = glyphs[i % glyphs.length];
      p.style.left = `${x}%`;
      p.style.top = `${y}%`;
      p.style.color = kind === 'monete' ? '#ffd35c' : kind === 'cuori' ? '#ff6b7f' : colors[i % colors.length];
      p.style.setProperty('--dx', `${(Math.random() - 0.5) * 220}px`);
      p.style.setProperty('--dy', `${-40 - Math.random() * 90}px`);
      p.style.animationDelay = `${Math.random() * 0.15}s`;
      fx.appendChild(p);
      setTimeout(() => p.remove(), 1300);
    }
  };

  return {
    el,
    /** Il personaggio entra camminando e saluta. */
    async intro(text) {
      if (!animOn()) {
        if (text) say(text, 1200);
        return;
      }
      hero.classList.add('enter');
      let f = 0;
      walkTimer = setInterval(() => pose(++f % 2 ? 'walk' : 'idle'), 140);
      await wait(900);
      clearInterval(walkTimer);
      hero.classList.remove('enter');
      pose('up');
      if (bossEl) {
        bossEl.classList.add('roar');
        sfx('boss');
      }
      await say(text, 1300);
      bossEl?.classList.remove('roar');
      pose('idle');
    },
    /** Errore: il personaggio si fa male (e il boss lo colpisce). */
    async hurt() {
      pose('hurt');
      hero.classList.add('ouch');
      if (bossEl && lives > 0) bossEl.classList.add('lunge');
      await wait(600);
      hero.classList.remove('ouch');
      bossEl?.classList.remove('lunge');
      pose('idle');
    },
    /** Una fase del boss superata: attacco, il boss perde una vita. */
    async hit(damageText = '') {
      if (!bossEl) return;
      sfx('hint');
      if (animOn()) {
        pose('attack');
        hero.classList.add('dash');
        await wait(260);
        const proj = document.createElement('span');
        proj.className = 'projectile';
        proj.textContent = '{ }';
        fx.appendChild(proj);
        await wait(420);
        proj.remove();
      }
      lives = Math.max(0, lives - 1);
      drawBoss(bossCv, design, boss.color, 4, { hurt: true });
      bossEl.classList.add('hit');
      sfx('hurt');
      particles('colpo', 78, 45, 10);
      const dmg = document.createElement('span');
      dmg.className = 'dmg';
      dmg.textContent = damageText || `-${Math.round(PV.bossMax / Math.max(1, bossLives))} PV`;
      bossEl.appendChild(dmg);
      setTimeout(() => dmg.remove(), 1100);
      drawHp();
      await wait(animOn() ? 450 : 0);
      drawBoss(bossCv, design, boss.color, 4);
      bossEl.classList.remove('hit');
      hero.classList.remove('dash');
      pose('idle');
      if (lives === 0) {
        bossEl.classList.add('defeated');
        particles('fuochi', 78, 50, 22);
        sfx('levelup');
      }
      return lives;
    },
    /** Vittoria: salto con le braccia alzate e l'effetto scelto nel negozio. */
    async celebrate() {
      sfx('success');
      if (!animOn()) {
        pose('up');
        return;
      }
      hero.classList.add('jump');
      for (let i = 0; i < 4; i++) {
        pose(i % 2 ? 'up' : 'jump');
        await wait(170);
      }
      particles(av.effect || 'coriandoli', 20, 40, 18);
      pose('up');
      await wait(300);
      hero.classList.remove('jump');
    },
    setLives(n) {
      lives = n;
      bossEl?.classList.remove('defeated');
      drawHp();
    },
    /** Aggiorna la barra PV del personaggio; delta negativo = danno (numero rosso), positivo = cura. */
    setPV(n, delta = 0) {
      heroPv = n;
      drawHeroPv();
      if (delta) {
        const t = document.createElement('span');
        t.className = `dmg hero-dmg${delta > 0 ? ' heal' : ''}`;
        t.textContent = `${delta > 0 ? '+' : ''}${delta} PV`;
        hero.appendChild(t);
        setTimeout(() => t.remove(), 1100);
      }
    },
    /** Il pet fa qualcosa di speciale (scudo, rinascita, cura…): fumetto sopra il pet. */
    petSays(text) {
      const name = PET[av.pet]?.name;
      if (!name) return;
      say(`${esc(name)}: ${text}`, 1500);
      if (animOn()) particles('stelle', 22, 55, 10);
    },
    /** K.O.: il personaggio cade a terra. */
    async ko() {
      pose('hurt');
      hero.classList.add('knocked');
      sfx('fail');
      await wait(animOn() ? 900 : 0);
      hero.classList.remove('knocked');
      pose('idle');
    },
    destroy() {
      clearInterval(walkTimer);
      clearInterval(petTimer);
      el.remove();
    },
  };
}
