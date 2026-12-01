---
title: Tabelle
type: fill
xp: 25
---

# Spiegazione
Le **tabelle** servono per dati organizzati in righe e colonne (non per impaginare!):

```html
<table>
  <caption>Classifica</caption>
  <thead>
    <tr><th>Nome</th><th>Punti</th></tr>
  </thead>
  <tbody>
    <tr><td>Ada</td><td>90</td></tr>
  </tbody>
</table>
```

- `<tr>` è una riga, `<th>` una cella di intestazione, `<td>` una cella normale
- `<thead>`, `<tbody>` e `<tfoot>` raggruppano le righe
- `<caption>` dà un titolo alla tabella
- `colspan="2"` fa occupare a una cella due colonne

# Esempio
```html
<tr><td colspan="2">Totale: 150</td></tr>
```

# Esercizio
Completa la tabella dei mostri: intestazioni nella `thead`, due righe di dati nella `tbody` e un piede con una cella che occupa entrambe le colonne.

# Codice
```html
<table>
  <___>Bestiario</caption>
  <thead>
    <tr><___>Mostro</th><th>Vita</th></tr>
  </thead>
  <___>
    <tr><td>Slime</td><td>10</td></tr>
    <tr><td>Drago</td><___>300</td></tr>
  </tbody>
  <tfoot>
    <tr><td ___="2">2 mostri</td></tr>
  </tfoot>
</table>
```

# Test
```javascript
check("titolo", text("table caption") === "Bestiario", "manca <caption>");
check("intestazioni", all("thead th").length === 2, "servono 2 celle <th> nella thead");
check("righe di dati", all("tbody tr").length === 2, "servono 2 righe nella tbody");
check("cella drago", all("tbody tr:nth-child(2) td").map((c) => c.textContent).join(",") === "Drago,300", "la seconda riga deve contenere Drago e 300");
check("piede", el("tfoot td") && el("tfoot td").colSpan === 2, "la cella del piede deve avere colspan=\"2\"");
```

# Suggerimenti
1. Il titolo della tabella si apre con `<caption>`; le intestazioni con `<th>`.
2. Il corpo della tabella si apre con `<tbody>`, le celle normali con `<td>`.
3. Per occupare due colonne serve l'attributo `colspan`.

# Soluzione
```html
<table>
  <caption>Bestiario</caption>
  <thead>
    <tr><th>Mostro</th><th>Vita</th></tr>
  </thead>
  <tbody>
    <tr><td>Slime</td><td>10</td></tr>
    <tr><td>Drago</td><td>300</td></tr>
  </tbody>
  <tfoot>
    <tr><td colspan="2">2 mostri</td></tr>
  </tfoot>
</table>
```
