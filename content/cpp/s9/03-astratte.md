---
title: "Classi astratte"
type: code
xp: 25
---

# Spiegazione
Un metodo **virtuale puro** (`= 0`) non ha corpo: la classe diventa **astratta** (non si possono creare oggetti suoi) e ogni figlia deve implementarlo. È come un'interfaccia.

```cpp
struct Forma {
    virtual double area() const = 0;
    virtual ~Forma() = default;
};
struct Quadrato : Forma {
    double lato;
    Quadrato(double l) : lato(l) {}
    double area() const override { return lato * lato; }
};
```

# Esempio
```cpp
struct Suono {
    virtual std::string emetti() const = 0;
    virtual ~Suono() = default;
};
```

# Esercizio
Data la classe astratta `Forma`, crea `Cerchio` (raggio, area `3.14 * r * r`) e `Rett` (base e altezza), con costruttori, e scrivi `double area_totale(const std::vector<const Forma *> &forme)`.

# Codice
```cpp
#include <iostream>
#include <vector>

struct Forma {
    virtual double area() const = 0;
    virtual ~Forma() = default;
};

// scrivi qui Cerchio, Rett e area_totale

int main() {
    std::cout << "forme\n";
    return 0;
}
```

# Test
```cpp
Cerchio c(10);
Rett r(2, 3);
eq("cerchio", c.area(), 314.0);
eq("totale", area_totale({&c, &r}), 320.0);
eq("vuoto", area_totale({}), 0.0);
```

# Suggerimenti
1. Ogni figlia implementa `area() const override`.
2. Nel totale: `f->area()`.

# Soluzione
```cpp
#include <iostream>
#include <vector>

struct Forma {
    virtual double area() const = 0;
    virtual ~Forma() = default;
};

struct Cerchio : Forma {
    double r;
    Cerchio(double raggio) : r(raggio) {}
    double area() const override { return 3.14 * r * r; }
};

struct Rett : Forma {
    double b, h;
    Rett(double base, double altezza) : b(base), h(altezza) {}
    double area() const override { return b * h; }
};

double area_totale(const std::vector<const Forma *> &forme) {
    double t = 0;
    for (const Forma *f : forme) t += f->area();
    return t;
}

int main() {
    Rett r(2, 3);
    std::cout << r.area() << '\n';
    return 0;
}
```
