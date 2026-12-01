---
title: "Boss finale: il sistema a plugin"
type: boss
xp: 200
---

# Spiegazione
L'ultimo guardiano di TypeScript è l'**Architetto**: vuole un sistema a plugin tipizzato, come quelli degli editor di codice. Userai **interfacce, classi astratte, generici vincolati, Map, unioni discriminate e Risultato**.

# Esempio
```typescript
interface Plugin { nome: string; esegui(testo: string): string }
```

# Esercizio
Un `Plugin` trasforma un testo. Il `Registro` li gestisce e li applica in sequenza (una "pipeline").

# Codice
```typescript
interface Plugin {
  readonly nome: string;
  readonly priorita: number;
  esegui(testo: string): string;
}

abstract class PluginBase implements Plugin {
  constructor(public readonly nome: string, public readonly priorita = 0) {}
  abstract esegui(testo: string): string;
}

class Maiuscolo extends PluginBase {}

class Sostituisci extends PluginBase {}

type Esito = { ok: true; testo: string; usati: string[] } | { ok: false; plugin: string; errore: string };

class Registro {}
```

# Fase 1
Completa i due plugin: `Maiuscolo` (nome `"maiuscolo"`) trasforma il testo in maiuscolo; `Sostituisci(da, a, priorita?)` (nome `"sostituisci"`) sostituisce **tutte** le occorrenze di `da` con `a`.

# Test 1
```typescript
eq("maiuscolo", new Maiuscolo().esegui("ciao"), "CIAO");
eq("nome", new Maiuscolo().nome, "maiuscolo");
eq("sostituisci", new Sostituisci("a", "4").esegui("banana"), "b4n4n4");
eq("priorità", new Sostituisci("x", "y", 5).priorita, 5);
```

# Fase 2
`Registro`: `registra(p)` aggiunge un plugin (restituisce `false` se ce n'è già uno con lo stesso nome), `nomi()` restituisce i nomi ordinati per priorità **decrescente** (a parità, per nome).

# Test 2
```typescript
const r = new Registro();
eq("registra", r.registra(new Maiuscolo("maiuscolo", 1)), true);
r.registra(new Sostituisci("e", "3", 9));
eq("doppione", r.registra(new Maiuscolo()), false);
eq("nomi per priorità", r.nomi(), ["sostituisci", "maiuscolo"]);
```

# Fase 3
`esegui(testo)` applica i plugin in ordine di priorità e restituisce un `Esito`. Se un plugin lancia un errore, la pipeline si ferma e l'esito è `{ ok: false, plugin, errore }` con il messaggio.

# Test 3
```typescript
class Rotto extends PluginBase {
  esegui(): string { throw new Error("guasto"); }
}
const r3 = new Registro();
r3.registra(new Maiuscolo("maiuscolo", 1));
r3.registra(new Sostituisci("e", "3", 9));
eq("pipeline", r3.esegui("bene"), { ok: true, testo: "B3N3", usati: ["sostituisci", "maiuscolo"] });
r3.registra(new Rotto("rotto", 5));
eq("errore", r3.esegui("x"), { ok: false, plugin: "rotto", errore: "guasto" });
```

# Suggerimenti
1. `Maiuscolo` deve passare un nome predefinito: `constructor(nome = "maiuscolo", priorita = 0) { super(nome, priorita); }`. Per sostituire tutte le occorrenze usa `testo.split(da).join(a)` (oppure `replaceAll`).
2. Nel `Registro` usa una `Map<string, Plugin>`; `nomi()` ordina con `(a, b) => b.priorita - a.priorita || a.nome.localeCompare(b.nome)`.
3. In `esegui` scorri i plugin ordinati dentro un `try/catch`: nel `catch` restituisci l'esito negativo con `(e as Error).message`.

# Soluzione
```typescript
interface Plugin {
  readonly nome: string;
  readonly priorita: number;
  esegui(testo: string): string;
}

abstract class PluginBase implements Plugin {
  constructor(public readonly nome: string, public readonly priorita = 0) {}
  abstract esegui(testo: string): string;
}

class Maiuscolo extends PluginBase {
  constructor(nome = "maiuscolo", priorita = 0) {
    super(nome, priorita);
  }
  esegui(testo: string): string {
    return testo.toUpperCase();
  }
}

class Sostituisci extends PluginBase {
  constructor(private da: string, private a: string, priorita = 0) {
    super("sostituisci", priorita);
  }
  esegui(testo: string): string {
    return testo.split(this.da).join(this.a);
  }
}

type Esito = { ok: true; testo: string; usati: string[] } | { ok: false; plugin: string; errore: string };

class Registro {
  private plugin = new Map<string, Plugin>();

  registra(p: Plugin): boolean {
    if (this.plugin.has(p.nome)) return false;
    this.plugin.set(p.nome, p);
    return true;
  }

  private ordinati(): Plugin[] {
    return [...this.plugin.values()].sort((a, b) => b.priorita - a.priorita || a.nome.localeCompare(b.nome));
  }

  nomi(): string[] {
    return this.ordinati().map((p) => p.nome);
  }

  esegui(testo: string): Esito {
    let t = testo;
    const usati: string[] = [];
    for (const p of this.ordinati()) {
      try {
        t = p.esegui(t);
        usati.push(p.nome);
      } catch (e) {
        return { ok: false, plugin: p.nome, errore: (e as Error).message };
      }
    }
    return { ok: true, testo: t, usati };
  }
}
```
