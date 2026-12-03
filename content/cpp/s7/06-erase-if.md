---
title: "Togliere elementi: std::erase_if"
type: code
xp: 25
---

# Spiegazione
Dal C++20, `std::erase_if(contenitore, criterio)` toglie tutti gli elementi che soddisfano il criterio (e restituisce quanti ne ha tolti):

```cpp
std::vector<int> v = {1, 2, 3, 4};
std::erase_if(v, [](int x) { return x % 2 == 0; });   // {1, 3}
```

# Esempio
```cpp
std::vector<int> v = {5, -1, 3, -8};
std::erase_if(v, [](int x) { return x < 0; });
std::cout << v.size() << '\n';
```

# Esercizio
Scrivi `int pulisci(std::vector<std::string> &v)`: toglie le stringhe vuote e quelle che iniziano con `#`; restituisce quante ne ha tolte.

# Codice
```cpp
#include <iostream>
#include <string>
#include <vector>

int pulisci(std::vector<std::string> &v) {
    // scrivi qui
    return -1;
}

int main() {
    std::vector<std::string> v = {"a", ""};
    std::cout << pulisci(v) << '\n';
    return 0;
}
```

# Test
```cpp
std::vector<std::string> v = {"spada", "", "#nota", "arco", "#x"};
eq("tolte", pulisci(v), 3);
eq("rimaste", v, std::vector<std::string>{"spada", "arco"});
```

# Suggerimenti
1. `std::erase_if(v, [](const std::string &s) { ... })`
2. Controlla prima `s.empty()`, poi `s[0]`.

# Soluzione
```cpp
#include <iostream>
#include <string>
#include <vector>

int pulisci(std::vector<std::string> &v) {
    return std::erase_if(v, [](const std::string &s) { return s.empty() || s[0] == '#'; });
}

int main() {
    std::vector<std::string> v = {"a", ""};
    std::cout << pulisci(v) << '\n';
    return 0;
}
```
