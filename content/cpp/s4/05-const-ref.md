---
title: "Passare senza copiare: const &"
type: code
xp: 25
---

# Spiegazione
Passare un `vector` o una `string` per valore li **copia** tutti: lento! Con `const &` la funzione li legge senza copiarli e senza poterli modificare. È il modo normale di passare oggetti grandi.

```cpp
int somma(const std::vector<int> &v) {
    int s = 0;
    for (int x : v) s += x;
    return s;
}
```

# Esempio
```cpp
std::size_t lunghezza(const std::string &s) { return s.size(); }
```

# Esercizio
Scrivi `double media(const std::vector<double> &v)` (0 se vuoto) e `void normalizza(std::vector<double> &v)` che divide ogni elemento per il massimo (v non vuoto, massimo > 0).

# Codice
```cpp
#include <iostream>
#include <vector>

double media(const std::vector<double> &v) {
    // scrivi qui
    return -1;
}

void normalizza(std::vector<double> &v) {
    // scrivi qui
}

int main() {
    std::cout << media({1, 2, 6}) << '\n';
    return 0;
}
```

# Test
```cpp
eq("media", media({1, 2, 6}), 3.0);
eq("vuoto", media({}), 0.0);
std::vector<double> v = {2, 4, 8};
normalizza(v);
eq("v[0]", v[0], 0.25);
eq("v[2]", v[2], 1.0);
```

# Suggerimenti
1. `v.empty()` dice se è vuoto.
2. Per modificare nel range-for: `for (double &x : v)`.

# Soluzione
```cpp
#include <iostream>
#include <vector>

double media(const std::vector<double> &v) {
    if (v.empty()) return 0;
    double s = 0;
    for (double x : v) s += x;
    return s / v.size();
}

void normalizza(std::vector<double> &v) {
    double m = v[0];
    for (double x : v) if (x > m) m = x;
    for (double &x : v) x /= m;
}

int main() {
    std::cout << media({1, 2, 6}) << '\n';
    return 0;
}
```
