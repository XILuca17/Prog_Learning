---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le sue regole.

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
Scrivi `pedaggio(eta)`: 0 sotto i 10 anni, 5 dai 10 ai 64, 2 dai 65 in su.

# Test 1
```javascript
eq("bambino", pedaggio(6), 0);
eq("adulto", pedaggio(30), 5);
eq("10 anni", pedaggio(10), 5);
eq("anziano", pedaggio(70), 2);
```

# Suggerimenti 1
1. `if (eta < 10) return 0;`
2. Poi `else if (eta < 65) return 5;` e infine `return 2;`.

# Fase 2
Scrivi `puoPassare(eta, monete)`: vero se le monete bastano a pagare il pedaggio.

# Test 2
```javascript
eq("bastano", puoPassare(30, 5), true);
eq("non bastano", puoPassare(30, 4), false);
eq("gratis", puoPassare(5, 0), true);
```

# Suggerimenti 2
1. Usa `pedaggio(eta)`.
2. `return monete >= pedaggio(eta);`

# Fase 3
Scrivi `messaggio(eta, monete)`: `"Passa pure"` se può passare, altrimenti `"Ti mancano N monete"`.

# Test 3
```javascript
eq("passa", messaggio(30, 9), "Passa pure");
eq("mancano", messaggio(30, 2), "Ti mancano 3 monete");
```

# Suggerimenti 3
1. Usa `puoPassare`.
2. Una template string: `` `Ti mancano ${pedaggio(eta) - monete} monete` ``.

# Suggerimenti
1. `if (eta < 10) return 0;`
2. Poi `else if (eta < 65) return 5;` e infine `return 2;`.

# Soluzione
```javascript
function pedaggio(eta) {
  if (eta < 10) return 0;
  else if (eta < 65) return 5;
  return 2;
}

function puoPassare(eta, monete) {
  return monete >= pedaggio(eta);
}

function messaggio(eta, monete) {
  return puoPassare(eta, monete) ? "Passa pure" : `Ti mancano ${pedaggio(eta) - monete} monete`;
}
```
