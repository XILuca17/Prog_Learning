---
title: Colori e selettori CSS
type: bug
xp: 25
---

# Spiegazione
Il CSS si scrive dentro `<style>` e funziona con **regole**: un *selettore* sceglie gli elementi, tra graffe ci sono le *proprietà*.

```css
h1 { color: red; }          /* tutti gli h1 */
.avviso { color: orange; }  /* gli elementi con class="avviso" */
#logo { width: 100px; }     /* l'elemento con id="logo" */
```

- un selettore di **classe** inizia con il punto `.`
- un selettore di **id** inizia con `#`
- ogni proprietà finisce con `;`

I colori si possono scrivere con il nome (`red`), in esadecimale (`#ff0000`) o come `rgb(255, 0, 0)`.

# Esempio
```html
<style>
  .eroe { color: green; font-weight: bold; }
</style>
<p class="eroe">Pixel</p>
```

# Esercizio
La pagina dovrebbe mostrare il nemico in **rosso** e lo sfondo del riquadro `#arena` in **nero**, ma lo stile non funziona. Trova e correggi gli errori nel CSS (l'HTML è giusto).

# Codice
```html
<style>
  nemico {
    color: red;
  }
  .arena {
    background-color: black
    color: white;
  }
</style>
<div id="arena">
  <p class="nemico">Slime gigante</p>
</div>
```

# Test
```javascript
check("nemico rosso", css(".nemico", "color") === "rgb(255, 0, 0)", "il testo .nemico deve essere rosso");
check("arena nera", css("#arena", "background-color") === "rgb(0, 0, 0)", "lo sfondo di #arena deve essere nero");
check("testo dell'arena bianco", css("#arena", "color") === "rgb(255, 255, 255)", "il colore del testo di #arena deve essere bianco");
```

# Suggerimenti
1. Per selezionare `class="nemico"` serve il punto: `.nemico`.
2. L'elemento usa `id="arena"`, quindi il selettore deve iniziare con `#`.
3. Controlla che ogni proprietà termini con il punto e virgola.

# Soluzione
```html
<style>
  .nemico {
    color: red;
  }
  #arena {
    background-color: black;
    color: white;
  }
</style>
<div id="arena">
  <p class="nemico">Slime gigante</p>
</div>
```
