---
title: "Il ciclo for"
type: code
xp: 25
---

# Spiegazione
```cpp
for (int i = 0; i < 3; i++) {
    std::cout << "giro " << i << '\n';
}
```

# Esempio
```cpp
for (int i = 1; i <= 3; i++) std::cout << i * 10 << '\n';
```

# Esercizio
Stampa i numeri da 1 a 5, uno per riga.

# Codice
```cpp
#include <iostream>

int main() {
    // scrivi qui
    return 0;
}
```

# Output atteso
```
1
2
3
4
5
```

# Suggerimenti
1. `for (int i = 1; i <= 5; i++)`
2. Ricorda l'a capo.

# Soluzione
```cpp
#include <iostream>

int main() {
    for (int i = 1; i <= 5; i++) {
        std::cout << i << '\n';
    }
    return 0;
}
```
