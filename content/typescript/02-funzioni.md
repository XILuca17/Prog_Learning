---
title: Funzioni tipizzate
type: code
xp: 25
---

# Spiegazione
Nelle funzioni si indicano i tipi dei **parametri** e del valore **restituito**:

```typescript
function somma(a: number, b: number): number {
  return a + b;
}
```

Un parametro facoltativo si indica con `?`, oppure gli si dà un valore predefinito:

```typescript
function saluta(nome: string, punto: string = "!"): string {
  return "Ciao " + nome + punto;
}
```

In modalità `strict` ogni parametro **deve** avere un tipo.

# Esempio
```typescript
const quadrato = (n: number): number => n * n;
console.log(quadrato(7));
```

# Esercizio
Scrivi la funzione `iniziali(nome: string, cognome: string): string` che restituisce le iniziali maiuscole con i punti. Esempio: `iniziali("ada", "lovelace")` → `"A.L."`

Poi scrivi `ripeti(testo: string, volte: number = 2): string` che ripete il testo, separato da spazi. Esempio: `ripeti("bip")` → `"bip bip"`.

# Codice
```typescript
// scrivi qui le due funzioni

```

# Test
```typescript
eq("ada lovelace", iniziali("ada", "lovelace"), "A.L.");
eq("Grace Hopper", iniziali("Grace", "Hopper"), "G.H.");
eq("ripeti predefinito", ripeti("bip"), "bip bip");
eq("ripeti 3", ripeti("go", 3), "go go go");
eq("ripeti 1", ripeti("ok", 1), "ok");
```

# Suggerimenti
1. `nome[0]` è la prima lettera; `.toUpperCase()` la rende maiuscola.
2. Per `ripeti` puoi creare un array con `new Array(volte).fill(testo)` e unirlo con `.join(" ")`.
3. Ricorda di scrivere i tipi di tutti i parametri e del risultato.

# Soluzione
```typescript
function iniziali(nome: string, cognome: string): string {
  return nome[0].toUpperCase() + "." + cognome[0].toUpperCase() + ".";
}

function ripeti(testo: string, volte: number = 2): string {
  return new Array(volte).fill(testo).join(" ");
}
```
