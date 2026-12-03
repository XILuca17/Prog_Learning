---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
`while (condizione)` ripete finché la condizione è vera:

```c
int n = 1;
while (n < 100) {
    n *= 2;
}
```

# Esempio
```c
int vite = 3;
while (vite > 0) {
    printf("vite: %d\n", vite);
    vite--;
}
```

# Esercizio
Completa `int cifre(int n)`: quante cifre ha un numero positivo (dividi per 10 finché arrivi a 0). Per 0 la risposta è 1.

# Codice
```c
#include <stdio.h>

int cifre(int n) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", cifre(2024));
    return 0;
}
```

# Test
```c
eq_int("2024", cifre(2024), 4);
eq_int("7", cifre(7), 1);
eq_int("0", cifre(0), 1);
eq_int("100000", cifre(100000), 6);
```

# Suggerimenti
1. `while (n > 0) { n /= 10; c++; }`
2. Attenzione al caso 0.

# Soluzione
```c
#include <stdio.h>

int cifre(int n) {
    int c = 0;
    while (n > 0) {
        n /= 10;
        c++;
    }
    return c > 0 ? c : 1;
}

int main(void) {
    printf("%d\n", cifre(2024));
    return 0;
}
```
