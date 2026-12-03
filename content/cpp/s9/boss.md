---
title: "Boss: lo zoo polimorfico"
type: boss
xp: 120
---

# Spiegazione
Nello zoo ogni animale fa a modo suo.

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
#include <iostream>
#include <memory>
#include <string>
#include <vector>

// scrivi qui le classi e le funzioni

int main() {
    std::cout << "zoo\n";
    return 0;
}
```

# Fase 1
Crea la classe astratta `Animale` (`nome` protetto, costruttore, `virtual std::string verso() const = 0`, `std::string presentati() const` che restituisce `"NOME fa VERSO"`, distruttore virtuale) e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).

# Test 1
```cpp
Gatto g("Micio");
eq("gatto", g.presentati(), std::string("Micio fa miao"));
const Animale &a = Cane("Fido");
eq("cane", a.verso(), std::string("bau"));
```

# Suggerimenti 1
1. `protected:` rende `nome` visibile alle figlie.
2. `presentati` chiama `verso()`: funziona grazie a `virtual`.

# Fase 2
Scrivi `std::vector<std::unique_ptr<Animale>> zoo(const std::vector<std::string> &tipi)`: per ogni `"gatto"` o `"cane"` crea l'animale (nome `"Animale N"`, N da 1), ignorando i tipi sconosciuti.

# Test 2
```cpp
auto z = zoo({"gatto", "pesce", "cane"});
eq("quanti", z.size(), size_t(2));
if (z.size() == 2) eq("secondo", z[1]->presentati(), std::string("Animale 2 fa bau"));
```

# Suggerimenti 2
1. Un contatore per i nomi.
2. `std::make_unique<Gatto>("Animale " + std::to_string(n))`

# Fase 3
Scrivi `int quanti_fanno(const std::vector<std::unique_ptr<Animale>> &z, const std::string &verso)`.

# Test 3
```cpp
auto z = zoo({"gatto", "cane", "gatto"});
eq("miao", quanti_fanno(z, "miao"), 2);
eq("muu", quanti_fanno(z, "muu"), 0);
```

# Suggerimenti 3
1. Scorri con `const auto &a`.
2. Confronta `a->verso() == verso`.

# Suggerimenti
1. `protected:` rende `nome` visibile alle figlie.
2. `presentati` chiama `verso()`: funziona grazie a `virtual`.

# Soluzione
```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Animale {
protected:
    std::string nome;

public:
    Animale(std::string n) : nome(n) {}
    virtual std::string verso() const = 0;
    std::string presentati() const { return nome + " fa " + verso(); }
    virtual ~Animale() = default;
};

class Gatto : public Animale {
public:
    Gatto(std::string n) : Animale(n) {}
    std::string verso() const override { return "miao"; }
};

class Cane : public Animale {
public:
    Cane(std::string n) : Animale(n) {}
    std::string verso() const override { return "bau"; }
};

std::vector<std::unique_ptr<Animale>> zoo(const std::vector<std::string> &tipi) {
    std::vector<std::unique_ptr<Animale>> z;
    int n = 1;
    for (const auto &t : tipi) {
        std::string nome = "Animale " + std::to_string(n);
        if (t == "gatto") z.push_back(std::make_unique<Gatto>(nome));
        else if (t == "cane") z.push_back(std::make_unique<Cane>(nome));
        else continue;
        n++;
    }
    return z;
}

int quanti_fanno(const std::vector<std::unique_ptr<Animale>> &z, const std::string &verso) {
    int c = 0;
    for (const auto &a : z) if (a->verso() == verso) c++;
    return c;
}

int main() {
    std::cout << Gatto("Micio").presentati() << '\n';
    return 0;
}
```
