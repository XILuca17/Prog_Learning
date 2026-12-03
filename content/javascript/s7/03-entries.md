---
title: "Scorrere un oggetto"
type: code
xp: 25
---

# Spiegazione
- `Object.keys(o)` → array delle chiavi
- `Object.values(o)` → array dei valori
- `Object.entries(o)` → array di coppie `[chiave, valore]`

```javascript
for (const [nome, voto] of Object.entries(voti)) { ... }
```

# Esempio
```javascript
const voti = { Ada: 9, Bob: 6 };
for (const [nome, voto] of Object.entries(voti)) {
  console.log(nome, voto);
}
```

# Esercizio
Definisci `promossi(voti)`: i nomi (in ordine alfabetico) con voto **almeno 6**.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("promossi", promossi({ Zoe: 7, Bob: 5, Ada: 6 }), ["Ada", "Zoe"]);
```

# Suggerimenti
1. Parti da `Object.entries(voti)`.
2. Filtra le coppie con voto ≥ 6, prendi i nomi e ordina.

# Soluzione
```javascript
function promossi(voti) {
  return Object.entries(voti).filter(([n, v]) => v >= 6).map(([n]) => n).sort();
}
```
