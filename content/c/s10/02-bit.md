---
title: "Operatori sui bit"
type: code
xp: 25
---

# Spiegazione
I numeri sono fatti di **bit**. Gli operatori sui bit lavorano su ognuno:

| | |
|---|---|
| `a & b` | AND: 1 dove entrambi sono 1 |
| `a \| b` | OR: 1 dove almeno uno è 1 |
| `a ^ b` | XOR: 1 dove sono diversi |
| `1 << n` | il bit n acceso (2 alla n) |

Si usano per i **permessi** o le opzioni: ogni bit è un sì/no.

```c
#define LETTURA   (1 << 0)
#define SCRITTURA (1 << 1)
int p = LETTURA | SCRITTURA;
if (p & SCRITTURA) { ... }
p &= ~SCRITTURA;   // spegne il bit
```

# Esempio
```c
printf("%d %d %d\n", 6 & 3, 6 | 3, 1 << 4);
```

# Esercizio
Scrivi `int bit_accesi(unsigned int n)`: quanti bit valgono 1 (controlla `n & 1` e sposta con `n >>= 1`).

# Codice
```c
#include <stdio.h>

int bit_accesi(unsigned int n) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", bit_accesi(7));
    return 0;
}
```

# Test
```c
eq_int("7 = 111", bit_accesi(7), 3);
eq_int("8 = 1000", bit_accesi(8), 1);
eq_int("0", bit_accesi(0), 0);
eq_int("255", bit_accesi(255), 8);
```

# Suggerimenti
1. `n & 1` è l'ultimo bit.
2. `n >>= 1` lo butta via spostando tutto a destra.

# Soluzione
```c
#include <stdio.h>

int bit_accesi(unsigned int n) {
    int c = 0;
    while (n) {
        c += n & 1;
        n >>= 1;
    }
    return c;
}

int main(void) {
    printf("%d\n", bit_accesi(7));
    return 0;
}
```
