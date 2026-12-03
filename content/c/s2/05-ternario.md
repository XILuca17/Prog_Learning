---
title: "L'operatore ternario"
type: code
xp: 25
---

# Spiegazione
`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`. È un `if` dentro un'espressione:

```c
int max = (a > b) ? a : b;
printf("%s\n", n % 2 == 0 ? "pari" : "dispari");
```

# Esempio
```c
int n = 7;
printf("%s\n", n % 2 == 0 ? "pari" : "dispari");
```

# Esercizio
Completa `int massimo3(int a, int b, int c)` usando l'operatore ternario (anche due volte).

# Codice
```c
#include <stdio.h>

int massimo3(int a, int b, int c) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", massimo3(3, 9, 4));
    return 0;
}
```

# Test
```c
eq_int("in mezzo", massimo3(3, 9, 4), 9);
eq_int("ultimo", massimo3(1, 2, 3), 3);
eq_int("primo", massimo3(5, 5, -1), 5);
```

# Suggerimenti
1. Prima il massimo tra `a` e `b`.
2. Poi confrontalo con `c`.

# Soluzione
```c
#include <stdio.h>

int massimo3(int a, int b, int c) {
    int m = a > b ? a : b;
    return m > c ? m : c;
}

int main(void) {
    printf("%d\n", massimo3(3, 9, 4));
    return 0;
}
```
