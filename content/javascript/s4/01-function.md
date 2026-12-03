---
title: "Definire una funzione"
type: code
xp: 25
---

# Spiegazione
Una **funzione** è un pezzo di codice con un nome, da usare quando serve. Si definisce con `function` e si chiama con le parentesi:

```javascript
function saluta() {
  console.log("Ciao!");
}

saluta();
saluta();
```

# Esempio
```javascript
function urla() {
  console.log("AAAH!");
}
urla();
```

# Esercizio
Definisci la funzione `fanfara()` che stampa `Ta-da!`, poi **chiamala due volte**.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
check("fanfara definita", typeof fanfara === "function");
check("stampata due volte", OUTPUT.split("Ta-da!").length - 1 === 2, "Ta-da! deve comparire 2 volte");
```

# Suggerimenti
1. `function fanfara() { ... }`
2. Poi scrivi `fanfara();` due volte.

# Soluzione
```javascript
function fanfara() {
  console.log("Ta-da!");
}
fanfara();
fanfara();
```
