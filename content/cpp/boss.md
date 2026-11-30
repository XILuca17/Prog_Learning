---
title: "Boss: l'arena dei mostri"
type: boss
xp: 100
---

# Spiegazione
Nell'arena combattono i mostri! Userai classi, `std::vector`, `std::string`, `std::map` e gli algoritmi della libreria standard.

- `std::map<std::string, int>` associa chiavi ordinate a valori
- `#include <algorithm>` porta `std::sort`, `std::max_element`, `std::count_if`…
- `std::sort(v.begin(), v.end(), confronto)` ordina con una funzione di confronto (anche una **lambda**: `[](const T &a, const T &b) { return a.x > b.x; }`)

# Esempio
```cpp
std::vector<int> v = {3, 1, 2};
std::sort(v.begin(), v.end());                  // 1 2 3
std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; }); // 3 2 1
```

# Esercizio
Lo struct `Mostro` è già pronto. Scrivi la classe `Arena` con:

1. `void entra(const Mostro &m)` → aggiunge un mostro
2. `std::vector<std::string> classifica() const` → i nomi ordinati per **forza decrescente** (a parità di forza, in ordine alfabetico)
3. `int sopravvissuti(int danno) const` → quanti mostri hanno **più** vita del danno
4. `std::map<std::string, int> perTipo() const` → quanti mostri per ogni tipo

# Codice
```cpp
#include <string>
#include <vector>
#include <map>
#include <algorithm>

struct Mostro {
    std::string nome;
    std::string tipo;
    int forza;
    int vita;
};

class Arena {
public:
    // scrivi qui
private:
    std::vector<Mostro> mostri;
};
```

# Test
```cpp
Arena a;
a.entra({"Slime", "gelatina", 2, 10});
a.entra({"Golem", "pietra", 9, 50});
a.entra({"Gargoyle", "pietra", 9, 30});
a.entra({"Pipistrello", "volante", 4, 8});
eq("classifica", a.classifica(), std::vector<std::string>{"Gargoyle", "Golem", "Pipistrello", "Slime"});
eq("sopravvivono a 9", a.sopravvissuti(9), 3);
eq("sopravvivono a 100", a.sopravvissuti(100), 0);
eq("per tipo", a.perTipo().size(), (size_t)3);
eq("pietra", a.perTipo().at("pietra"), 2);
eq("volante", a.perTipo().at("volante"), 1);
```

# Suggerimenti
1. In `classifica` copia il vector (`auto copia = mostri;`), ordinalo con una lambda che confronta la forza e, se uguale, il nome; poi raccogli i nomi.
2. `sopravvissuti` può usare un ciclo con un contatore o `std::count_if`.
3. In `perTipo` crea `std::map<std::string, int> m;` e fai `m[x.tipo]++` per ogni mostro.

# Soluzione
```cpp
#include <string>
#include <vector>
#include <map>
#include <algorithm>

struct Mostro {
    std::string nome;
    std::string tipo;
    int forza;
    int vita;
};

class Arena {
public:
    void entra(const Mostro &m) { mostri.push_back(m); }

    std::vector<std::string> classifica() const {
        auto copia = mostri;
        std::sort(copia.begin(), copia.end(), [](const Mostro &a, const Mostro &b) {
            if (a.forza != b.forza) return a.forza > b.forza;
            return a.nome < b.nome;
        });
        std::vector<std::string> nomi;
        for (const auto &m : copia) nomi.push_back(m.nome);
        return nomi;
    }

    int sopravvissuti(int danno) const {
        return std::count_if(mostri.begin(), mostri.end(), [danno](const Mostro &m) { return m.vita > danno; });
    }

    std::map<std::string, int> perTipo() const {
        std::map<std::string, int> m;
        for (const auto &x : mostri) m[x.tipo]++;
        return m;
    }

private:
    std::vector<Mostro> mostri;
};
```
