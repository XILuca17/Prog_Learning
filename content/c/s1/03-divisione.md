---
title: "Divisione intera e resto"
type: code
xp: 25
---

# Spiegazione
Tra due `int`, `/` fa la divisione **intera** (`7 / 2` è `3`) e `%` dà il **resto** (`7 % 2` è `1`).

Una **funzione** riceve dei parametri e con `return` restituisce un valore del tipo indicato prima del nome:

```c
int ore(int minuti) {
    return minuti / 60;
}
```

# Esempio
```c
printf("%d %d\n", 17 / 5, 17 % 5);
```

# Esercizio
Completa `int minuti_avanzati(int totale)`: i minuti che avanzano dopo aver tolto le ore piene.

# Codice
```c
#include <stdio.h>

int minuti_avanzati(int totale) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", minuti_avanzati(135));
    return 0;
}
```

# Test
```c
eq_int("135", minuti_avanzati(135), 15);
eq_int("60", minuti_avanzati(60), 0);
eq_int("59", minuti_avanzati(59), 59);
```

# Suggerimenti
1. Un'ora ha 60 minuti.
2. `return totale % 60;`

# Soluzione
```c
#include <stdio.h>

int minuti_avanzati(int totale) {
    return totale % 60;
}

int main(void) {
    printf("%d\n", minuti_avanzati(135));
    return 0;
}
```
