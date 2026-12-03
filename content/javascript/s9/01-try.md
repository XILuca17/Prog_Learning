---
title: "Gestire gli errori: try/catch"
type: code
xp: 25
---

# Spiegazione
Se un'operazione può fallire, mettila in un `try`: in caso di errore si salta al `catch` invece di fermare il programma.

```javascript
try {
  oggettoCheNonEsiste.metodo();
} catch (err) {
  console.log("Qualcosa è andato storto:", err.message);
}
```

# Esempio
```javascript
try {
  null.x;
} catch (e) {
  console.log("errore preso");
}
```

# Esercizio
Definisci `leggiPrimo(lista)`: restituisce `lista[0].toUpperCase()`; se qualcosa va storto (lista vuota, elemento non stringa…) restituisce `"?"`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("ok", leggiPrimo(["ada"]), "ADA");
eq("vuota", leggiPrimo([]), "?");
eq("numero", leggiPrimo([5]), "?");
```

# Suggerimenti
1. Metti il `return` dentro `try`.
2. Nel `catch` restituisci `"?"`.

# Soluzione
```javascript
function leggiPrimo(lista) {
  try {
    return lista[0].toUpperCase();
  } catch (e) {
    return "?";
  }
}
```
