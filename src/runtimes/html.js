// HTML/CSS: rendering in un iframe sandbox (senza allow-same-origin: origine opaca,
// nessun accesso a storage, cookie o pagina principale) con CSP che blocca la rete.

const CSP = "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; font-src data:; media-src data:";

export function buildSrcdoc(html, testsJs = '', token = '') {
  const meta = `<meta http-equiv="Content-Security-Policy" content="${CSP}">`;
  let doc = String(html || '');
  const dt = doc.match(/^\s*<!doctype[^>]*>/i);
  doc = dt ? dt[0] + meta + doc.slice(dt[0].length) : meta + doc;
  if (testsJs) {
    const script = `<script>(function(){var R=[];
function check(n,c,m){R.push({name:String(n),ok:!!c,message:c?'':String(m||'condizione falsa')});}
function el(s){return document.querySelector(s);}
function all(s){return Array.prototype.slice.call(document.querySelectorAll(s));}
function css(s,p){var e=el(s);return e?getComputedStyle(e).getPropertyValue(p).trim():null;}
function text(s){var e=el(s);return e?e.textContent.trim():null;}
function fine(){parent.postMessage({__pc:${JSON.stringify(token)},tests:R},'*');}
window.addEventListener('load',function(){setTimeout(function(){try{${testsJs}
}catch(e){R.push({name:'Errore nei test',ok:false,message:String(e&&e.message||e)});}fine();},20);});
})();<\/script>`;
    doc += script;
  }
  return doc;
}

export function runHtml(req, timeout = 4000) {
  const token = Math.random().toString(36).slice(2);
  const testsJs = req.mode === 'test' ? req.tests || '' : '';
  const srcdoc = buildSrcdoc(req.code, testsJs, token);
  const preview = buildSrcdoc(req.code);
  if (!testsJs) return Promise.resolve({ stdout: '', preview, exitCode: 0, tests: [] });
  return new Promise((resolve) => {
    const f = document.createElement('iframe');
    f.setAttribute('sandbox', 'allow-scripts');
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
    f.srcdoc = srcdoc;
    document.body.appendChild(f);
  });
}
