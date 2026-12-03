---
title: "Una regola CSS"
type: code
xp: 25
---

# Spiegazione
Il **CSS** decide l'aspetto della pagina. Si scrive dentro `<style>` come **regole**: un **selettore** (a chi si applica) e tra graffe le **dichiarazioni** `proprietà: valore;`

```css
h1 {
  color: red;
}
```

Questa regola colora di rosso tutti gli `<h1>`.

# Esempio
```html
<style>
  p {
    color: blue;
  }
</style>

<h1>Titolo</h1>
<p>Testo</p>
```

# Esercizio
Nel blocco `<style>` scrivi una regola che colori di `green` tutti i paragrafi.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<h1>Foresta</h1>
<p>Gli alberi sono alti.</p>
<p>Il muschio è morbido.</p>
```

# Test
```javascript
check("paragrafi verdi", all("p").every((p) => getComputedStyle(p).color === "rgb(0, 128, 0)"), "tutti i <p> devono avere color: green");
check("titolo non verde", css("h1", "color") !== "rgb(0, 128, 0)", "solo i paragrafi, non il titolo");
```

# Suggerimenti
1. Il selettore è il nome del tag: `p`.
2. `p { color: green; }`

# Soluzione
```html
<style>
  p {
    color: green;
  }
</style>

<h1>Foresta</h1>
<p>Gli alberi sono alti.</p>
<p>Il muschio è morbido.</p>
```
