---
title: "Ordinare: std::sort"
type: code
xp: 25
---

# Spiegazione
`std::sort` (da `<algorithm>`) ordina un intervallo indicato da due **iteratori**: l'inizio e la fine.

```cpp
std::vector<int> v = {5, 2, 9};
std::sort(v.begin(), v.end());              // {2, 5, 9}
std::sort(v.rbegin(), v.rend());            // decrescente
std::reverse(v.begin(), v.end());           // rovescia
```

# Esempio
```cpp
std::vector<int> v = {5, 20, 3};
std::sort(v.begin(), v.end());
for (int x : v) std::cout << x << ' ';
```

# Esercizio
Scrivi `std::vector<int> podio(std::vector<int> punteggi)`: i 3 punteggi più alti dal più alto (il parametro è una copia: puoi ordinarlo).

# Codice
```cpp
#include <algorithm>
#include <iostream>
#include <vector>

std::vector<int> podio(std::vector<int> punteggi) {
    // scrivi qui
    return {};
}

int main() {
    std::cout << podio({40, 90, 10, 70}).size() << '\n';
    return 0;
}
```

# Test
```cpp
std::vector<int> p = {40, 90, 10, 70, 85};
eq("podio", podio(p), std::vector<int>{90, 85, 70});
eq("originale intatto", p, std::vector<int>{40, 90, 10, 70, 85});
```

# Suggerimenti
1. Ordina al contrario con `rbegin()` e `rend()`.
2. `resize(3)` tiene i primi 3.

# Soluzione
```cpp
#include <algorithm>
#include <iostream>
#include <vector>

std::vector<int> podio(std::vector<int> punteggi) {
    std::sort(punteggi.rbegin(), punteggi.rend());
    punteggi.resize(3);
    return punteggi;
}

int main() {
    std::cout << podio({40, 90, 10, 70})[0] << '\n';
    return 0;
}
```
