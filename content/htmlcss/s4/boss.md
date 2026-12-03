---
title: "Boss: la classifica accessibile"
type: boss
xp: 120
---

# Spiegazione
Il boss controlla che tutti possano leggere la tua classifica.

# Esempio
```html
<!-- scrivi qui -->
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```html
<!-- scrivi qui -->
```

# Fase 1
Crea una tabella con `<caption>Classifica</caption>`, un `<thead>` con `Posizione`, `Nome`, `Punti` (in `<th>`) e un `<tbody>` con 3 righe.

# Test 1
```javascript
check("caption", text("caption") === "Classifica", "caption Classifica");
check("intestazioni", all("thead th").map((t) => t.textContent.trim()).join(",") === "Posizione,Nome,Punti", "tre th: Posizione, Nome, Punti");
check("righe", all("tbody tr").length === 3 && all("tbody tr").every((r) => r.children.length === 3), "3 righe da 3 celle nel tbody");
```

# Suggerimenti 1
1. `<thead><tr><th>Posizione</th>...</tr></thead>`
2. Ogni riga del corpo ha 3 celle.

# Fase 2
Sopra la tabella aggiungi una `<figure>` con un'immagine `coppa.png` (alt descrittivo) e una `<figcaption>`.

# Test 2
```javascript
const i = el("figure img[src='coppa.png']");
check("immagine", i && (i.getAttribute("alt") || "").length >= 10, "img coppa.png con alt descrittivo dentro figure");
check("didascalia", (text("figure figcaption") || "").length > 0, "una figcaption non vuota");
```

# Suggerimenti 2
1. `<figure><img ...><figcaption>...</figcaption></figure>`
2. L'alt descrive la coppa.

# Fase 3
Aggiungi due pulsanti icona `▲` e `▼` con `aria-label` `Ordina crescente` e `Ordina decrescente`.

# Test 3
```javascript
const b = all("button").map((x) => x.getAttribute("aria-label"));
check("ordina", b.includes("Ordina crescente") && b.includes("Ordina decrescente"), "due pulsanti con gli aria-label richiesti");
```

# Suggerimenti 3
1. `<button type="button" aria-label="Ordina crescente">▲</button>`
2. E l'altro per il decrescente.

# Suggerimenti
1. `<thead><tr><th>Posizione</th>...</tr></thead>`
2. Ogni riga del corpo ha 3 celle.

# Soluzione
```html
<figure>
  <img src="coppa.png" alt="Coppa dorata con tre stelle">
  <figcaption>Il trofeo della stagione</figcaption>
</figure>

<button type="button" aria-label="Ordina crescente">▲</button>
<button type="button" aria-label="Ordina decrescente">▼</button>

<table>
  <caption>Classifica</caption>
  <thead>
    <tr><th>Posizione</th><th>Nome</th><th>Punti</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>Ada</td><td>90</td></tr>
    <tr><td>2</td><td>Bob</td><td>75</td></tr>
    <tr><td>3</td><td>Cid</td><td>60</td></tr>
  </tbody>
</table>
```
