---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene: tre funzioni sulle stringhe.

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
Scrivi `acronimo(frase)`: le iniziali maiuscole delle parole (`"portable network graphics"` → `"PNG"`).

# Test 1
```javascript
eq("PNG", acronimo("portable network graphics"), "PNG");
eq("due", acronimo("ciao mondo"), "CM");
```

# Suggerimenti 1
1. `frase.split(" ")` e la prima lettera di ogni parola.
2. Accumula le iniziali e poi `toUpperCase()`.

# Fase 2
Scrivi `palindroma(s)`: vera se la stringa, senza spazi e in minuscolo, si legge uguale al contrario.

# Test 2
```javascript
eq("anna", palindroma("Anna"), true);
eq("frase", palindroma("I topi non avevano nipoti"), true);
eq("no", palindroma("pixel"), false);
```

# Suggerimenti 2
1. `const p = s.replaceAll(" ", "").toLowerCase();`
2. Al contrario: `p.split("").reverse().join("")`.

# Fase 3
Scrivi `parolaPiuLunga(frase)`: la parola più lunga (a parità, la prima).

# Test 3
```javascript
eq("lunga", parolaPiuLunga("il drago dormiva sereno"), "dormiva");
eq("parità", parolaPiuLunga("re su"), "re");
```

# Suggerimenti 3
1. Scorri le parole tenendo la migliore.
2. Aggiorna solo se `p.length > migliore.length`.

# Suggerimenti
1. `frase.split(" ")` e la prima lettera di ogni parola.
2. Accumula le iniziali e poi `toUpperCase()`.

# Soluzione
```javascript
function acronimo(frase) {
  let r = "";
  for (const p of frase.split(" ")) r += p[0];
  return r.toUpperCase();
}

function palindroma(s) {
  const p = s.replaceAll(" ", "").toLowerCase();
  return p === p.split("").reverse().join("");
}

function parolaPiuLunga(frase) {
  let migliore = "";
  for (const p of frase.split(" ")) {
    if (p.length > migliore.length) migliore = p;
  }
  return migliore;
}
```
