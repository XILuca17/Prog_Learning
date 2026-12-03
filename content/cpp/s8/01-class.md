---
title: "La prima classe"
type: code
xp: 25
---

# Spiegazione
Una **classe** unisce dati (**attributi**) e funzioni (**metodi**). I membri `public` sono usabili da fuori:

```cpp
class Rettangolo {
public:
    int base, altezza;
    int area() const {
        return base * altezza;
    }
};

Rettangolo r{3, 4};
r.area();   // 12
```

`const` dopo i parametri promette che il metodo non modifica l'oggetto.

# Esempio
```cpp
struct Punto {
    int x, y;
    int somma() const { return x + y; }
};
```

# Esercizio
Crea la classe `Rettangolo` con attributi pubblici `base` e `altezza` e i metodi `area()`, `perimetro()` e `quadrato()` (bool).

# Codice
```cpp
#include <iostream>

// scrivi qui la classe Rettangolo

int main() {
    std::cout << "rettangoli\n";
    return 0;
}
```

# Test
```cpp
Rettangolo r{3, 4};
eq("area", r.area(), 12);
eq("perimetro", r.perimetro(), 14);
eq("non quadrato", r.quadrato(), false);
Rettangolo q{2, 2};
eq("quadrato", q.quadrato(), true);
```

# Suggerimenti
1. `class Rettangolo { public: int base, altezza; ... };` (attento al `;` finale).
2. I metodi usano direttamente `base` e `altezza`.

# Soluzione
```cpp
#include <iostream>

class Rettangolo {
public:
    int base, altezza;

    int area() const {
        return base * altezza;
    }

    int perimetro() const {
        return 2 * (base + altezza);
    }

    bool quadrato() const {
        return base == altezza;
    }
};

int main() {
    Rettangolo r{3, 4};
    std::cout << r.area() << '\n';
    return 0;
}
```
