---
title: "Incapsulamento: private"
type: code
xp: 25
---

# Spiegazione
Gli attributi `private` non sono accessibili da fuori: si cambiano solo attraverso i metodi, che possono **controllare** i valori. Nelle `class` tutto è privato se non si dice altrimenti.

```cpp
class Conto {
    int saldo = 0;          // privato
public:
    int get_saldo() const { return saldo; }
    bool preleva(int x) {
        if (x > saldo) return false;
        saldo -= x;
        return true;
    }
};
```

# Esempio
```cpp
class Contatore {
    int n = 0;
public:
    void incrementa() { n++; }
    int valore() const { return n; }
};
```

# Esercizio
Crea la classe `Eroe` con `nome` e `vita` **privati**, il costruttore `Eroe(std::string nome)` (vita 100) e i metodi `get_vita()`, `colpito(int danno)` (vita minima 0) e `cura(int n)` (vita massima 100).

# Codice
```cpp
#include <algorithm>
#include <iostream>
#include <string>

// scrivi qui la classe Eroe

int main() {
    std::cout << "eroi\n";
    return 0;
}
```

# Test
```cpp
Eroe e("Ada");
e.colpito(30);
eq("colpo", e.get_vita(), 70);
e.cura(50);
eq("massimo 100", e.get_vita(), 100);
e.colpito(500);
eq("minimo 0", e.get_vita(), 0);
```

# Suggerimenti
1. Metti gli attributi prima di `public:`.
2. `std::max` e `std::min` (da `<algorithm>`) tengono i limiti.

# Soluzione
```cpp
#include <algorithm>
#include <iostream>
#include <string>

class Eroe {
    std::string nome;
    int vita;

public:
    Eroe(std::string n) : nome(n), vita(100) {}

    int get_vita() const {
        return vita;
    }

    void colpito(int danno) {
        vita = std::max(vita - danno, 0);
    }

    void cura(int n) {
        vita = std::min(vita + n, 100);
    }
};

int main() {
    Eroe e("Ada");
    e.colpito(30);
    std::cout << e.get_vita() << '\n';
    return 0;
}
```
