---
title: "Boss: il validatore di moduli"
type: boss
xp: 150
---

# Spiegazione
La Sfinge dei Dati ti chiede di costruire un validatore **completamente tipizzato**: dato lo schema di un modulo, il tipo del risultato deve essere dedotto in automatico. Userai **generici, keyof, tipi mappati, type guard e il tipo Risultato**.

# Esempio
```typescript
type Valori<S> = { [K in keyof S]: string };
```

# Esercizio
Uno **schema** associa a ogni campo una regola: `"testo"`, `"numero"` o `"email"`. Il validatore riceve dati sconosciuti e restituisce un `Risultato` con i valori convertiti o con gli errori campo per campo.

# Codice
```typescript
type Regola = "testo" | "numero" | "email";
type Schema = Record<string, Regola>;

type TipoDi<R extends Regola> = R extends "numero" ? number : string;
type Valori<S extends Schema> = { [K in keyof S]: TipoDi<S[K]> };

type Risultato<T> = { ok: true; valore: T } | { ok: false; errori: Record<string, string> };

function controllaCampo(regola: Regola, v: unknown): string | null {
  return null;
}

function valida<S extends Schema>(schema: S, dati: unknown): Risultato<Valori<S>> {
  return { ok: false, errori: {} };
}
```

# Fase 1
Scrivi `controllaCampo(regola, v)`: restituisce `null` se il valore è valido, altrimenti un messaggio. `testo`: stringa non vuota (`"obbligatorio"`). `numero`: un numero o una stringa che rappresenta un numero (`"deve essere un numero"`). `email`: stringa con una `@` e un punto dopo (`"email non valida"`).

# Test 1
```typescript
eq("testo ok", controllaCampo("testo", "Ada"), null);
eq("testo vuoto", controllaCampo("testo", ""), "obbligatorio");
eq("numero da stringa", controllaCampo("numero", "42"), null);
eq("non numero", controllaCampo("numero", "tanti"), "deve essere un numero");
eq("email ok", controllaCampo("email", "ada@pixel.it"), null);
eq("email rotta", controllaCampo("email", "ada.pixel"), "email non valida");
```

# Fase 2
Scrivi `valida(schema, dati)`: se `dati` non è un oggetto, errore `{ _: "dati non validi" }`. Altrimenti controlla ogni campo dello schema e, se ci sono errori, restituisci `{ ok: false, errori }` con un messaggio per ogni campo sbagliato.

# Test 2
```typescript
const schema = { nome: "testo", eta: "numero", email: "email" } as const;
eq("non oggetto", valida(schema, 42), { ok: false, errori: { _: "dati non validi" } });
eq("errori", valida(schema, { nome: "", eta: "x", email: "a@b.it" }), { ok: false, errori: { nome: "obbligatorio", eta: "deve essere un numero" } });
```

# Fase 3
Quando tutto è valido, `valida` restituisce `{ ok: true, valore }` con i campi convertiti: i `numero` diventano veri numeri. Il tipo di `valore` deve essere dedotto dallo schema (per esempio `valore.eta` è un `number`).

# Test 3
```typescript
const s = { nome: "testo", eta: "numero" } as const;
const r = valida(s, { nome: "Ada", eta: "36" });
eq("valido", r, { ok: true, valore: { nome: "Ada", eta: 36 } });
if (r.ok) {
  const anniFra10: number = r.valore.eta + 10;
  eq("tipo dedotto", anniFra10, 46);
}
```

# Suggerimenti
1. In `controllaCampo` usa uno `switch (regola)`; per i numeri `Number(v)` e `Number.isNaN`, attenzione alle stringhe vuote; per l'email una regex come `/^[^@\s]+@[^@\s]+\.[^@\s]+$/`.
2. In `valida` controlla `typeof dati !== "object" || dati === null`, poi converti con `const d = dati as Record<string, unknown>;` e scorri `Object.keys(schema)`.
3. Costruisci il valore in un `Record<string, unknown>` e alla fine restituiscilo con `as Valori<S>`.

# Soluzione
```typescript
type Regola = "testo" | "numero" | "email";
type Schema = Record<string, Regola>;

type TipoDi<R extends Regola> = R extends "numero" ? number : string;
type Valori<S extends Schema> = { [K in keyof S]: TipoDi<S[K]> };

type Risultato<T> = { ok: true; valore: T } | { ok: false; errori: Record<string, string> };

function controllaCampo(regola: Regola, v: unknown): string | null {
  switch (regola) {
    case "testo":
      return typeof v === "string" && v.length > 0 ? null : "obbligatorio";
    case "numero":
      return (typeof v === "number" || (typeof v === "string" && v.trim() !== "")) && !Number.isNaN(Number(v)) ? null : "deve essere un numero";
    case "email":
      return typeof v === "string" && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v) ? null : "email non valida";
  }
}

function valida<S extends Schema>(schema: S, dati: unknown): Risultato<Valori<S>> {
  if (typeof dati !== "object" || dati === null) return { ok: false, errori: { _: "dati non validi" } };
  const d = dati as Record<string, unknown>;
  const errori: Record<string, string> = {};
  const valore: Record<string, unknown> = {};
  for (const campo of Object.keys(schema)) {
    const regola = schema[campo];
    const problema = controllaCampo(regola, d[campo]);
    if (problema) errori[campo] = problema;
    else valore[campo] = regola === "numero" ? Number(d[campo]) : d[campo];
  }
  if (Object.keys(errori).length) return { ok: false, errori };
  return { ok: true, valore: valore as Valori<S> };
}
```
