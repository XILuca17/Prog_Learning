---
title: "Boss finale: la homepage della gilda"
type: boss
xp: 200
---

# Spiegazione
L'ultimo boss del mondo HTML e CSS è l'**Architetto delle Pagine**: devi costruire una homepage completa, semantica e responsive, con **grid, flexbox, media query, variabili e animazioni**.

# Esempio
```css
.layout { display: grid; grid-template-areas: "testa" "corpo" "piede"; }
```

# Esercizio
Costruisci una pagina con `<header>`, `<main>` e `<footer>`. Nel `<header>` c'è un `<nav>` con almeno 3 link; nel `<main>` una `<section class="eroi">` con almeno 3 `<article class="eroe">`. L'anteprima dei test è larga 800px.

# Codice
```html
<style>
  /* il tuo CSS */
</style>
<!-- il tuo HTML -->

```

# Fase 1
Struttura: `header > nav` con almeno 3 link, `main > section.eroi` con almeno 3 `article.eroe` (ognuno con un `<h2>`), e un `footer`. Il `nav` deve essere un contenitore **flex** con `gap` di almeno 8px.

# Test 1
```javascript
check("struttura", el("header nav") && el("main section.eroi") && el("footer"), "servono header con nav, main con section.eroi e footer");
check("link", all("header nav a").length >= 3, "servono almeno 3 link nel nav");
check("eroi", all("section.eroi > article.eroe").length >= 3 && all("article.eroe h2").length >= 3, "servono almeno 3 article.eroe con un h2");
check("nav flex", css("header nav", "display") === "flex" && parseFloat(css("header nav", "column-gap")) >= 8, "il nav deve essere flex con gap di almeno 8px");
```

# Fase 2
Layout: `.eroi` è una **grid** con una sola colonna di base e **3 colonne** da `min-width: 600px` in su (quindi 3 nell'anteprima), con `gap` di 16px. Ogni `.eroe` ha `border-radius` preso dalla variabile `--raggio` (definita in `:root` a `8px`).

# Test 2
```javascript
check("grid", css(".eroi", "display") === "grid", ".eroi deve essere una grid");
check("tre colonne a 800px", css(".eroi", "grid-template-columns").split(" ").length === 3, "a 800px servono 3 colonne");
check("gap", css(".eroi", "row-gap") === "16px", "serve gap: 16px");
check("variabile raggio", getComputedStyle(document.documentElement).getPropertyValue("--raggio").trim() === "8px" && css(".eroe", "border-top-left-radius") === "8px", "definisci --raggio: 8px in :root e usala sugli eroi");
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]).map((r) => r.cssText).join(" ");
check("media query", /@media[^{]*min-width:\s*600px/.test(regole), "serve una media query con min-width: 600px");
```

# Fase 3
Ritocchi: al passaggio del mouse gli `.eroe` si sollevano (`transform` in `.eroe:hover`) con una `transition` su `transform`; il primo eroe ha un'animazione `@keyframes` chiamata `brilla`; i link del nav mostrano dopo il testo un `::after` con un contenuto a piacere.

# Test 3
```javascript
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]);
const testo = regole.map((r) => r.cssText).join(" ");
check("hover", /\.eroe:hover[^{]*\{[^}]*transform/.test(testo), "serve .eroe:hover con un transform");
check("transizione", css(".eroe", "transition-property").includes("transform"), "gli eroi devono avere una transition su transform");
check("animazione", css(".eroe:first-child", "animation-name") === "brilla" && regole.some((r) => r.type === CSSRule.KEYFRAMES_RULE && r.name === "brilla"), "il primo eroe deve usare @keyframes brilla");
const dopo = getComputedStyle(el("header nav a"), "::after").content;
check("after sui link", dopo && dopo !== "none" && dopo !== "normal", "i link del nav devono avere un ::after con content");
```

# Suggerimenti
1. La struttura: `<header><nav><a>…</a>…</nav></header><main><section class="eroi"><article class="eroe"><h2>…</h2></article>…</section></main><footer>…</footer>`. Nel CSS: `nav { display: flex; gap: 12px; }`.
2. `.eroi { display: grid; grid-template-columns: 1fr; gap: 16px; }` e dentro `@media (min-width: 600px)` metti `repeat(3, 1fr)`. Per il raggio: `:root { --raggio: 8px; }` e `.eroe { border-radius: var(--raggio); }`.
3. `.eroe { transition: transform 0.2s; }`, `.eroe:hover { transform: translateY(-4px); }`, `@keyframes brilla { … }` con `.eroe:first-child { animation: brilla 2s infinite; }` e `nav a::after { content: " ›"; }`.

# Soluzione
```html
<style>
  :root { --raggio: 8px; }
  nav { display: flex; gap: 12px; }
  nav a::after { content: " ›"; }
  .eroi { display: grid; grid-template-columns: 1fr; gap: 16px; }
  @media (min-width: 600px) {
    .eroi { grid-template-columns: repeat(3, 1fr); }
  }
  .eroe { border: 2px solid #333; border-radius: var(--raggio); padding: 8px; transition: transform 0.2s; }
  .eroe:hover { transform: translateY(-4px); }
  @keyframes brilla {
    from { box-shadow: 0 0 0 gold; }
    to { box-shadow: 0 0 12px gold; }
  }
  .eroe:first-child { animation: brilla 2s infinite alternate; }
</style>
<header>
  <nav><a href="#home">Home</a><a href="#eroi">Eroi</a><a href="#contatti">Contatti</a></nav>
</header>
<main>
  <section class="eroi">
    <article class="eroe"><h2>Ada</h2><p>Maga del codice</p></article>
    <article class="eroe"><h2>Bob</h2><p>Guerriero dei bug</p></article>
    <article class="eroe"><h2>Cid</h2><p>Ladro di pixel</p></article>
  </section>
</main>
<footer>Gilda dei pixel · 2026</footer>
```
