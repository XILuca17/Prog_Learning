---
title: "Variabili CSS"
type: code
xp: 25
---

# Spiegazione
Le **variabili CSS** (custom properties) iniziano con `--` e si leggono con `var()`. Si definiscono di solito su `:root` (tutta la pagina): cambiandole una volta, cambia tutto il tema.

```css
:root {
  --primario: #3b8bff;
}
.bottone { background-color: var(--primario); }
```

# Esempio
```html
<style>
  :root {
    --accento: tomato;
  }
  .t {
    color: var(--accento);
  }
</style>

<h1 class="t">Tema</h1>
```

# Esercizio
Definisci su `:root` le variabili `--sfondo: #10101a` e `--testo: #f4f1e8`, e usale per `background-color` e `color` del `.pannello`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="pannello">Statistiche</div>
```

# Test
```javascript
const root = getComputedStyle(document.documentElement);
check("variabili", root.getPropertyValue("--sfondo").trim().toLowerCase() === "#10101a" && root.getPropertyValue("--testo").trim().toLowerCase() === "#f4f1e8", "su :root servono --sfondo e --testo");
check("usate", css(".pannello", "background-color") === "rgb(16, 16, 26)" && css(".pannello", "color") === "rgb(244, 241, 232)", "il pannello usa le variabili");
check("con var()", /var\(--sfondo\)/.test(document.querySelector("style").textContent), "usa var(--sfondo) invece di riscrivere il colore");
```

# Suggerimenti
1. `:root { --sfondo: #10101a; --testo: #f4f1e8; }`
2. `background-color: var(--sfondo);`

# Soluzione
```html
<style>
  :root {
    --sfondo: #10101a;
    --testo: #f4f1e8;
  }
  
  .pannello {
    background-color: var(--sfondo);
    color: var(--testo);
  }
</style>

<div class="pannello">Statistiche</div>
```
