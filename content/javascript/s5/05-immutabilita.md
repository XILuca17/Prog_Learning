---
title: Immutabilità
type: order
xp: 30
---

# Spiegazione
Molti bug nascono da oggetti modificati "di nascosto". Lo stile **immutabile** non cambia mai i dati: crea nuove versioni.

- `const` impedisce di riassegnare la variabile, ma l'oggetto si può ancora modificare!
- `Object.freeze(obj)` blocca le modifiche (solo al primo livello)
- per aggiornare si crea una copia: `{ ...stato, punti: stato.punti + 1 }`, `[...lista, nuovo]`
- metodi che **non** modificano: `map`, `filter`, `slice`, `concat`, `toSorted()`, `toReversed()`, `with(i, v)`

È lo stile usato da librerie come React per gestire lo stato delle app.

# Esempio
```javascript
const stato = Object.freeze({ vite: 3 });
const nuovo = { ...stato, vite: stato.vite - 1 };
console.log(stato.vite, nuovo.vite);   // 3 2
```

# Esercizio
Riordina le righe del "riduttore" `aggiorna(stato, azione)`: in base al tipo di azione restituisce un **nuovo** stato del gioco, senza mai modificare quello vecchio.

# Codice
```javascript
function aggiorna(stato, azione) {
  switch (azione.tipo) {
    case "colpito":
      return { ...stato, vite: Math.max(0, stato.vite - 1) };
    case "raccogli":
      return { ...stato, zaino: [...stato.zaino, azione.oggetto] };
    default:
      return stato;
  }
}
```

# Test
```javascript
const s0 = Object.freeze({ vite: 1, zaino: Object.freeze(["spada"]) });
const s1 = aggiorna(s0, { tipo: "colpito" });
eq("colpito", s1.vite, 0);
eq("non sotto zero", aggiorna(s1, { tipo: "colpito" }).vite, 0);
const s2 = aggiorna(s0, { tipo: "raccogli", oggetto: "mappa" });
eq("raccogli", s2.zaino, ["spada", "mappa"]);
eq("vecchio intatto", s0.zaino, ["spada"]);
check("azione sconosciuta", aggiorna(s0, { tipo: "balla" }) === s0);
```

# Suggerimenti
1. Dentro lo `switch` ogni `case` è seguito dal suo `return`.
2. Il `default` va per ultimo.
3. Le due `}` finali chiudono lo `switch` e la funzione.

# Soluzione
```javascript
function aggiorna(stato, azione) {
  switch (azione.tipo) {
    case "colpito":
      return { ...stato, vite: Math.max(0, stato.vite - 1) };
    case "raccogli":
      return { ...stato, zaino: [...stato.zaino, azione.oggetto] };
    default:
      return stato;
  }
}
```
