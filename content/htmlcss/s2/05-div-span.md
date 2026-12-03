---
title: "Contenitori generici: div e span"
type: code
xp: 25
---

# Spiegazione
Quando nessun tag semantico va bene si usano i contenitori generici, utili soprattutto per il CSS:

- `<div>`: un **blocco** (va a capo)
- `<span>`: un pezzo **dentro una riga** di testo

```html
<div class="scheda">
  <p>Vita: <span class="valore">80</span></p>
</div>
```

# Esempio
```html
<div class="barra">
  Oro: <span id="oro">120</span>
</div>
```

# Esercizio
Crea un `<div>` con classe `statistiche` che contiene due paragrafi: `Forza: 7` e `Agilità: 9`, con i numeri dentro uno `<span class="num">`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
check("div", el("div.statistiche") !== null, "serve <div class=\"statistiche\">");
const n = all(".statistiche .num").map((s) => s.textContent.trim());
check("numeri negli span", n.join(",") === "7,9", "i numeri 7 e 9 in <span class=\"num\">");
check("span", all(".statistiche span.num").length === 2, "usa due <span>");
check("testo", all(".statistiche p").map((p) => p.textContent.trim()).join("|") === "Forza: 7|Agilità: 9", "i paragrafi: Forza: 7 e Agilità: 9");
```

# Suggerimenti
1. `<div class="statistiche">` contiene i due `<p>`.
2. `<p>Forza: <span class="num">7</span></p>`

# Soluzione
```html
<div class="statistiche">
  <p>Forza: <span class="num">7</span></p>
  <p>Agilità: <span class="num">9</span></p>
</div>
```
