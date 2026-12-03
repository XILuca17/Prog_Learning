---
title: "break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro successivo

```c
for (int i = 1; i <= 10; i++) {
    if (i % 3 == 0) continue;   // salta i multipli di 3
    if (i > 7) break;           // basta così
    printf("%d\n", i);
}
```

# Esempio
```c
for (int i = 1; i <= 6; i++) {
    if (i % 2 == 0) continue;
    printf("%d ", i);
}
printf("\n");
```

# Esercizio
Completa `int primo_divisore(int n)`: il più piccolo divisore di n maggiore di 1 (per un numero primo è n stesso). Usa `break`.

# Codice
```c
#include <stdio.h>

int primo_divisore(int n) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", primo_divisore(91));
    return 0;
}
```

# Test
```c
eq_int("91", primo_divisore(91), 7);
eq_int("primo", primo_divisore(13), 13);
eq_int("pari", primo_divisore(100), 2);
```

# Suggerimenti
1. Dichiara `d` **fuori** dal `for`, così esiste anche dopo.
2. Appena `n % d == 0`, `break`.

# Soluzione
```c
#include <stdio.h>

int primo_divisore(int n) {
    int d;
    for (d = 2; d < n; d++) {
        if (n % d == 0) break;
    }
    return d;
}

int main(void) {
    printf("%d\n", primo_divisore(91));
    return 0;
}
```
