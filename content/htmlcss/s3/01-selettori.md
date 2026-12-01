---
title: Selettori avanzati
type: fill
xp: 30
---

# Spiegazione
I selettori CSS possono essere molto precisi:

| Selettore | Seleziona |
|---|---|
| `nav a` | i link **dentro** nav (a qualsiasi profondità) |
| `ul > li` | i `li` figli **diretti** di `ul` |
| `h2 + p` | il `p` che viene **subito dopo** un `h2` |
| `input[type="email"]` | per attributo |
| `li:first-child`, `li:last-child` | primo e ultimo figlio |
| `li:nth-child(odd)` / `(2n)` / `(3)` | dispari, pari, il terzo |
| `p:not(.nota)` | i `p` che **non** hanno la classe nota |
| `a:hover`, `input:focus` | stati dell'interazione |

# Esempio
```css
tr:nth-child(even) { background: #eee; }   /* righe a zebra */
.menu > li:not(:last-child) { border-right: 1px solid gray; }
```

# Esercizio
Completa i selettori in modo che: le righe **pari** della lista siano grigie, il **primo** elemento sia in grassetto, il paragrafo **subito dopo** il titolo sia corsivo, e i campi di tipo email abbiano il bordo blu.

# Codice
```html
<style>
  li:___(even) { background-color: rgb(200, 200, 200); }
  li:___ { font-weight: 700; }
  h2 ___ p { font-style: italic; }
  input[___="email"] { border: 2px solid rgb(0, 0, 255); }
</style>
<h2>Classifica</h2>
<p>Aggiornata oggi</p>
<p>Altro paragrafo</p>
<ul><li>Ada</li><li>Bob</li><li>Cid</li><li>Dea</li></ul>
<input type="email"><input type="text">
```

# Test
```javascript
const li = all("li");
check("righe pari grigie", getComputedStyle(li[1]).backgroundColor === "rgb(200, 200, 200)" && getComputedStyle(li[3]).backgroundColor === "rgb(200, 200, 200)", "le righe pari devono essere grigie");
check("righe dispari normali", getComputedStyle(li[0]).backgroundColor !== "rgb(200, 200, 200)", "solo le righe pari");
check("primo in grassetto", getComputedStyle(li[0]).fontWeight === "700" && getComputedStyle(li[1]).fontWeight === "400", "solo il primo elemento in grassetto");
const p = all("p");
check("paragrafo dopo il titolo", getComputedStyle(p[0]).fontStyle === "italic" && getComputedStyle(p[1]).fontStyle === "normal", "solo il paragrafo subito dopo h2 in corsivo");
check("email blu", css('input[type="email"]', "border-top-color") === "rgb(0, 0, 255)" && css('input[type="text"]', "border-top-color") !== "rgb(0, 0, 255)", "solo il campo email con il bordo blu");
```

# Suggerimenti
1. Per scegliere i figli in base alla posizione si usa `nth-child`; il primo è `first-child`.
2. "Subito dopo" si scrive con il `+`.
3. Il selettore di attributo usa il nome dell'attributo: `type`.

# Soluzione
```html
<style>
  li:nth-child(even) { background-color: rgb(200, 200, 200); }
  li:first-child { font-weight: 700; }
  h2 + p { font-style: italic; }
  input[type="email"] { border: 2px solid rgb(0, 0, 255); }
</style>
<h2>Classifica</h2>
<p>Aggiornata oggi</p>
<p>Altro paragrafo</p>
<ul><li>Ada</li><li>Bob</li><li>Cid</li><li>Dea</li></ul>
<input type="email"><input type="text">
```
