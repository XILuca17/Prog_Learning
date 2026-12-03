---
title: "Ricorsione"
type: code
xp: 25
---

# Spiegazione
Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un caso base:

```cpp
int fattoriale(int n) {
    if (n <= 1) return 1;
    return n * fattoriale(n - 1);
}
```

# Esempio
```cpp
int somma(int n) { return n == 0 ? 0 : n + somma(n - 1); }
```

# Esercizio
Scrivi `int fib(int n)` ricorsiva (0, 1, 1, 2, 3, 5, 8…).

# Codice
```cpp
#include <iostream>

int fib(int n) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << fib(10) << '\n';
    return 0;
}
```

# Test
```cpp
eq("fib 0", fib(0), 0);
eq("fib 1", fib(1), 1);
eq("fib 10", fib(10), 55);
eq("fib 20", fib(20), 6765);
```

# Suggerimenti
1. Casi base: `n < 2` → `n`.
2. `fib(n - 1) + fib(n - 2)`

# Soluzione
```cpp
#include <iostream>

int fib(int n) {
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);
}

int main() {
    std::cout << fib(10) << '\n';
    return 0;
}
```
