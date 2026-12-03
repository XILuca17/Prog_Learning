---
title: "Contare e cercare: count_if, find_if"
type: code
xp: 25
---

# Spiegazione
Con una lambda come criterio:

```cpp
int pari = std::count_if(v.begin(), v.end(), [](int x) { return x % 2 == 0; });
auto it = std::find_if(v.begin(), v.end(), [](int x) { return x > 10; });
if (it != v.end()) std::cout << *it;   // il primo > 10
bool tutti = std::all_of(v.begin(), v.end(), [](int x) { return x > 0; });
```

# Esempio
```cpp
std::vector<int> v = {1, 2, 3, 4};
std::cout << std::count_if(v.begin(), v.end(), [](int x) { return x > 2; }) << '\n';
```

# Esercizio
Scrivi `int quanti_promossi(const std::vector<int> &voti, int soglia)` con `count_if` e `bool tutti_positivi(const std::vector<int> &v)` con `all_of`.

# Codice
```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int quanti_promossi(const std::vector<int> &voti, int soglia) {
    // scrivi qui
    return -1;
}

bool tutti_positivi(const std::vector<int> &v) {
    // scrivi qui
    return false;
}

int main() {
    std::cout << quanti_promossi({5, 6, 8}, 6) << '\n';
    return 0;
}
```

# Test
```cpp
eq("promossi", quanti_promossi({5, 6, 8, 4, 10}, 6), 3);
eq("tutti", tutti_positivi({1, 2, 3}), true);
eq("non tutti", tutti_positivi({1, 0}), false);
```

# Suggerimenti
1. La lambda deve catturare `soglia`.
2. `std::all_of(v.begin(), v.end(), ...)`

# Soluzione
```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int quanti_promossi(const std::vector<int> &voti, int soglia) {
    return std::count_if(voti.begin(), voti.end(), [soglia](int v) { return v >= soglia; });
}

bool tutti_positivi(const std::vector<int> &v) {
    return std::all_of(v.begin(), v.end(), [](int x) { return x > 0; });
}

int main() {
    std::cout << quanti_promossi({5, 6, 8}, 6) << '\n';
    return 0;
}
```
