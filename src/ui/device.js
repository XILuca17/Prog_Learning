// Riconosce il tipo di dispositivo e lo espone come <html data-device="phone|tablet|desktop">,
// così CSS e interfaccia possono adattare caselle di testo, pulsanti ed editor.

export function detectDevice() {
  const coarse = matchMedia('(pointer: coarse)').matches;
  const noHover = matchMedia('(hover: none)').matches;
  const shortSide = Math.min(window.innerWidth, window.innerHeight);
  const ua = navigator.userAgent || '';
  const mobileUA = /Android.+Mobile|iPhone|iPod|Windows Phone|Mobile Safari/i.test(ua);
  const tabletUA = /iPad|Android(?!.*Mobile)|Tablet/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (mobileUA || ((coarse || noHover) && shortSide < 600)) return 'phone';
  if (tabletUA || (coarse && noHover)) return 'tablet';
  return 'desktop';
}

export const device = { type: 'desktop', touch: false };

export function isPhone() {
  return device.type === 'phone';
}
export function isTouch() {
  return device.touch;
}

export function applyDevice() {
  device.type = detectDevice();
  device.touch = device.type !== 'desktop' || matchMedia('(pointer: coarse)').matches;
  const root = document.documentElement;
  root.dataset.device = device.type;
  root.dataset.touch = device.touch ? 'yes' : 'no';
  root.classList.toggle('landscape', window.innerWidth > window.innerHeight);
}

export function watchDevice(onChange) {
  applyDevice();
  let last = device.type;
  const update = () => {
    applyDevice();
    if (device.type !== last) {
      last = device.type;
      onChange?.(device.type);
    }
  };
  window.addEventListener('resize', update);
  window.addEventListener('orientationchange', update);
}
