// Tastiera virtuale: quando è aperta (telefono/tablet) la barra dei simboli e i pulsanti
// Prova/Attacca restano agganciati sopra la tastiera. Su iOS la pagina non si ridimensiona:
// si misura lo spazio coperto con visualViewport e lo si passa al CSS (--kb-bottom).
export function setupKeyboardDock() {
  const vv = window.visualViewport;
  if (!vv) return;
  const root = document.documentElement;
  const editable = (el) => el && (el.isContentEditable || /^(INPUT|TEXTAREA)$/.test(el.tagName)) && el.closest?.('.work');
  let raf = 0;
  const update = () => {
    raf = 0;
    if (root.dataset.touch !== 'yes') return;
    const covered = Math.max(0, window.innerHeight - vv.height - vv.offsetTop);
    // tastiera aperta: un campo del livello ha il focus e lo schermo visibile si è ristretto
    const open = editable(document.activeElement) && (covered > 80 || vv.height < screen.height * 0.6);
    root.classList.toggle('kb-open', !!open);
    root.style.setProperty('--kb-bottom', `${open ? covered : 0}px`);
  };
  const schedule = () => (raf ||= requestAnimationFrame(update));
  vv.addEventListener('resize', schedule);
  vv.addEventListener('scroll', schedule);
  document.addEventListener('focusin', schedule);
  document.addEventListener('focusout', () => setTimeout(schedule, 50));
}
