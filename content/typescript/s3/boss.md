---
title: "Boss: la macchina a stati"
type: boss
xp: 120
---

# Spiegazione
Il boss cambia forma: descrivila con le unioni.

# Esempio
```typescript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```typescript
// scrivi qui
```

# Fase 1
Definisci `Stato` = `{ fase: "fermo" }` | `{ fase: "corre"; velocita: number }` | `{ fase: "salta"; altezza: number }` e `descrivi(s: Stato): string` → `"fermo"`, `"corre a 5"`, `"salta di 2"`.

# Test 1
```typescript
eq("fermo", descrivi({ fase: "fermo" }), "fermo");
eq("corre", descrivi({ fase: "corre", velocita: 5 }), "corre a 5");
eq("salta", descrivi({ fase: "salta", altezza: 2 }), "salta di 2");
```

# Suggerimenti 1
1. Unione di tre oggetti con il discriminante `fase`.
2. Uno `switch (s.fase)`.

# Fase 2
Definisci `Comando = "avanti" | "salta" | "stop"` e `prossimo(s: Stato, c: Comando): Stato`: `"stop"` → fermo; `"avanti"` → corre con velocità +1 (da fermo parte da 1); `"salta"` → salta di altezza 2.

# Test 2
```typescript
eq("parte", prossimo({ fase: "fermo" }, "avanti"), { fase: "corre", velocita: 1 });
eq("accelera", prossimo({ fase: "corre", velocita: 3 }, "avanti"), { fase: "corre", velocita: 4 });
eq("salta", prossimo({ fase: "fermo" }, "salta"), { fase: "salta", altezza: 2 });
eq("stop", prossimo({ fase: "corre", velocita: 3 }, "stop"), { fase: "fermo" });
// @ts-expect-error
prossimo({ fase: "fermo" }, "vola");
```

# Suggerimenti 2
1. Per "avanti": `s.fase === "corre" ? s.velocita + 1 : 1`.
2. Restituisci oggetti letterali del tipo giusto.

# Fase 3
Scrivi `velocitaMassima(storia: Stato[]): number | null`: la velocità più alta tra gli stati `"corre"`, oppure `null` se non ce ne sono.

# Test 3
```typescript
eq("massima", velocitaMassima([{ fase: "corre", velocita: 2 }, { fase: "fermo" }, { fase: "corre", velocita: 7 }]), 7);
eq("nessuna", velocitaMassima([{ fase: "fermo" }]), null);
```

# Suggerimenti 3
1. Parti da `let max: number | null = null;`.
2. Nel ciclo controlla `s.fase === "corre"`.

# Suggerimenti
1. Unione di tre oggetti con il discriminante `fase`.
2. Uno `switch (s.fase)`.

# Soluzione
```typescript
type Stato = { fase: "fermo" } | { fase: "corre"; velocita: number } | { fase: "salta"; altezza: number };

function descrivi(s: Stato): string {
  switch (s.fase) {
    case "fermo":
      return "fermo";
    case "corre":
      return `corre a ${s.velocita}`;
    case "salta":
      return `salta di ${s.altezza}`;
  }
}

type Comando = "avanti" | "salta" | "stop";

function prossimo(s: Stato, c: Comando): Stato {
  if (c === "stop") return { fase: "fermo" };
  if (c === "salta") return { fase: "salta", altezza: 2 };
  return { fase: "corre", velocita: s.fase === "corre" ? s.velocita + 1 : 1 };
}

function velocitaMassima(storia: Stato[]): number | null {
  let max: number | null = null;
  for (const s of storia) {
    if (s.fase === "corre" && (max === null || s.velocita > max)) max = s.velocita;
  }
  return max;
}
```
