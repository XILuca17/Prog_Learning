---
title: "Funzioni al volo: lambda"
type: code
xp: 25
---

# Spiegazione
Una **lambda** è una funzione senza nome scritta dove serve: `[](parametri) { corpo }`. Si usa tantissimo con gli algoritmi, ad esempio per ordinare con un criterio:

```cpp
auto doppio = [](int x) { return x * 2; };
doppio(5);   // 10

std::sort(parole.begin(), parole.end(), [](const std::string &a, const std::string &b) {
    return a.size() < b.size();   // a va prima di b?
});
```

# Esempio
```cpp
auto quadrato = [](int x) { return x * x; };
std::cout << quadrato(9) << '\n';
```

# Esercizio
Scrivi `std::vector<std::string> per_lunghezza(std::vector<std::string> v)`: ordinate per lunghezza e, a parità, in ordine alfabetico.

# Codice
```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

std::vector<std::string> per_lunghezza(std::vector<std::string> v) {
    // scrivi qui
    return v;
}

int main() {
    std::cout << per_lunghezza({"orco", "re"})[0] << '\n';
    return 0;
}
```

# Test
```cpp
eq("ordinate", per_lunghezza({"orco", "re", "elfo", "su"}), std::vector<std::string>{"re", "su", "elfo", "orco"});
```

# Suggerimenti
1. Il terzo argomento di `std::sort` è una lambda che dice se `a` va prima di `b`.
2. A parità di lunghezza: `return a < b;`

# Soluzione
```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

std::vector<std::string> per_lunghezza(std::vector<std::string> v) {
    std::sort(v.begin(), v.end(), [](const std::string &a, const std::string &b) {
        if (a.size() != b.size()) return a.size() < b.size();
        return a < b;
    });
    return v;
}

int main() {
    std::cout << per_lunghezza({"orco", "re"})[0] << '\n';
    return 0;
}
```
