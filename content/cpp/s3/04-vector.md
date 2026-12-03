---
title: "Liste: vector e range-for"
type: code
xp: 25
---

# Spiegazione
`std::vector` (da `<vector>`) è una lista che può crescere. Il **range-for** la scorre elemento per elemento:

```cpp
std::vector<int> voti = {7, 9, 6};
voti.push_back(8);           // aggiunge in fondo
voti.size()                  // 4
for (int v : voti) {
    std::cout << v << '\n';
}
```

# Esempio
```cpp
std::vector<std::string> zaino = {"spada", "mappa"};
zaino.push_back("pozione");
for (const auto &o : zaino) std::cout << o << '\n';
```

# Esercizio
Completa `int quanti_sopra(std::vector<int> v, int soglia)`: quanti elementi superano la soglia (usa un range-for).

# Codice
```cpp
#include <iostream>
#include <vector>

int quanti_sopra(std::vector<int> v, int soglia) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << quanti_sopra({3, 8, 12}, 5) << '\n';
    return 0;
}
```

# Test
```cpp
eq("sopra 5", quanti_sopra({3, 8, 12, 5, 6}, 5), 3);
eq("nessuno", quanti_sopra({1, 2}, 9), 0);
eq("vuoto", quanti_sopra({}, 0), 0);
```

# Suggerimenti
1. `for (int x : v)`
2. Un contatore che aumenta se `x > soglia`.

# Soluzione
```cpp
#include <iostream>
#include <vector>

int quanti_sopra(std::vector<int> v, int soglia) {
    int c = 0;
    for (int x : v) {
        if (x > soglia) c++;
    }
    return c;
}

int main() {
    std::cout << quanti_sopra({3, 8, 12}, 5) << '\n';
    return 0;
}
```
