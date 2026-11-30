// HTML/CSS: rendering in un iframe sandbox (senza allow-same-origin: origine opaca,
// nessun accesso a storage, cookie o pagina principale). La pagina preview.html ha una
// propria CSP che blocca qualsiasi connessione di rete.

const CSP = "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; font-src data:; media-src data:";
const PREVIEW_URL = () => new URL((import.meta.env.BASE_URL || '/') + 'preview.html', location.href).href;

export function buildDoc(html, testsJs = '', token = '') {
  const meta = `<meta http-equiv="Content-Security-Policy" content="${CSP}">`;
  let doc = String(html || '');
  const dt = doc.match(/^\s*<!doctype[^>]*>/i);
  doc = dt ? dt[0] + meta + doc.slice(dt[0].length) : meta + doc;
  if (testsJs) {
    const script = `<script>(function(){var R=[],sent=false;
function check(n,c,m){R.push({name:String(n),ok:!!c,message:c?'':String(m||'condizione falsa')});}
function el(s){return document.querySelector(s);}
function all(s){return Array.prototype.slice.call(document.querySelectorAll(s));}
function css(s,p){var e=el(s);return e?getComputedStyle(e).getPropertyValue(p).trim():null;}
function text(s){var e=el(s);return e?e.textContent.trim():null;}
function fine(){if(sent)return;sent=true;parent.postMessage({__pc:${JSON.stringify(token)},tests:R},'*');}
function go(){setTimeout(function(){try{${testsJs}
}catch(e){R.push({name:'Errore nei test',ok:false,message:String(e&&e.message||e)});}fine();},30);}
if(document.readyState==='complete')go();else window.addEventListener('load',go);
})();<\/script>`;
    doc += script;
  }
  return doc;
}

/** Mostra un documento HTML in un iframe sandbox tramite preview.html. */
export function renderInto(iframe, html) {
  return new Promise((resolve) => {
    const onReady = (e) => {
      if (e.source !== iframe.contentWindow || !e.data || !e.data.__pcReady) return;
      window.removeEventListener('message', onReady);
      iframe.contentWindow.postMessage({ __pcPreview: true, html }, '*');
      resolve();
    };
    window.addEventListener('message', onReady);
    iframe.setAttribute('sandbox', 'allow-scripts');
    iframe.src = PREVIEW_URL() + '#' + Math.random().toString(36).slice(2);
  });
}

export function runHtml(req, timeout = 4000) {
  const token = Math.random().toString(36).slice(2);
  const testsJs = req.mode === 'test' ? req.tests || '' : '';
  const preview = buildDoc(req.code);
  if (!testsJs) return Promise.resolve({ stdout: '', preview, exitCode: 0, tests: [] });
  return new Promise((resolve) => {
    const f = document.createElement('iframe');
    f.setAttribute('aria-hidden', 'true');
    f.style.cssText = 'position:fixed;left:-10000px;top:0;width:800px;height:600px;border:0;visibility:hidden';
    const t0 = performance.now();
    const done = (res) => {
      window.removeEventListener('message', onMsg);
      clearTimeout(timer);
      f.remove();
      resolve({ ...res, preview, durationMs: Math.round(performance.now() - t0) });
    };
    const onMsg = (e) => {
      if (e.source !== f.contentWindow || !e.data || e.data.__pc !== token) return;
      done({ stdout: '', tests: e.data.tests || [], exitCode: 0 });
    };
    const timer = setTimeout(() => done({ stdout: '', timedOut: true }), timeout);
    window.addEventListener('message', onMsg);
    document.body.appendChild(f);
    renderInto(f, buildDoc(req.code, testsJs, token));
  });
}
