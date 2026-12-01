---
title: Pseudo-elementi
type: order
xp: 30
---

# Spiegazione
Gli **pseudo-elementi** aggiungono contenuto o stile a una parte di un elemento, senza toccare l'HTML:

- `::before` e `::after` → creano un elemento prima/dopo il contenuto; richiedono la proprietà `content`
- `::first-letter` → la prima lettera (per i capolettera)
- `::first-line`, `::selection` (testo selezionato), `::placeholder`

```css
.nuovo::after {
  content: " ★";
  color: gold;
}
```

Si usano tantissimo per decorazioni, icone, frecce e "badge" senza aggiungere tag inutili.

# Esempio
```css
blockquote::before { content: "“"; font-size: 2em; }
```

# Esercizio
Riordina le righe del CSS: i link esterni (con classe `esterno`) devono mostrare dopo il testo il simbolo `" ↗"`, e la prima lettera dei paragrafi `.storia` deve essere grande il doppio (`2em`) e in grassetto.

# Codice
```html
<style>
  .esterno::after {
    content: " ↗";
  }
  .storia::first-letter {
    font-size: 2em;
    font-weight: 700;
  }
</style>
<p class="storia">C'era una volta un pixel.</p>
<a class="esterno" href="#fuori">Documentazione</a>
```

# Test
```javascript
check("freccia", getComputedStyle(el(".esterno"), "::after").content === '" ↗"', "il link esterno deve avere content \" ↗\" in ::after");
check("capolettera", getComputedStyle(el(".storia"), "::first-letter").fontSize === "32px", "la prima lettera deve essere 2em");
check("grassetto", getComputedStyle(el(".storia"), "::first-letter").fontWeight === "700", "la prima lettera deve essere in grassetto");
```

# Suggerimenti
1. Le due regole sono dentro `<style>`: prima quella del link, poi quella del capolettera.
2. Ogni regola: selettore con `{`, proprietà, `}`.

# Soluzione
```html
<style>
  .esterno::after {
    content: " ↗";
  }
  .storia::first-letter {
    font-size: 2em;
    font-weight: 700;
  }
</style>
<p class="storia">C'era una volta un pixel.</p>
<a class="esterno" href="#fuori">Documentazione</a>
```
