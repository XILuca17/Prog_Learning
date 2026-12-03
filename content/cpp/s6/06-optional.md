---
title: "Forse un valore: optional"
type: code
xp: 25
---

# Spiegazione
`std::optional<T>` (da `<optional>`) contiene **un valore oppure niente** (`std::nullopt`). È il modo moderno di dire "potrei non trovarlo":

```cpp
std::optional<int> trova(const std::vector<int> &v, int x) {
    for (int i = 0; i < (int)v.size(); i++)
        if (v[i] == x) return i;
    return std::nullopt;
}
if (auto pos = trova(v, 7)) {
    std::cout << *pos;   // il valore dentro
}
```

# Esempio
```cpp
std::optional<int> o;
std::cout << o.has_value() << " " << o.value_or(-1) << '\n';
```

# Esercizio
Scrivi `std::optional<int> primo_negativo(const std::vector<int> &v)`.

# Codice
```cpp
#include <iostream>
#include <optional>
#include <vector>

std::optional<int> primo_negativo(const std::vector<int> &v) {
    // scrivi qui
    return 0;
}

int main() {
    std::cout << primo_negativo({3, -2}).value_or(0) << '\n';
    return 0;
}
```

# Test
```cpp
auto a = primo_negativo({3, -2, 5, -7});
check("trovato", a.has_value());
if (a) eq("valore", *a, -2);
check("non trovato", !primo_negativo({1, 2}).has_value(), "senza negativi serve nullopt");
```

# Suggerimenti
1. `return x;` crea un optional pieno.
2. `return std::nullopt;` alla fine.

# Soluzione
```cpp
#include <iostream>
#include <optional>
#include <vector>

std::optional<int> primo_negativo(const std::vector<int> &v) {
    for (int x : v) {
        if (x < 0) return x;
    }
    return std::nullopt;
}

int main() {
    std::cout << primo_negativo({3, -2}).value_or(0) << '\n';
    return 0;
}
```
