---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti.

# Esempio
```cpp
#include <iostream>

int main() {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```cpp
#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>

// scrivi qui la classe Combattente e le funzioni

int main() {
    std::cout << "arena\n";
    return 0;
}
```

# Fase 1
Crea la classe `Combattente` con `nome`, `vita`, `forza` privati, costruttore `Combattente(std::string nome, int vita, int forza)`, e i metodi `get_vita()`, `get_nome()`, `vivo()` e `subisci(int d)` (vita minima 0).

# Test 1
```cpp
Combattente c("A", 30, 10);
c.subisci(12);
eq("vita", c.get_vita(), 18);
c.subisci(100);
eq("minimo 0", c.get_vita(), 0);
eq("sconfitto", c.vivo(), false);
```

# Suggerimenti 1
1. Attributi privati e metodi pubblici.
2. `vita = std::max(vita - d, 0);`

# Fase 2
Aggiungi `void colpisci(Combattente &altro) const` e l'`operator<<` che stampa `"A: 30 PV"`.

# Test 2
```cpp
Combattente a("A", 30, 10), b("B", 15, 4);
a.colpisci(b);
eq("colpo", b.get_vita(), 5);
std::ostringstream o;
o << a;
eq("stampa", o.str(), std::string("A: 30 PV"));
```

# Suggerimenti 2
1. `altro.subisci(forza);`
2. `operator<<` usa i getter.

# Fase 3
Scrivi `std::string duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.

# Test 3
```cpp
eq("duello", duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)), std::string("Ada"));
```

# Suggerimenti 3
1. `while (a.vivo() && b.vivo())`
2. b risponde solo se è vivo.

# Suggerimenti
1. Attributi privati e metodi pubblici.
2. `vita = std::max(vita - d, 0);`

# Soluzione
```cpp
#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>

class Combattente {
    std::string nome;
    int vita, forza;

public:
    Combattente(std::string n, int v, int f) : nome(n), vita(v), forza(f) {}

    int get_vita() const { return vita; }
    std::string get_nome() const { return nome; }
    bool vivo() const { return vita > 0; }

    void subisci(int d) {
        vita = std::max(vita - d, 0);
    }

    void colpisci(Combattente &altro) const {
        altro.subisci(forza);
    }
};

std::ostream &operator<<(std::ostream &out, const Combattente &c) {
    return out << c.get_nome() << ": " << c.get_vita() << " PV";
}

std::string duello(Combattente a, Combattente b) {
    while (a.vivo() && b.vivo()) {
        a.colpisci(b);
        if (b.vivo()) b.colpisci(a);
    }
    return a.vivo() ? a.get_nome() : b.get_nome();
}

int main() {
    std::cout << duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)) << '\n';
    return 0;
}
```
