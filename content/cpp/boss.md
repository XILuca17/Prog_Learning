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

# Fase 1
Scrivi `entra` e `classifica()` (forza decrescente, a parità ordine alfabetico).

# Test 1
```cpp
Arena a1;
a1.entra({"Slime", "gelatina", 2, 10});
a1.entra({"Golem", "pietra", 9, 50});
a1.entra({"Gargoyle", "pietra", 9, 30});
a1.entra({"Pipistrello", "volante", 4, 8});
eq("classifica", a1.classifica(), std::vector<std::string>{"Gargoyle", "Golem", "Pipistrello", "Slime"});
```

# Fase 2
Scrivi `sopravvissuti(danno)`.

# Test 2
```cpp
Arena a2;
a2.entra({"Slime", "gelatina", 2, 10});
a2.entra({"Golem", "pietra", 9, 50});
a2.entra({"Pipistrello", "volante", 4, 8});
eq("sopravvivono a 9", a2.sopravvissuti(9), 2);
eq("sopravvivono a 100", a2.sopravvissuti(100), 0);
```

# Fase 3
Scrivi `perTipo()`.

# Test 3
```cpp
Arena a3;
a3.entra({"Golem", "pietra", 9, 50});
a3.entra({"Gargoyle", "pietra", 9, 30});
a3.entra({"Pipistrello", "volante", 4, 8});
eq("per tipo", a3.perTipo().size(), (size_t)2);
eq("pietra", a3.perTipo().at("pietra"), 2);
eq("volante", a3.perTipo().at("volante"), 1);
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
