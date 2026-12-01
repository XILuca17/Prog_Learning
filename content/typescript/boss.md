---
title: "Boss: l'inventario tipizzato"
type: boss
xp: 100
---

# Spiegazione
Ultimo ostacolo del mondo TypeScript: un **inventario** in cui i tipi ti proteggono dagli errori. Userai interfacce, tipi unione, classi e generici.

# Esempio
```typescript
type Rarita = "comune" | "raro" | "leggendario";
interface Oggetto { nome: string; rarita: Rarita; valore: number; }
```

# Esercizio
Usa il tipo `Rarita` e l'interfaccia `Oggetto` già scritti. Crea la classe `Inventario` con:

1. `aggiungi(o: Oggetto): void`
2. `perRarita(r: Rarita): string[]` → i nomi degli oggetti di quella rarità, in ordine di inserimento
3. `valoreTotale(): number` → la somma dei valori, dove gli oggetti **leggendari valgono il doppio**
4. `piuPrezioso(): Oggetto | undefined` → l'oggetto con il valore più alto (senza contare il raddoppio), oppure `undefined` se l'inventario è vuoto

# Codice
```typescript
type Rarita = "comune" | "raro" | "leggendario";

interface Oggetto {
  nome: string;
  rarita: Rarita;
  valore: number;
}

class Inventario {
  private oggetti: Oggetto[] = [];
}
```

# Fase 1
Scrivi `aggiungi(o)` e `perRarita(r)`: i nomi degli oggetti di quella rarità.

# Test 1
```typescript
const inv1 = new Inventario();
inv1.aggiungi({ nome: "Bastone", rarita: "comune", valore: 5 });
inv1.aggiungi({ nome: "Spada di luce", rarita: "leggendario", valore: 30 });
inv1.aggiungi({ nome: "Pane", rarita: "comune", valore: 1 });
eq("comuni", inv1.perRarita("comune"), ["Bastone", "Pane"]);
eq("leggendari", inv1.perRarita("leggendario"), ["Spada di luce"]);
eq("rari", inv1.perRarita("raro"), []);
```

# Fase 2
Scrivi `valoreTotale()`: i leggendari valgono il doppio.

# Test 2
```typescript
const inv2 = new Inventario();
eq("vuoto: valore 0", inv2.valoreTotale(), 0);
inv2.aggiungi({ nome: "Bastone", rarita: "comune", valore: 5 });
inv2.aggiungi({ nome: "Anello", rarita: "raro", valore: 40 });
inv2.aggiungi({ nome: "Spada di luce", rarita: "leggendario", valore: 30 });
eq("valore totale", inv2.valoreTotale(), 5 + 40 + 60);
```

# Fase 3
Scrivi `piuPrezioso()`: l'oggetto con il valore più alto, `undefined` se vuoto.

# Test 3
```typescript
const inv3 = new Inventario();
eq("vuoto: nessun prezioso", inv3.piuPrezioso(), undefined);
inv3.aggiungi({ nome: "Bastone", rarita: "comune", valore: 5 });
inv3.aggiungi({ nome: "Anello", rarita: "raro", valore: 40 });
inv3.aggiungi({ nome: "Spada di luce", rarita: "leggendario", valore: 30 });
eq("più prezioso", inv3.piuPrezioso()?.nome, "Anello");
```

# Suggerimenti
1. `perRarita` = `filter` + `map` sul nome.
2. In `valoreTotale` usa `reduce` e un'espressione come `o.rarita === "leggendario" ? o.valore * 2 : o.valore`.
3. Per `piuPrezioso` scorri gli oggetti tenendo il migliore finora (parti da `undefined`).

# Soluzione
```typescript
type Rarita = "comune" | "raro" | "leggendario";

interface Oggetto {
  nome: string;
  rarita: Rarita;
  valore: number;
}

class Inventario {
  private oggetti: Oggetto[] = [];

  aggiungi(o: Oggetto): void {
    this.oggetti.push(o);
  }

  perRarita(r: Rarita): string[] {
    return this.oggetti.filter(o => o.rarita === r).map(o => o.nome);
  }

  valoreTotale(): number {
    return this.oggetti.reduce((s, o) => s + (o.rarita === "leggendario" ? o.valore * 2 : o.valore), 0);
  }

  piuPrezioso(): Oggetto | undefined {
    let migliore: Oggetto | undefined = undefined;
    for (const o of this.oggetti) {
      if (migliore === undefined || o.valore > migliore.valore) migliore = o;
    }
    return migliore;
  }
}
```
