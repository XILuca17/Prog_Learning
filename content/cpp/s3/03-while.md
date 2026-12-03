---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
```cpp
int n = 1;
while (n < 100) n *= 2;
```

# Esempio
```cpp
int vite = 3;
while (vite > 0) {
    std::cout << vite << '\n';
    vite--;
}
```

# Esercizio
Completa `int anni_per_raddoppio(double soldi)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?

# Codice
```cpp
#include <iostream>

int anni_per_raddoppio(double soldi) {
    // scrivi qui
    return 0;
}

int main() {
    std::cout << anni_per_raddoppio(100) << '\n';
    return 0;
}
```

# Test
```cpp
eq("da 100", anni_per_raddoppio(100), 8);
eq("da 1", anni_per_raddoppio(1), 8);
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo.
2. `while (soldi < obiettivo)`

# Soluzione
```cpp
#include <iostream>

int anni_per_raddoppio(double soldi) {
    double obiettivo = soldi * 2;
    int anni = 0;
    while (soldi < obiettivo) {
        soldi *= 1.1;
        anni++;
    }
    return anni;
}

int main() {
    std::cout << anni_per_raddoppio(100) << '\n';
    return 0;
}
```
