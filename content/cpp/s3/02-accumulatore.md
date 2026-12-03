---
title: "Accumulare un risultato"
type: code
xp: 25
---

# Spiegazione
```cpp
int totale = 0;
for (int i = 1; i <= 3; i++) totale += i;   // 6
```

# Esempio
```cpp
long long p = 1;
for (int i = 1; i <= 10; i++) p *= i;
std::cout << p << '\n';
```

# Esercizio
Completa `int somma_pari(int n)`: la somma dei pari da 2 a n.

# Codice
```cpp
#include <iostream>

int somma_pari(int n) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << somma_pari(10) << '\n';
    return 0;
}
```

# Test
```cpp
eq("fino a 10", somma_pari(10), 30);
eq("fino a 7", somma_pari(7), 12);
eq("fino a 1", somma_pari(1), 0);
```

# Suggerimenti
1. Parti da `totale = 0` e da `i = 2`.
2. Il passo è `i += 2`.

# Soluzione
```cpp
#include <iostream>

int somma_pari(int n) {
    int totale = 0;
    for (int i = 2; i <= n; i += 2) totale += i;
    return totale;
}

int main() {
    std::cout << somma_pari(10) << '\n';
    return 0;
}
```
