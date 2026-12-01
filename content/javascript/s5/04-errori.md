---
title: Errori personalizzati
type: bug
xp: 30
---

# Spiegazione
Con `throw` lanci un errore; con `try/catch/finally` lo gestisci. Puoi creare errori tuoi estendendo `Error`:

```javascript
class ErroreValidazione extends Error {
  constructor(campo, messaggio) {
    super(messaggio);               // imposta message
    this.name = "ErroreValidazione"; // utile nei log
    this.campo = campo;
  }
}

try {
  throw new ErroreValidazione("email", "email non valida");
} catch (e) {
  if (e instanceof ErroreValidazione) console.log(e.campo);
  else throw e;                     // rilancia gli errori che non sai gestire
}
```

Da ES2022 puoi collegare la causa: `new Error("caricamento fallito", { cause: e })`.

# Esempio
```javascript
function analizza(json) {
  try {
    return JSON.parse(json);
  } catch (e) {
    throw new Error("JSON non valido", { cause: e });
  }
}
```

# Esercizio
`registra(utente)` deve validare un oggetto `{ nome, eta }`: se il nome manca lancia `ErroreCampo("nome", "nome obbligatorio")`, se l'età non è un numero ≥ 0 lancia `ErroreCampo("eta", "età non valida")`; altrimenti restituisce `"ok"`. Correggi i bug.

# Codice
```javascript
class ErroreCampo extends Error {
  constructor(campo, messaggio) {
    this.campo = campo;
    super(messaggio);
    this.name = "ErroreCampo";
  }
}

function registra(utente) {
  if (!utente.nome) throw ErroreCampo("nome", "nome obbligatorio");
  if (typeof utente.eta !== "number" || utente.eta < 0) throw new ErroreCampo("eta", "età non valida");
  return "ok";
}
```

# Test
```javascript
eq("valido", registra({ nome: "Ada", eta: 36 }), "ok");
try {
  registra({ eta: 3 });
  check("manca il nome", false, "doveva lanciare un errore");
} catch (e) {
  check("manca il nome", e instanceof ErroreCampo && e.campo === "nome" && e.message === "nome obbligatorio", String(e));
}
try {
  registra({ nome: "Bob", eta: "dieci" });
  check("età sbagliata", false, "doveva lanciare un errore");
} catch (e) {
  check("età sbagliata", e instanceof Error && e.campo === "eta" && e.name === "ErroreCampo", String(e));
}
```

# Suggerimenti
1. In una classe derivata devi chiamare `super(...)` **prima** di usare `this`.
2. Le classi si istanziano con `new`: `throw new ErroreCampo(...)`.

# Soluzione
```javascript
class ErroreCampo extends Error {
  constructor(campo, messaggio) {
    super(messaggio);
    this.campo = campo;
    this.name = "ErroreCampo";
  }
}

function registra(utente) {
  if (!utente.nome) throw new ErroreCampo("nome", "nome obbligatorio");
  if (typeof utente.eta !== "number" || utente.eta < 0) throw new ErroreCampo("eta", "età non valida");
  return "ok";
}
```
