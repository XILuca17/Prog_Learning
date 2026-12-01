---
title: Overloading degli operatori
type: fill
xp: 35
---

# Spiegazione
In C++ puoi definire cosa fanno `+`, `==`, `<<` e gli altri operatori con i **tuoi** tipi:

```cpp
struct Vec2 {
    int x, y;
    Vec2 operator+(const Vec2& o) const { return {x + o.x, y + o.y}; }
    Vec2& operator+=(const Vec2& o) { x += o.x; y += o.y; return *this; }
    bool operator==(const Vec2& o) const = default;   // C++20: confronto campo per campo
};

// << per stampare: è una funzione libera
std::ostream& operator<<(std::ostream& os, const Vec2& v) {
    return os << "(" << v.x << ", " << v.y << ")";
}
```

In C++20 l'operatore **astronave** `<=>` genera in un colpo `<`, `<=`, `>`, `>=`:

```cpp
auto operator<=>(const Vec2&) const = default;
```

Regola d'oro: un operatore deve fare ciò che ci si aspetta (non usare `+` per sottrarre!).

# Esempio
```cpp
Vec2 a{1, 2}, b{3, 4};
std::cout << a + b;   // (4, 6)
```

# Esercizio
Completa la classe `Moneta` (euro e centesimi, sempre normalizzati: i centesimi stanno tra 0 e 99).

# Codice
```cpp
#include <ostream>
#include <compare>
#include <cstdio>

class Moneta {
public:
    Moneta(int euro, int cent) : tot(euro * 100 + cent) {}
    int euro() const { return tot / 100; }
    int cent() const { return tot % 100; }

    Moneta ___(const Moneta& o) const { return Moneta(0, tot + o.tot); }
    Moneta operator*(int k) const { return Moneta(0, tot * k); }
    bool operator==(const Moneta& o) const = default;
    auto operator___(const Moneta& o) const = default;

private:
    int tot;
};

std::ostream& operator<<(std::ostream& os, const Moneta& m) {
    char buf[32];
    std::snprintf(buf, sizeof buf, "%d,%02d €", m.euro(), m.cent());
    return ___ << buf;
}
```

# Test
```cpp
Moneta a(2, 50), b(1, 75);
Moneta s = a + b;
eq("euro", s.euro(), 4);
eq("cent", s.cent(), 25);
check("uguali", Moneta(1, 100) == Moneta(2, 0), "1 euro e 100 cent sono 2 euro");
check("minore", b < a, "1,75 è meno di 2,50");
check("maggiore o uguale", a >= a);
eq("per 3", (b * 3).euro(), 5);
std::ostringstream out;
out << (a * 2);
eq("stampa", out.str(), std::string("5,00 €"));
```

# Suggerimenti
1. L'operatore di somma si chiama `operator+`.
2. L'operatore che genera tutti i confronti è `<=>`.
3. `operator<<` deve scrivere nello stream ricevuto (`os`) e restituirlo.

# Soluzione
```cpp
#include <ostream>
#include <compare>
#include <cstdio>

class Moneta {
public:
    Moneta(int euro, int cent) : tot(euro * 100 + cent) {}
    int euro() const { return tot / 100; }
    int cent() const { return tot % 100; }

    Moneta operator+(const Moneta& o) const { return Moneta(0, tot + o.tot); }
    Moneta operator*(int k) const { return Moneta(0, tot * k); }
    bool operator==(const Moneta& o) const = default;
    auto operator<=>(const Moneta& o) const = default;

private:
    int tot;
};

std::ostream& operator<<(std::ostream& os, const Moneta& m) {
    char buf[32];
    std::snprintf(buf, sizeof buf, "%d,%02d €", m.euro(), m.cent());
    return os << buf;
}
```
