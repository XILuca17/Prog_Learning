---
title: "Boss: il fabbro degli algoritmi"
type: boss
xp: 120
---

# Spiegazione
Il fabbro forgia con lambda e algoritmi.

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
#include <functional>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

// scrivi qui le funzioni

int main() {
    std::cout << "fucina\n";
    return 0;
}
```

# Fase 1
Scrivi `std::vector<int> filtra(const std::vector<int> &v, const std::function<bool(int)> &f)`: gli elementi per cui f è vera.

# Test 1
```cpp
eq("pari", filtra({1, 2, 3, 4}, [](int x) { return x % 2 == 0; }), std::vector<int>{2, 4});
```

# Suggerimenti 1
1. Un range-for e `push_back` se `f(x)`.
2. Oppure `std::copy_if` con `std::back_inserter`.

# Fase 2
Scrivi `std::function<int(int)> componi(std::function<int(int)> f, std::function<int(int)> g)`: prima f, poi g.

# Test 2
```cpp
auto h = componi([](int x) { return x + 1; }, [](int x) { return x * 10; });
eq("componi", h(2), 30);
```

# Suggerimenti 2
1. La lambda deve catturare `f` e `g`.
2. `return [f, g](int x) { return g(f(x)); };`

# Fase 3
Scrivi `std::vector<std::string> classifica(std::vector<std::pair<std::string, int>> v)`: i nomi ordinati per punti decrescenti (a parità, alfabetico).

# Test 3
```cpp
eq("classifica", classifica({{"Bob", 5}, {"Zoe", 9}, {"Ada", 9}}), std::vector<std::string>{"Ada", "Zoe", "Bob"});
```

# Suggerimenti 3
1. `std::sort` con una lambda sulle coppie.
2. Poi raccogli i `.first`.

# Suggerimenti
1. Un range-for e `push_back` se `f(x)`.
2. Oppure `std::copy_if` con `std::back_inserter`.

# Soluzione
```cpp
#include <algorithm>
#include <functional>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

std::vector<int> filtra(const std::vector<int> &v, const std::function<bool(int)> &f) {
    std::vector<int> r;
    for (int x : v) if (f(x)) r.push_back(x);
    return r;
}

std::function<int(int)> componi(std::function<int(int)> f, std::function<int(int)> g) {
    return [f, g](int x) { return g(f(x)); };
}

std::vector<std::string> classifica(std::vector<std::pair<std::string, int>> v) {
    std::sort(v.begin(), v.end(), [](const auto &a, const auto &b) {
        if (a.second != b.second) return a.second > b.second;
        return a.first < b.first;
    });
    std::vector<std::string> r;
    for (const auto &[nome, punti] : v) r.push_back(nome);
    return r;
}

int main() {
    std::cout << classifica({{"Bob", 5}, {"Ada", 9}})[0] << '\n';
    return 0;
}
```
