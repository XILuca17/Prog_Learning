---
title: "Boss: la macchina a stati"
type: boss
xp: 130
---

# Spiegazione
Il Golem dei Tipi custodisce un distributore automatico impazzito. Per fermarlo serve una **macchina a stati** a prova di errore: **unioni discriminate, narrowing, tuple, enum di stringhe e `never`**.

# Esempio
```typescript
type Semaforo = { stato: "rosso" } | { stato: "verde"; secondi: number };
```

# Esercizio
Il distributore può essere in tre stati:

- `{ fase: "attesa" }`
- `{ fase: "monete"; credito: number }`
- `{ fase: "erogazione"; prodotto: string; resto: number }`

e riceve eventi: `{ tipo: "moneta"; valore: number }`, `{ tipo: "scegli"; prodotto: string; prezzo: number }`, `{ tipo: "ritira" }`.

# Codice
```typescript
type StatoD =
  | { fase: "attesa" }
  | { fase: "monete"; credito: number }
  | { fase: "erogazione"; prodotto: string; resto: number };

type Evento =
  | { tipo: "moneta"; valore: number }
  | { tipo: "scegli"; prodotto: string; prezzo: number }
  | { tipo: "ritira" };

function transizione(s: StatoD, e: Evento): StatoD {
  return s;
}

function descrivi(s: StatoD): string {
  return "";
}
```

# Fase 1
Le monete: dallo stato `attesa` o `monete`, l'evento `moneta` porta a `monete` con il credito aumentato. Gli eventi non validi lasciano lo stato invariato.

# Test 1
```typescript
const s1 = transizione({ fase: "attesa" }, { tipo: "moneta", valore: 2 });
eq("prima moneta", s1, { fase: "monete", credito: 2 });
eq("seconda moneta", transizione(s1, { tipo: "moneta", valore: 1 }), { fase: "monete", credito: 3 });
eq("ritira senza nulla", transizione({ fase: "attesa" }, { tipo: "ritira" }), { fase: "attesa" });
```

# Fase 2
La scelta: in `monete`, l'evento `scegli` porta a `erogazione` se il credito basta (con il resto), altrimenti lo stato non cambia. In `erogazione`, l'evento `ritira` riporta in `attesa`.

# Test 2
```typescript
const pronto: StatoD = { fase: "monete", credito: 5 };
eq("scegli", transizione(pronto, { tipo: "scegli", prodotto: "succo", prezzo: 3 }), { fase: "erogazione", prodotto: "succo", resto: 2 });
eq("credito insufficiente", transizione(pronto, { tipo: "scegli", prodotto: "panino", prezzo: 9 }), pronto);
eq("ritira", transizione({ fase: "erogazione", prodotto: "succo", resto: 2 }, { tipo: "ritira" }), { fase: "attesa" });
eq("moneta durante l'erogazione", transizione({ fase: "erogazione", prodotto: "x", resto: 0 }, { tipo: "moneta", valore: 1 }).fase, "erogazione");
```

# Fase 3
`descrivi(s)` restituisce un testo per lo schermo: `"Inserisci monete"`, `"Credito: 5"` oppure `"Ritira succo (resto 2)"`. Usa uno `switch` esaustivo con il controllo `never`.

# Test 3
```typescript
eq("attesa", descrivi({ fase: "attesa" }), "Inserisci monete");
eq("monete", descrivi({ fase: "monete", credito: 5 }), "Credito: 5");
eq("erogazione", descrivi({ fase: "erogazione", prodotto: "succo", resto: 2 }), "Ritira succo (resto 2)");
```

# Suggerimenti
1. In `transizione` fai uno `switch (e.tipo)` e, dentro ogni caso, controlla `s.fase` per restringere il tipo dello stato.
2. Nel caso `scegli`: `if (s.fase === "monete" && s.credito >= e.prezzo) return { fase: "erogazione", prodotto: e.prodotto, resto: s.credito - e.prezzo };`
3. In `descrivi`, nel `default` scrivi `const mai: never = s; return mai;`.

# Soluzione
```typescript
type StatoD =
  | { fase: "attesa" }
  | { fase: "monete"; credito: number }
  | { fase: "erogazione"; prodotto: string; resto: number };

type Evento =
  | { tipo: "moneta"; valore: number }
  | { tipo: "scegli"; prodotto: string; prezzo: number }
  | { tipo: "ritira" };

function transizione(s: StatoD, e: Evento): StatoD {
  switch (e.tipo) {
    case "moneta":
      if (s.fase === "attesa") return { fase: "monete", credito: e.valore };
      if (s.fase === "monete") return { fase: "monete", credito: s.credito + e.valore };
      return s;
    case "scegli":
      if (s.fase === "monete" && s.credito >= e.prezzo) {
        return { fase: "erogazione", prodotto: e.prodotto, resto: s.credito - e.prezzo };
      }
      return s;
    case "ritira":
      return s.fase === "erogazione" ? { fase: "attesa" } : s;
  }
}

function descrivi(s: StatoD): string {
  switch (s.fase) {
    case "attesa":
      return "Inserisci monete";
    case "monete":
      return `Credito: ${s.credito}`;
    case "erogazione":
      return `Ritira ${s.prodotto} (resto ${s.resto})`;
    default: {
      const mai: never = s;
      return mai;
    }
  }
}
```
