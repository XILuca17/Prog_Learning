---
title: Transizioni e animazioni
type: code
xp: 30
---

# Spiegazione
Le **transizioni** animano il passaggio tra due valori, ad esempio al passaggio del mouse:

```css
.bottone { background: blue; transition: background-color 0.3s ease, transform 0.2s; }
.bottone:hover { background: purple; transform: scale(1.05); }
```

Le **animazioni** con `@keyframes` si ripetono da sole:

```css
@keyframes pulsa {
  from { transform: scale(1); }
  to { transform: scale(1.2); }
}
.cuore { animation: pulsa 0.8s ease-in-out infinite alternate; }
```

`transform` (`translate`, `rotate`, `scale`) e `opacity` sono le proprietà più fluide da animare. Ricorda chi preferisce meno movimento: `@media (prefers-reduced-motion: reduce)`.

# Esempio
```css
@keyframes gira { to { transform: rotate(360deg); } }
.caricamento { animation: gira 1s linear infinite; }
```

# Esercizio
1. Crea l'animazione `@keyframes salto` che sposta l'elemento in alto di 10px (`transform: translateY(-10px)`) e applicala a `.moneta` con durata `0.5s`, ripetuta all'infinito.
2. Dai al `.pulsante` una transizione su `background-color` di `0.3s`.

# Codice
```html
<style>
  /* scrivi qui */
</style>
<div class="moneta">●</div>
<button class="pulsante">Raccogli</button>
```

# Test
```javascript
check("animazione", css(".moneta", "animation-name") === "salto", "la moneta deve usare l'animazione salto");
check("durata", css(".moneta", "animation-duration") === "0.5s", "la durata deve essere 0.5s");
check("infinita", css(".moneta", "animation-iteration-count") === "infinite", "l'animazione deve ripetersi all'infinito");
const kf = [...document.styleSheets].flatMap((s) => [...s.cssRules]).find((r) => r.type === CSSRule.KEYFRAMES_RULE && r.name === "salto");
check("keyframes", kf && /translateY\(-10px\)/.test(kf.cssText), "serve @keyframes salto con translateY(-10px)");
check("transizione", css(".pulsante", "transition-property").includes("background-color") && css(".pulsante", "transition-duration") === "0.3s", "il pulsante deve avere una transizione di 0.3s su background-color");
```

# Suggerimenti
1. `@keyframes salto { to { transform: translateY(-10px); } }`
2. `.moneta { animation: salto 0.5s infinite alternate; }`
3. `.pulsante { transition: background-color 0.3s; }`

# Soluzione
```html
<style>
  @keyframes salto {
    to { transform: translateY(-10px); }
  }
  .moneta { display: inline-block; animation: salto 0.5s ease-in-out infinite alternate; }
  .pulsante { background-color: rgb(255, 211, 92); transition: background-color 0.3s; }
  .pulsante:hover { background-color: rgb(126, 224, 122); }
</style>
<div class="moneta">●</div>
<button class="pulsante">Raccogli</button>
```
