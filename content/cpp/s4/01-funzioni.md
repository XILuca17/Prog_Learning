---
title: "Definire una funzione"
type: code
xp: 25
---

# Spiegazione
```cpp
int area(int base, int altezza) {
    return base * altezza;
}
```

I parametri normali sono **copie** dei valori passati.

# Esempio
```cpp
int doppio(int n) { return n * 2; }
```

# Esercizio
Scrivi `int perimetro(int base, int altezza)` per un rettangolo.

# Codice
```cpp
#include <iostream>

// scrivi qui la funzione perimetro

int main() {
    std::cout << "rettangoli\n";
    return 0;
}
```

# Test
```cpp
eq("3x4", perimetro(3, 4), 14);
eq("1x1", perimetro(1, 1), 4);
```

# Suggerimenti
1. `int perimetro(int base, int altezza) { ... }`
2. `return 2 * (base + altezza);`

# Soluzione
```cpp
#include <iostream>

int perimetro(int base, int altezza) {
    return 2 * (base + altezza);
}

int main() {
    std::cout << perimetro(3, 4) << '\n';
    return 0;
}
```
