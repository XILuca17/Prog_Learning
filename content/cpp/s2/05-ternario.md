---
title: "L'operatore ternario"
type: code
xp: 25
---

# Spiegazione
`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```cpp
int max = a > b ? a : b;
std::string s = n % 2 == 0 ? "pari" : "dispari";
```

# Esempio
```cpp
int n = 7;
std::cout << (n % 2 == 0 ? "pari" : "dispari") << '\n';
```

# Esercizio
Completa `int massimo3(int a, int b, int c)` usando l'operatore ternario.

# Codice
```cpp
#include <iostream>

int massimo3(int a, int b, int c) {
    // scrivi qui
    return 0;
}

int main() {
    std::cout << massimo3(3, 9, 4) << '\n';
    return 0;
}
```

# Test
```cpp
eq("in mezzo", massimo3(3, 9, 4), 9);
eq("ultimo", massimo3(1, 2, 3), 3);
eq("primo", massimo3(5, 5, -1), 5);
```

# Suggerimenti
1. Prima il massimo tra `a` e `b`.
2. Poi confrontalo con `c`.

# Soluzione
```cpp
#include <iostream>

int massimo3(int a, int b, int c) {
    int m = a > b ? a : b;
    return m > c ? m : c;
}

int main() {
    std::cout << massimo3(3, 9, 4) << '\n';
    return 0;
}
```
