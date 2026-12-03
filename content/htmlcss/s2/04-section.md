---
title: "section e article"
type: code
xp: 25
---

# Spiegazione
- `<section>`: una **sezione** tematica della pagina, di solito con un titolo
- `<article>`: un contenuto **indipendente** (un post, una scheda, una notizia)

```html
<section>
  <h2>Ultime notizie</h2>
  <article>
    <h3>Nuovo boss!</h3>
    <p>È arrivato il Kraken.</p>
  </article>
</section>
```

# Esempio
```html
<section>
  <h2>Recensioni</h2>
  <article><p>Bellissimo!</p></article>
</section>
```

# Esercizio
Crea una `<section>` con titolo `<h2>Eroi</h2>` che contiene **due** `<article>`, ciascuno con un `<h3>` (il nome) e un paragrafo.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
check("titolo sezione", text("section > h2") === "Eroi", "serve <h2>Eroi</h2> dentro la section");
const art = all("section article");
check("due articoli", art.length === 2, "servono 2 <article> nella section");
check("articoli completi", art.length === 2 && art.every((a) => a.querySelector("h3") && a.querySelector("p")), "ogni article ha un <h3> e un <p>");
```

# Suggerimenti
1. Gli `<article>` vanno dentro la `<section>`.
2. Ogni article: `<h3>` + `<p>`.

# Soluzione
```html
<section>
  <h2>Eroi</h2>
  <article>
    <h3>Ada</h3>
    <p>Maga dei numeri.</p>
  </article>
  <article>
    <h3>Bob</h3>
    <p>Guerriero dei bit.</p>
  </article>
</section>
```
