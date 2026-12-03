---
title: "Operatori su misura"
type: code
xp: 25
---

# Spiegazione
Si possono definire gli operatori per le proprie classi: `+`, `==`, `<`… e anche `<<` per stampare con `std::cout`.

```cpp
struct Vettore {
    double x, y;
    Vettore operator+(const Vettore &o) const {
        return {x + o.x, y + o.y};
    }
    bool operator==(const Vettore &o) const = default;   // confronta tutti i campi
};

std::ostream &operator<<(std::ostream &out, const Vettore &v) {
    return out << "(" << v.x << ", " << v.y << ")";
}
```

# Esempio
```cpp
struct Soldi {
    int euro;
    Soldi operator+(const Soldi &o) const { return {euro + o.euro}; }
};
```

# Esercizio
Crea la struct `Frazione` (`int num, den`) con `operator*` (moltiplica numeratori e denominatori), `operator==` (vero se le frazioni hanno lo stesso valore: `a.num * b.den == b.num * a.den`) e `operator<<` che stampa ad esempio `3/4`.

# Codice
```cpp
#include <iostream>
#include <sstream>

// scrivi qui la struct Frazione e i suoi operatori

int main() {
    std::cout << "frazioni\n";
    return 0;
}
```

# Test
```cpp
Frazione a{1, 2}, b{3, 4};
Frazione c = a * b;
eq("num", c.num, 3);
eq("den", c.den, 8);
check("uguali", Frazione{1, 2} == Frazione{2, 4}, "1/2 e 2/4 sono uguali");
check("diverse", !(a == b), "1/2 e 3/4 sono diverse");
std::ostringstream o;
o << b;
eq("stampa", o.str(), std::string("3/4"));
```

# Suggerimenti
1. `Frazione operator*(const Frazione &o) const { return {num * o.num, den * o.den}; }`
2. `operator<<` sta fuori dalla struct e restituisce `out`.

# Soluzione
```cpp
#include <iostream>
#include <sstream>

struct Frazione {
    int num, den;

    Frazione operator*(const Frazione &o) const {
        return {num * o.num, den * o.den};
    }

    bool operator==(const Frazione &o) const {
        return num * o.den == o.num * den;
    }
};

std::ostream &operator<<(std::ostream &out, const Frazione &f) {
    return out << f.num << "/" << f.den;
}

int main() {
    std::cout << Frazione{1, 2} * Frazione{3, 4} << '\n';
    return 0;
}
```
