---
title: "Ricorsione doppia"
type: code
xp: 25
---

# Spiegazione
Una funzione può chiamare sé stessa **più volte**. La successione di Fibonacci: ogni numero è la somma dei due precedenti (0, 1, 1, 2, 3, 5, 8…).

```c
fib(0) = 0, fib(1) = 1
fib(n) = fib(n - 1) + fib(n - 2)
```

# Esempio
```c
int conta_giu(int n) {
    if (n < 0) return 0;
    printf("%d\n", n);
    return conta_giu(n - 1);
}
```

# Esercizio
Scrivi `int fib(int n)` in modo ricorsivo.

# Codice
```c
#include <stdio.h>

int fib(int n) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", fib(10));
    return 0;
}
```

# Test
```c
eq_int("fib 0", fib(0), 0);
eq_int("fib 1", fib(1), 1);
eq_int("fib 10", fib(10), 55);
eq_int("fib 20", fib(20), 6765);
```

# Suggerimenti
1. Due casi base: 0 e 1 (cioè `n < 2` → `n`).
2. `return fib(n - 1) + fib(n - 2);`

# Soluzione
```c
#include <stdio.h>

int fib(int n) {
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);
}

int main(void) {
    printf("%d\n", fib(10));
    return 0;
}
```
