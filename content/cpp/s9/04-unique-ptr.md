---
title: "Possedere oggetti: unique_ptr"
type: code
xp: 25
---

# Spiegazione
Creare oggetti con `new` obbliga a ricordarsi di `delete`. Uno `std::unique_ptr` (da `<memory>`) **possiede** l'oggetto e lo distrugge da solo quando non serve più. Si crea con `std::make_unique`:

```cpp
std::vector<std::unique_ptr<Forma>> forme;
forme.push_back(std::make_unique<Quadrato>(2));
for (const auto &f : forme) std::cout << f->area();
// alla fine del blocco le forme vengono distrutte da sole
```

# Esempio
```cpp
auto p = std::make_unique<int>(42);
std::cout << *p << '\n';
```

# Esercizio
Con le classi `Nemico`, `Drago` e `Slime` già date, scrivi `std::vector<std::unique_ptr<Nemico>> crea_ondata(int draghi, int slime)` e `int forza(const std::vector<std::unique_ptr<Nemico>> &v)` (somma dei danni).

# Codice
```cpp
#include <iostream>
#include <memory>
#include <vector>

struct Nemico {
    virtual int danno() const = 0;
    virtual ~Nemico() = default;
};

struct Drago : Nemico {
    int danno() const override { return 10; }
};

struct Slime : Nemico {
    int danno() const override { return 1; }
};

std::vector<std::unique_ptr<Nemico>> crea_ondata(int draghi, int slime) {
    // scrivi qui
    return {};
}

int forza(const std::vector<std::unique_ptr<Nemico>> &v) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << forza(crea_ondata(1, 2)) << '\n';
    return 0;
}
```

# Test
```cpp
auto o = crea_ondata(2, 3);
eq("quanti", o.size(), size_t(5));
eq("forza", forza(o), 23);
eq("vuota", forza(crea_ondata(0, 0)), 0);
```

# Suggerimenti
1. `v.push_back(std::make_unique<Drago>());`
2. Un `unique_ptr` non si copia: scorrilo con `const auto &`.

# Soluzione
```cpp
#include <iostream>
#include <memory>
#include <vector>

struct Nemico {
    virtual int danno() const = 0;
    virtual ~Nemico() = default;
};

struct Drago : Nemico {
    int danno() const override { return 10; }
};

struct Slime : Nemico {
    int danno() const override { return 1; }
};

std::vector<std::unique_ptr<Nemico>> crea_ondata(int draghi, int slime) {
    std::vector<std::unique_ptr<Nemico>> v;
    for (int i = 0; i < draghi; i++) v.push_back(std::make_unique<Drago>());
    for (int i = 0; i < slime; i++) v.push_back(std::make_unique<Slime>());
    return v;
}

int forza(const std::vector<std::unique_ptr<Nemico>> &v) {
    int t = 0;
    for (const auto &n : v) t += n->danno();
    return t;
}

int main() {
    std::cout << forza(crea_ondata(1, 2)) << '\n';
    return 0;
}
```
