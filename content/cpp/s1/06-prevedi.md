---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera; `std::cout` stampa i `double` senza zeri inutili (`3.0` diventa `3`); `true` si stampa come `1`.

# Esempio
```cpp
std::cout << 7 / 2.0 << '\n';
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```cpp
#include <iostream>

int main() {
    int x = 7, y = 2;
    std::cout << x / y << '\n';
    std::cout << x % y << '\n';
    std::cout << static_cast<double>(x) / y << '\n';
    std::cout << 6.0 / 2 << '\n';
    std::cout << (x > y) << '\n';
    std::cout << x << y << '\n';
    return 0;
}
```

# Suggerimenti
1. `6.0 / 2` vale 3 e si stampa `3`.
2. L'ultima riga non mette spazi tra i numeri.

# Soluzione
```
3
1
3.5
3
1
72
```
