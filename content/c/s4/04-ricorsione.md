---
title: "Ricorsione"
type: code
xp: 25
---

# Spiegazione
Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un **caso base** che si risolve subito:

```c
int fattoriale(int n) {
    if (n <= 1) return 1;          // caso base
    return n * fattoriale(n - 1);  // passo ricorsivo
}
```

# Esempio
```c
int somma(int n) {
    if (n == 0) return 0;
    return n + somma(n - 1);
}
```

# Esercizio
Scrivi `int potenza(int b, int e)` in modo ricorsivo (b alla e, con e ≥ 0).

# Codice
```c
#include <stdio.h>

int potenza(int b, int e) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", potenza(2, 10));
    return 0;
}
```

# Test
```c
eq_int("2^10", potenza(2, 10), 1024);
eq_int("3^0", potenza(3, 0), 1);
eq_int("5^3", potenza(5, 3), 125);
```

# Suggerimenti
1. Caso base: `e == 0` → 1.
2. Passo: `b * potenza(b, e - 1)`.

# Soluzione
```c
#include <stdio.h>

int potenza(int b, int e) {
    if (e == 0) return 1;
    return b * potenza(b, e - 1);
}

int main(void) {
    printf("%d\n", potenza(2, 10));
    return 0;
}
```
