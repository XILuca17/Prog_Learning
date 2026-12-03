---
title: "Boss: il validatore di incantesimi"
type: boss
xp: 120
---

# Spiegazione
Il boss rifiuta ogni dato sbagliato.

# Esempio
```javascript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```javascript
// scrivi qui
```

# Fase 1
Crea l'errore `IncantesimoNonValido` e la funzione `leggiPotenza(testo)`: converte con `Number(testo)`; se il risultato è `NaN` (usa `Number.isNaN`) lancia `IncantesimoNonValido`.

# Test 1
```javascript
eq("numero", leggiPotenza("7"), 7);
let ok = false;
try { leggiPotenza("forte"); } catch (e) { ok = e instanceof IncantesimoNonValido; }
check("non numero", ok, "deve lanciare IncantesimoNonValido");
```

# Suggerimenti 1
1. `const n = Number(testo);`
2. `if (Number.isNaN(n)) throw new IncantesimoNonValido("...");`

# Fase 2
Scrivi `controlla(potenza)`: lancia `IncantesimoNonValido` se la potenza non è tra 1 e 10, altrimenti la restituisce.

# Test 2
```javascript
eq("valida", controlla(5), 5);
let ok2 = false;
try { controlla(11); } catch (e) { ok2 = e instanceof IncantesimoNonValido; }
check("fuori intervallo", ok2, "11 non è valido");
```

# Suggerimenti 2
1. `if (potenza < 1 || potenza > 10)`
2. Poi `throw`.

# Fase 3
Scrivi `validaTutti(json)`: riceve un testo JSON con un array di stringhe e restituisce le potenze valide, saltando quelle che lanciano `IncantesimoNonValido`.

# Test 3
```javascript
eq("validi", validaTutti('["3", "x", "12", "10"]'), [3, 10]);
```

# Suggerimenti 3
1. `JSON.parse(json)` e poi un ciclo.
2. Per ogni elemento `try { r.push(controlla(leggiPotenza(t))); } catch (e) {}`.

# Suggerimenti
1. `const n = Number(testo);`
2. `if (Number.isNaN(n)) throw new IncantesimoNonValido("...");`

# Soluzione
```javascript
class IncantesimoNonValido extends Error {}

function leggiPotenza(testo) {
  const n = Number(testo);
  if (Number.isNaN(n)) throw new IncantesimoNonValido("non è un numero");
  return n;
}

function controlla(potenza) {
  if (potenza < 1 || potenza > 10) throw new IncantesimoNonValido("fuori intervallo");
  return potenza;
}

function validaTutti(json) {
  const r = [];
  for (const t of JSON.parse(json)) {
    try {
      r.push(controlla(leggiPotenza(t)));
    } catch (e) {
      if (!(e instanceof IncantesimoNonValido)) throw e;
    }
  }
  return r;
}
```
