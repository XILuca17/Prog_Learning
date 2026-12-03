---
title: "Almeno una volta: do-while"
type: code
xp: 25
---

# Spiegazione
`do { ... } while (condizione);` esegue il blocco **almeno una volta**, poi controlla la condizione:

```c
int n = 0;
do {
    printf("%d\n", n);
    n++;
} while (n < 3);
```

# Esempio
```c
int x = 10;
do {
    printf("eseguito con x = %d\n", x);
} while (x < 5);
```

# Esercizio
Completa `int somma_cifre(int n)` con un `do-while`: la somma delle cifre (`n % 10` è l'ultima cifra). Per 0 dà 0.

# Codice
```c
#include <stdio.h>

int somma_cifre(int n) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", somma_cifre(2024));
    return 0;
}
```

# Test
```c
eq_int("2024", somma_cifre(2024), 8);
eq_int("999", somma_cifre(999), 27);
eq_int("0", somma_cifre(0), 0);
```

# Suggerimenti
1. `s += n % 10;` poi `n /= 10;`
2. La condizione: `while (n > 0);` con il punto e virgola.

# Soluzione
```c
#include <stdio.h>

int somma_cifre(int n) {
    int s = 0;
    do {
        s += n % 10;
        n /= 10;
    } while (n > 0);
    return s;
}

int main(void) {
    printf("%d\n", somma_cifre(2024));
    return 0;
}
```
