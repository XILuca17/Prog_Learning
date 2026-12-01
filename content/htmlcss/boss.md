---
title: "Boss: la scheda del personaggio"
type: boss
xp: 100
---

# Spiegazione
Il boss del mondo HTML e CSS è una **scheda personaggio** completa: struttura semantica, lista, link, classi e un layout flex. Tutto quello che hai imparato!

# Esempio
```html
<article class="scheda">
  <h2>Nome</h2>
  <ul class="stats"><li>Forza: 7</li></ul>
</article>
```

# Esercizio
Crea una pagina con:

1. un `<article>` con classe `scheda`, che sia un contenitore **flex in colonna** (`flex-direction: column`), con **bordo** di 4px (`border: 4px solid ...`)
2. dentro l'article: un `<h2>` con il nome del personaggio
3. una lista `<ul>` con classe `stats` con **almeno 3** voci `<li>`
4. un paragrafo con classe `motto` scritto in **corsivo** (`font-style: italic`)
5. un link `<a>` che porti a `#inizio`

# Codice
```html
<style>
  /* il tuo CSS */
</style>

<!-- il tuo HTML -->

```

# Fase 1
Crea la **struttura**: `<article class="scheda">` con un `<h2>` e una `<ul class="stats">` con almeno 3 voci.

# Test 1
```javascript
check("article.scheda", el("article.scheda") !== null, "serve un <article class=\"scheda\">");
check("nome h2", el(".scheda h2") !== null && text(".scheda h2").length > 0, "serve un <h2> con il nome dentro la scheda");
check("almeno 3 statistiche", all(".scheda ul.stats li").length >= 3, "servono almeno 3 <li> dentro ul.stats");
```

# Fase 2
Dai **stile** alla scheda: flex in colonna e bordo di 4px.

# Test 2
```javascript
check("flex", css(".scheda", "display") === "flex", "la scheda deve avere display: flex");
check("in colonna", css(".scheda", "flex-direction") === "column", "la scheda deve avere flex-direction: column");
check("bordo di 4px", css(".scheda", "border-top-width") === "4px", "la scheda deve avere un bordo di 4px");
```

# Fase 3
Aggiungi il **motto** in corsivo (`p.motto`) e un link a `#inizio`.

# Test 3
```javascript
check("motto in corsivo", el(".scheda .motto") !== null && css(".motto", "font-style") === "italic", "il paragrafo .motto deve essere in corsivo");
check("link a #inizio", all(".scheda a").some((a) => a.getAttribute("href") === "#inizio"), "serve un link con href=\"#inizio\"");
```

# Suggerimenti
1. Parti dall'HTML: `<article class="scheda">` che contiene h2, ul, p e a.
2. Nel CSS: `.scheda { display: flex; flex-direction: column; border: 4px solid black; }`.
3. Il corsivo: `.motto { font-style: italic; }`.

# Soluzione
```html
<style>
  .scheda {
    display: flex;
    flex-direction: column;
    gap: 8px;
    border: 4px solid #222;
    padding: 12px;
    max-width: 280px;
  }
  .motto { font-style: italic; }
</style>

<article class="scheda">
  <h2>Ada la Coraggiosa</h2>
  <ul class="stats">
    <li>Forza: 7</li>
    <li>Saggezza: 9</li>
    <li>Velocità: 6</li>
  </ul>
  <p class="motto">Ogni bug è una lezione.</p>
  <a href="#inizio">Torna all'inizio</a>
</article>
```
