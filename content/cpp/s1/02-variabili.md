---
title: "Variabili e auto"
type: code
xp: 25
---

# Spiegazione
Ogni variabile ha un tipo: `int`, `double`, `bool`, `char`, `std::string`… Con `auto` il compilatore lo **deduce** dal valore:

```cpp
int vite = 3;
auto oro = 50;        // int
auto nome = std::string("Ada");
vite -= 1;
```

# Esempio
```cpp
int oro = 50;
oro += 10;
std::cout << oro << '\n';
```

# Esercizio
Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.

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
Monete: 70
```

# Suggerimenti
1. `int monete = 20;` (o `auto`).
2. `std::cout << "Monete: " << monete << '\n';`

# Soluzione
```cpp
#include <iostream>

int main() {
    auto monete = 20;
    monete += 15;
    monete *= 2;
    std::cout << "Monete: " << monete << '\n';
    return 0;
}
```
