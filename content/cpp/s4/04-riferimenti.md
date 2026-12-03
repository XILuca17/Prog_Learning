---
title: "Riferimenti: modificare l'originale"
type: code
xp: 25
---

# Spiegazione
Un **riferimento** (`int &`) è un altro nome per una variabile esistente. Un parametro per riferimento permette alla funzione di **modificare** la variabile di chi chiama, senza puntatori:

```cpp
void azzera(int &n) {
    n = 0;
}
int x = 5;
azzera(x);   // ora x vale 0
```

# Esempio
```cpp
void raddoppia(int &n) { n *= 2; }
```

# Esercizio
Scrivi `void scambia(int &a, int &b)`.

# Codice
```cpp
#include <iostream>

void scambia(int &a, int &b) {
    // scrivi qui
}

int main() {
    int x = 1, y = 2;
    scambia(x, y);
    std::cout << x << " " << y << '\n';
    return 0;
}
```

# Test
```cpp
int x = 1, y = 2;
scambia(x, y);
eq("x", x, 2);
eq("y", y, 1);
```

# Suggerimenti
1. `void scambia(int &a, int &b)`
2. Una variabile d'appoggio. (Esiste anche `std::swap`!)

# Soluzione
```cpp
#include <iostream>

void scambia(int &a, int &b) {
    int t = a;
    a = b;
    b = t;
}

int main() {
    int x = 1, y = 2;
    scambia(x, y);
    std::cout << x << " " << y << '\n';
    return 0;
}
```
