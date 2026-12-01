---
title: Variabili CSS
type: code
xp: 30
---

# Spiegazione
Le **proprietà personalizzate** (variabili CSS) evitano di ripetere colori e misure:

```css
:root {
  --colore-primario: #3166d6;
  --spazio: 8px;
}
.bottone {
  background: var(--colore-primario);
  padding: var(--spazio) calc(var(--spazio) * 2);   /* calc fa i conti */
}
.bottone.scuro {
  --colore-primario: #14121f;    /* si possono ridefinire per un elemento e i suoi figli */
}
```

`var(--nome, valore)` usa un valore di riserva se la variabile non esiste. È il modo con cui si creano i **temi** (chiaro/scuro).

# Esempio
```css
@media (prefers-color-scheme: dark) {
  :root { --sfondo: black; --testo: white; }
}
```

# Esercizio
Definisci in `:root` le variabili `--accento` (`rgb(255, 211, 92)`) e `--raggio` (`6px`). Usa `--accento` come colore di sfondo dei `.badge` e `--raggio` per il loro `border-radius`. Infine, dentro `.tema-scuro`, ridefinisci `--accento` come `rgb(106, 58, 178)`.

# Codice
```html
<style>
  /* scrivi qui il CSS */
</style>
<span class="badge">Normale</span>
<div class="tema-scuro"><span class="badge">Scuro</span></div>
```

# Test
```javascript
const root = getComputedStyle(document.documentElement);
check("variabile accento", root.getPropertyValue("--accento").trim() === "rgb(255, 211, 92)", "definisci --accento in :root");
const b = all(".badge");
check("badge normale", getComputedStyle(b[0]).backgroundColor === "rgb(255, 211, 92)", "il badge deve usare var(--accento)");
check("raggio", getComputedStyle(b[0]).borderTopLeftRadius === "6px", "il border-radius deve usare var(--raggio)");
check("tema scuro", getComputedStyle(b[1]).backgroundColor === "rgb(106, 58, 178)", "dentro .tema-scuro --accento cambia");
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]).map((r) => r.cssText).join(" ");
check("usa davvero var()", /var\(--accento\)/.test(regole) && /var\(--raggio\)/.test(regole), "usa var(--accento) e var(--raggio)");
```

# Suggerimenti
1. `:root { --accento: rgb(255, 211, 92); --raggio: 6px; }`
2. `.badge { background-color: var(--accento); border-radius: var(--raggio); }`
3. `.tema-scuro { --accento: rgb(106, 58, 178); }`

# Soluzione
```html
<style>
  :root { --accento: rgb(255, 211, 92); --raggio: 6px; }
  .badge { background-color: var(--accento); border-radius: var(--raggio); padding: 2px 6px; }
  .tema-scuro { --accento: rgb(106, 58, 178); }
</style>
<span class="badge">Normale</span>
<div class="tema-scuro"><span class="badge">Scuro</span></div>
```
