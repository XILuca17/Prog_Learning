---
title: "Metodi virtual e override"
type: code
xp: 25
---

# Spiegazione
Un metodo `virtual` può essere **ridefinito** dalle figlie (con `override`). Chiamandolo attraverso un riferimento o puntatore alla madre, viene eseguita la versione giusta: è il **polimorfismo**.

```cpp
struct Animale {
    virtual std::string verso() const { return "..."; }
    virtual ~Animale() = default;
};
struct Gatto : Animale {
    std::string verso() const override { return "miao"; }
};

void parla(const Animale &a) { std::cout << a.verso(); }
parla(Gatto{});   // miao
```

# Esempio
```cpp
struct A { virtual int f() const { return 1; } };
struct B : A { int f() const override { return 2; } };
```

# Esercizio
Data la classe `Nemico` (danno 1), crea `Drago` (danno 10) e `Slime` (danno 1, ma il nome è `"slime"`) che ridefiniscono `danno()` e/o `nome()`, e scrivi `int danno_totale(const std::vector<const Nemico *> &v)`.

# Codice
```cpp
#include <iostream>
#include <string>
#include <vector>

struct Nemico {
    virtual int danno() const { return 1; }
    virtual std::string nome() const { return "nemico"; }
    virtual ~Nemico() = default;
};

// scrivi qui Drago, Slime e danno_totale

int main() {
    std::cout << Nemico().nome() << '\n';
    return 0;
}
```

# Test
```cpp
Drago d;
Slime s;
const Nemico &r = d;
eq("drago virtuale", r.danno(), 10);
eq("nome slime", s.nome(), std::string("slime"));
eq("danno slime", s.danno(), 1);
eq("totale", danno_totale({&d, &s, &d}), 21);
```

# Suggerimenti
1. `int danno() const override { return 10; }`
2. Con un puntatore si usa la freccia: `n->danno()`.

# Soluzione
```cpp
#include <iostream>
#include <string>
#include <vector>

struct Nemico {
    virtual int danno() const { return 1; }
    virtual std::string nome() const { return "nemico"; }
    virtual ~Nemico() = default;
};

struct Drago : Nemico {
    int danno() const override { return 10; }
    std::string nome() const override { return "drago"; }
};

struct Slime : Nemico {
    std::string nome() const override { return "slime"; }
};

int danno_totale(const std::vector<const Nemico *> &v) {
    int t = 0;
    for (const Nemico *n : v) t += n->danno();
    return t;
}

int main() {
    Drago d;
    std::cout << d.nome() << '\n';
    return 0;
}
```
