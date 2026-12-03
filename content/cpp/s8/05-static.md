---
title: "Membri static"
type: code
xp: 25
---

# Spiegazione
Un membro `static` appartiene alla **classe**, non al singolo oggetto: è condiviso da tutti. Si usa ad esempio per contare quanti oggetti sono stati creati:

```cpp
class Mostro {
public:
    static inline int creati = 0;
    Mostro() { creati++; }
};
Mostro a, b;
Mostro::creati   // 2
```

# Esempio
```cpp
struct Config {
    static constexpr int MAX = 10;
};
std::cout << Config::MAX << '\n';
```

# Esercizio
Crea la classe `Biglietto` con un contatore `static inline int prossimo = 1;` e l'attributo pubblico `numero`: ogni nuovo biglietto prende il numero `prossimo` e lo fa avanzare.

# Codice
```cpp
#include <iostream>

// scrivi qui la classe Biglietto

int main() {
    std::cout << "biglietteria aperta\n";
    return 0;
}
```

# Test
```cpp
Biglietto a, b, c;
eq("primo", a.numero, 1);
eq("terzo", c.numero, 3);
eq("prossimo", Biglietto::prossimo, 4);
```

# Suggerimenti
1. `static inline int prossimo = 1;`
2. Nel costruttore: `numero(prossimo++)`.

# Soluzione
```cpp
#include <iostream>

class Biglietto {
public:
    static inline int prossimo = 1;
    int numero;

    Biglietto() : numero(prossimo++) {}
};

int main() {
    std::cout << "biglietteria aperta\n";
    return 0;
}
```
