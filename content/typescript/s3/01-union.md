---
title: "Più tipi possibili: union"
type: code
xp: 25
---

# Spiegazione
Il simbolo `|` crea un'**unione**: il valore può essere di uno qualsiasi dei tipi.

```typescript
let id: number | string;
id = 42;      // ok
id = "A42";   // ok
id = true;    // errore
```

# Esempio
```typescript
function stampaId(id: number | string): void {
  console.log(`ID: ${id}`);
}
stampaId(7);
stampaId("X7");
```

# Esercizio
Scrivi `formatta(id: number | string): string`: restituisce `"#"` seguito dall'id (es. `"#7"` o `"#A7"`).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("numero", formatta(7), "#7");
eq("stringa", formatta("A7"), "#A7");
// @ts-expect-error: boolean non è ammesso
formatta(true);
```

# Suggerimenti
1. Il parametro è `id: number | string`.
2. Una template string va bene per entrambi i tipi.

# Soluzione
```typescript
function formatta(id: number | string): string {
  return `#${id}`;
}
```
