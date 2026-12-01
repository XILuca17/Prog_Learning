---
title: Tipi strutturali
type: predict
xp: 30
---

# Spiegazione
TypeScript usa la **tipizzazione strutturale** (detta anche "duck typing"): due tipi sono compatibili se hanno **la stessa forma**, non lo stesso nome.

```typescript
interface Punto { x: number; y: number }
class Vettore { constructor(public x: number, public y: number) {} }
const p: Punto = new Vettore(1, 2);   // ok: ha x e y
```

Un oggetto con **più** proprietà del necessario è compatibile se passato tramite una variabile; ma un **oggetto letterale** con proprietà in più dà errore (controllo delle proprietà in eccesso), per scovare errori di battitura.

Con `satisfies` controlli che un valore rispetti un tipo **senza** perdere le informazioni precise sul suo tipo.

# Esempio
```typescript
const colori = { rosso: "#f00", verde: "#0f0" } satisfies Record<string, string>;
colori.rosso;   // TypeScript sa ancora che esiste "rosso"
```

# Esercizio
Il programma compila senza errori. Prevedi esattamente cosa stampa.

# Codice
```typescript
interface Nominabile { nome: string }
class Gatto { constructor(public nome: string, public vite = 9) {} }
class Robot { nome = "RX-1"; batteria = 80; }

function saluta(n: Nominabile): string {
  return `Ciao ${n.nome}`;
}

const cose: Nominabile[] = [new Gatto("Pixel"), new Robot(), { nome: "Ada" }];
console.log(cose.map(saluta).join(" | "));
const g = new Gatto("Bit", 7);
const n: Nominabile = g;
console.log(n.nome, (n as Gatto).vite, n instanceof Gatto);
const cfg = { porta: 80, host: "local" } satisfies Record<string, string | number>;
console.log(cfg.porta + 1, typeof cfg.host);
```

# Suggerimenti
1. Gatto, Robot e l'oggetto letterale hanno tutti la proprietà `nome`.
2. Assegnare `g` a una variabile di tipo `Nominabile` non cambia l'oggetto: è ancora un `Gatto` con 7 vite.
3. Grazie a `satisfies`, `cfg.porta` resta un numero.

# Soluzione
```
Ciao Pixel | Ciao RX-1 | Ciao Ada
Bit 7 true
81 string
```
