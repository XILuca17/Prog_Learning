---
title: "Coppie: pair e structured binding"
type: code
xp: 25
---

# Spiegazione
`std::pair` tiene due valori: `.first` e `.second`. Con lo **structured binding** (`auto [a, b] = ...`) si spacchettano:

```cpp
std::pair<std::string, int> p = {"Ada", 9};
auto [nome, voto] = p;

std::pair<int, int> divmod(int a, int b) {
    return {a / b, a % b};
}
```

# Esempio
```cpp
std::pair<int, int> p = {3, 4};
auto [x, y] = p;
std::cout << x + y << '\n';
```

# Esercizio
Scrivi `std::pair<int, int> min_max(const std::vector<int> &v)` (v non vuoto).

# Codice
```cpp
#include <iostream>
#include <utility>
#include <vector>

std::pair<int, int> min_max(const std::vector<int> &v) {
    // scrivi qui
    return {0, 0};
}

int main() {
    auto [lo, hi] = min_max({3, 9, 1});
    std::cout << lo << " " << hi << '\n';
    return 0;
}
```

# Test
```cpp
auto [lo, hi] = min_max({3, 9, 1, 7});
eq("minimo", lo, 1);
eq("massimo", hi, 9);
```

# Suggerimenti
1. Calcola minimo e massimo con un ciclo.
2. `return {lo, hi};`

# Soluzione
```cpp
#include <iostream>
#include <utility>
#include <vector>

std::pair<int, int> min_max(const std::vector<int> &v) {
    int lo = v[0], hi = v[0];
    for (int x : v) {
        if (x < lo) lo = x;
        if (x > hi) hi = x;
    }
    return {lo, hi};
}

int main() {
    auto [lo, hi] = min_max({3, 9, 1});
    std::cout << lo << " " << hi << '\n';
    return 0;
}
```
