---
title: "Scorrere un array"
type: code
xp: 25
---

# Spiegazione
Si scorre con un `for` sugli indici. La lunghezza di un array (solo dove è dichiarato!) si calcola con `sizeof`:

```c
int v[] = {3, 1, 4, 1, 5};
int n = sizeof v / sizeof v[0];   // 5
for (int i = 0; i < n; i++) {
    printf("%d\n", v[i]);
}
```

# Esempio
```c
int v[] = {2, 4, 6};
int n = sizeof v / sizeof v[0];
printf("%d elementi\n", n);
```

# Esercizio
Completa `int quanti_pari(void)`: con l'array `int v[] = {3, 8, 12, 7, 10, 1};` conta quanti numeri pari ci sono, calcolando la lunghezza con `sizeof`.

# Codice
```c
#include <stdio.h>

int quanti_pari(void) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", quanti_pari());
    return 0;
}
```

# Test
```c
eq_int("pari", quanti_pari(), 3);
```

# Suggerimenti
1. `int n = sizeof v / sizeof v[0];`
2. Un contatore che aumenta se `v[i] % 2 == 0`.

# Soluzione
```c
#include <stdio.h>

int quanti_pari(void) {
    int v[] = {3, 8, 12, 7, 10, 1};
    int n = sizeof v / sizeof v[0];
    int c = 0;
    for (int i = 0; i < n; i++) {
        if (v[i] % 2 == 0) c++;
    }
    return c;
}

int main(void) {
    printf("%d\n", quanti_pari());
    return 0;
}
```
