---
title: "Map: dizionari veri"
type: code
xp: 25
---

# Spiegazione
Una `Map` associa chiavi e valori come un oggetto, ma le chiavi possono essere di **qualsiasi tipo** e ha metodi comodi:

```javascript
const m = new Map();
m.set("spada", 50);
m.get("spada");     // 50
m.has("arco");      // false
m.size;             // 1
```

# Esempio
```javascript
const m = new Map([["a", 1]]);
m.set("b", 2);
console.log(m.size, m.get("b"));
```

# Esercizio
Definisci `raggruppa(parole)`: una `Map` da lunghezza (numero) → array delle parole di quella lunghezza, nell'ordine in cui compaiono.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const g = raggruppa(["re", "elfo", "su", "orco"]);
eq("lunghezza 2", g.get(2), ["re", "su"]);
eq("lunghezza 4", g.get(4), ["elfo", "orco"]);
eq("gruppi", g.size, 2);
```

# Suggerimenti
1. Se la chiave non c'è: `m.set(p.length, [])`.
2. Poi `m.get(p.length).push(p)`.

# Soluzione
```javascript
function raggruppa(parole) {
  const m = new Map();
  for (const p of parole) {
    if (!m.has(p.length)) m.set(p.length, []);
    m.get(p.length).push(p);
  }
  return m;
}
```
