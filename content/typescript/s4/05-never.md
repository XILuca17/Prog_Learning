---
title: "void e never"
type: code
xp: 25
---

# Spiegazione
- `void`: la funzione non restituisce niente di utile
- `never`: la funzione **non termina mai normalmente** (lancia sempre un errore)

`never` serve anche per controllare di aver gestito **tutti** i casi di un'unione: se ne dimentichi uno, l'assegnazione a `never` non compila.

```typescript
function errore(msg: string): never {
  throw new Error(msg);
}
```

# Esempio
```typescript
function log(msg: string): void {
  console.log(`[log] ${msg}`);
}
log("avvio");
```

# Esercizio
Scrivi `fallisci(msg: string): never` che lancia un `Error`, e `colore(s: "rosso" | "verde"): string` che restituisce `"#f00"` o `"#0f0"` e, nel caso impossibile, chiama `fallisci`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("rosso", colore("rosso"), "#f00");
eq("verde", colore("verde"), "#0f0");
let preso = false;
try { fallisci("x"); } catch (e) { preso = true; }
check("fallisci lancia", preso);
```

# Suggerimenti
1. `function fallisci(msg: string): never { throw new Error(msg); }`
2. Nell'ultimo caso `return fallisci(...)`.

# Soluzione
```typescript
function fallisci(msg: string): never {
  throw new Error(msg);
}

function colore(s: "rosso" | "verde"): string {
  if (s === "rosso") return "#f00";
  if (s === "verde") return "#0f0";
  return fallisci(`colore sconosciuto: ${s}`);
}
```
