---
title: "Ereditarietà: extends"
type: code
xp: 25
---

# Spiegazione
Con `extends` una classe **eredita** i metodi di un'altra e può ridefinirne alcuni:

```javascript
class Animale {
  verso() { return "..."; }
}
class Gatto extends Animale {
  verso() { return "miao"; }
}
```

# Esempio
```javascript
class Veicolo {
  ruote() { return 4; }
}
class Bici extends Veicolo {
  ruote() { return 2; }
}
console.log(new Bici().ruote());
```

# Esercizio
Data la classe `Arma` (già scritta), crea `Spada` che estende `Arma` con `danno()` che restituisce 10, e `Arco` con 6.

# Codice
```javascript
class Arma {
  danno() { return 1; }
  descrivi() { return `danno ${this.danno()}`; }
}

// scrivi qui Spada e Arco
```

# Test
```javascript
eq("spada", new Spada().danno(), 10);
eq("arco", new Arco().descrivi(), "danno 6");
check("Spada è un'Arma", new Spada() instanceof Arma);
```

# Suggerimenti
1. `class Spada extends Arma { danno() { return 10; } }`
2. `descrivi` è ereditato.

# Soluzione
```javascript
class Arma {
  danno() { return 1; }
  descrivi() { return `danno ${this.danno()}`; }
}

class Spada extends Arma {
  danno() { return 10; }
}

class Arco extends Arma {
  danno() { return 6; }
}
```
