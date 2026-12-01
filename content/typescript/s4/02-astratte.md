---
title: Classi astratte e interfacce
type: code
xp: 30
---

# Spiegazione
Un'**interfaccia** descrive cosa deve saper fare un oggetto; una classe la **implementa** con `implements`:

```typescript
interface Stampabile {
  stampa(): string;
}
class Fattura implements Stampabile {
  stampa() { return "Fattura n. 1"; }
}
```

Una **classe astratta** è a metà strada: può contenere codice comune ma non si può istanziare, e obbliga le sottoclassi a scrivere i metodi `abstract`:

```typescript
abstract class Veicolo {
  constructor(protected velocita: number) {}
  abstract ruote(): number;                      // da implementare
  descrivi() { return `${this.ruote()} ruote a ${this.velocita} km/h`; }
}
```

# Esempio
```typescript
class Bici extends Veicolo {
  ruote() { return 2; }
}
console.log(new Bici(20).descrivi());   // 2 ruote a 20 km/h
```

# Esercizio
Crea:

1. l'interfaccia `Pagabile` con il metodo `costo(): number`
2. la classe astratta `Dipendente` che implementa `Pagabile`, ha `nome` (pubblico, readonly) e il metodo `scheda()` che restituisce `"nome: costo €"`; il metodo `costo` è astratto
3. `Stipendiato` (costruito con nome e stipendio mensile: costo = stipendio) e `AOre` (nome, ore, paga oraria: costo = ore × paga)

# Codice
```typescript
// scrivi qui

```

# Test
```typescript
const squadra: Pagabile[] = [new Stipendiato("Ada", 2000), new AOre("Bob", 10, 15)];
eq("costo totale", squadra.reduce((s, d) => s + d.costo(), 0), 2150);
eq("scheda", new AOre("Cid", 4, 20).scheda(), "Cid: 80 €");
check("istanza", new Stipendiato("X", 1) instanceof Dipendente);
```

# Suggerimenti
1. `interface Pagabile { costo(): number; }`
2. `abstract class Dipendente implements Pagabile { constructor(public readonly nome: string) {} abstract costo(): number; ... }`
3. Le sottoclassi chiamano `super(nome)` e implementano `costo()`.

# Soluzione
```typescript
interface Pagabile {
  costo(): number;
}

abstract class Dipendente implements Pagabile {
  constructor(public readonly nome: string) {}
  abstract costo(): number;
  scheda(): string {
    return `${this.nome}: ${this.costo()} €`;
  }
}

class Stipendiato extends Dipendente {
  constructor(nome: string, private stipendio: number) {
    super(nome);
  }
  costo(): number {
    return this.stipendio;
  }
}

class AOre extends Dipendente {
  constructor(nome: string, private ore: number, private paga: number) {
    super(nome);
  }
  costo(): number {
    return this.ore * this.paga;
  }
}
```
