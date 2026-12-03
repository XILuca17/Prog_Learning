---
title: "Tabelle"
type: code
xp: 25
---

# Spiegazione
Una tabella è fatta di righe `<tr>` (table row), ognuna con le sue celle `<td>` (table data):

```html
<table>
  <tr><td>Ada</td><td>9</td></tr>
  <tr><td>Bob</td><td>7</td></tr>
</table>
```

# Esempio
```html
<table>
  <tr><td>Spada</td><td>50</td></tr>
</table>
```

# Esercizio
Crea una tabella con **3 righe** e **2 celle** per riga: in ogni riga un oggetto e il suo prezzo (`Pozione 5`, `Mappa 12`, `Scudo 30`).

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
const righe = all("table tr");
check("tre righe", righe.length === 3, "servono 3 <tr>");
check("due celle per riga", righe.every((r) => r.querySelectorAll("td").length === 2), "ogni riga ha 2 <td>");
check("dati", righe.map((r) => [...r.querySelectorAll("td")].map((c) => c.textContent.trim()).join(" ")).join("|") === "Pozione 5|Mappa 12|Scudo 30", "le righe: Pozione 5, Mappa 12, Scudo 30");
```

# Suggerimenti
1. `<table>` contiene i `<tr>`, che contengono i `<td>`.
2. Una riga: `<tr><td>Pozione</td><td>5</td></tr>`.

# Soluzione
```html
<table>
  <tr><td>Pozione</td><td>5</td></tr>
  <tr><td>Mappa</td><td>12</td></tr>
  <tr><td>Scudo</td><td>30</td></tr>
</table>
```
