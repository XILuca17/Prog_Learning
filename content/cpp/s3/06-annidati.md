---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
```cpp
for (int r = 1; r <= 2; r++) {
    for (int c = 1; c <= 3; c++) std::cout << r * c << ' ';
    std::cout << '\n';
}
```

# Esempio
```cpp
for (int i = 1; i <= 3; i++) {
    for (int j = 0; j < i; j++) std::cout << '*';
    std::cout << '\n';
}
```

# Esercizio
Completa `std::vector<int> tabellina(int n)`: i prodotti `i * j` per i e j da 1 a n (prima tutti quelli con i = 1…).

# Codice
```cpp
#include <iostream>
#include <vector>

std::vector<int> tabellina(int n) {
    // scrivi qui
    return {};
}

int main() {
    std::cout << tabellina(3).size() << '\n';
    return 0;
}
```

# Test
```cpp
eq("n = 2", tabellina(2), std::vector<int>{1, 2, 2, 4});
eq("n = 3", tabellina(3).size(), size_t(9));
```

# Suggerimenti
1. Parti da un vector vuoto.
2. Due `for` annidati con `push_back(i * j)`.

# Soluzione
```cpp
#include <iostream>
#include <vector>

std::vector<int> tabellina(int n) {
    std::vector<int> r;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) r.push_back(i * j);
    }
    return r;
}

int main() {
    std::cout << tabellina(3).size() << '\n';
    return 0;
}
```
