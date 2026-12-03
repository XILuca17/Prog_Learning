---
title: "Parametri opzionali e predefiniti"
type: code
xp: 25
---

# Spiegazione
Un parametro con `?` può mancare (vale `undefined`); uno con `= valore` ha un valore predefinito:

```typescript
function saluta(nome: string, titolo?: string): string {
  return titolo ? `${titolo} ${nome}` : nome;
}
function potenza(b: number, e = 2): number { return b ** e; }
```

# Esempio
```typescript
function ripeti(s: string, volte = 2): string {
  return s.repeat(volte);
}
console.log(ripeti("ah"), ripeti("eh", 3));
```

# Esercizio
Scrivi `firma(nome: string, ruolo?: string): string` → `"Ada"` oppure `"Ada, maga"` se il ruolo c'è.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("senza ruolo", firma("Ada"), "Ada");
eq("con ruolo", firma("Ada", "maga"), "Ada, maga");
```

# Suggerimenti
1. `ruolo?: string`
2. Un ternario sul ruolo.

# Soluzione
```typescript
function firma(nome: string, ruolo?: string): string {
  return ruolo ? `${nome}, ${ruolo}` : nome;
}
```
