---
title: Type alias, tuple ed enum
type: code
xp: 25
---

# Spiegazione
Con `type` dai un nome a un tipo e lo riusi:

```typescript
type Coordinate = [number, number];          // tupla: lunghezza e tipi fissi
type Id = string | number;
type Utente = { id: Id; nome: string; ruolo?: "admin" | "utente" };
```

Una **tupla** è un array con un numero preciso di elementi, ognuno con il suo tipo: `[string, number]`.

Gli **enum** raccolgono costanti con un nome:

```typescript
enum Direzione { Su, Giu, Sinistra, Destra }     // valori 0, 1, 2, 3
enum Colore { Rosso = "ROSSO", Verde = "VERDE" } // enum di stringhe
```

Spesso, al posto degli enum, si preferisce un'unione di stringhe: `type Dir = "su" | "giu"`.

# Esempio
```typescript
type Punto = [x: number, y: number];
const distanza = ([x1, y1]: Punto, [x2, y2]: Punto): number => Math.abs(x1 - x2) + Math.abs(y1 - y2);
console.log(distanza([0, 0], [3, 4]));   // 7
```

# Esercizio
Definisci:

1. l'enum `Direzione` con `Su`, `Giu`, `Sinistra`, `Destra`
2. il tipo `Posizione` come tupla `[number, number]`
3. la funzione `muovi(p: Posizione, d: Direzione): Posizione` (Su diminuisce y, Giu la aumenta, Sinistra diminuisce x, Destra la aumenta)

# Codice
```typescript
// scrivi qui

```

# Test
```typescript
const partenza: Posizione = [2, 2];
eq("su", muovi(partenza, Direzione.Su), [2, 1]);
eq("destra", muovi(partenza, Direzione.Destra), [3, 2]);
eq("giù e sinistra", muovi(muovi(partenza, Direzione.Giu), Direzione.Sinistra), [1, 3]);
eq("partenza intatta", partenza, [2, 2]);
```

# Suggerimenti
1. `enum Direzione { Su, Giu, Sinistra, Destra }` e `type Posizione = [number, number];`
2. In `muovi` destruttura la tupla: `const [x, y] = p;` e usa uno `switch` sulla direzione.
3. Restituisci sempre una **nuova** tupla, ad esempio `return [x, y - 1];`

# Soluzione
```typescript
enum Direzione { Su, Giu, Sinistra, Destra }

type Posizione = [number, number];

function muovi(p: Posizione, d: Direzione): Posizione {
  const [x, y] = p;
  switch (d) {
    case Direzione.Su: return [x, y - 1];
    case Direzione.Giu: return [x, y + 1];
    case Direzione.Sinistra: return [x - 1, y];
    case Direzione.Destra: return [x + 1, y];
  }
}
```
