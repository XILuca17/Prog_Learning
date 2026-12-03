---
title: "Classi astratte"
type: code
xp: 25
---

# Spiegazione
Una classe `abstract` non si può creare con `new`: è una base comune. I metodi `abstract` non hanno corpo e **devono** essere scritti dalle sottoclassi.

```typescript
abstract class Nemico {
  constructor(public nome: string) {}
  abstract danno(): number;
  descrivi(): string { return `${this.nome} fa ${this.danno()} danni`; }
}
```

# Esempio
```typescript
abstract class Veicolo {
  abstract ruote(): number;
}
class Auto extends Veicolo {
  ruote(): number { return 4; }
}
console.log(new Auto().ruote());
```

# Esercizio
Data la classe astratta `Nemico` (già scritta), crea `Slime` (danno 2) e `Drago` (danno 30, ma 60 se il nome contiene `"Antico"`).

# Codice
```typescript
abstract class Nemico {
  constructor(public nome: string) {}
  abstract danno(): number;
  descrivi(): string {
    return `${this.nome} fa ${this.danno()} danni`;
  }
}

// scrivi qui Slime e Drago
```

# Test
```typescript
eq("slime", new Slime("Blob").descrivi(), "Blob fa 2 danni");
eq("drago", new Drago("Fumo").danno(), 30);
eq("antico", new Drago("Drago Antico").danno(), 60);
// @ts-expect-error: una classe astratta non si crea
new Nemico("x");
```

# Suggerimenti
1. `class Slime extends Nemico { danno(): number { return 2; } }`
2. Nel Drago usa `this.nome.includes("Antico")`.

# Soluzione
```typescript
abstract class Nemico {
  constructor(public nome: string) {}
  abstract danno(): number;
  descrivi(): string {
    return `${this.nome} fa ${this.danno()} danni`;
  }
}

class Slime extends Nemico {
  danno(): number {
    return 2;
  }
}

class Drago extends Nemico {
  danno(): number {
    return this.nome.includes("Antico") ? 60 : 30;
  }
}
```
