---
title: Operatori sui bit
type: predict
xp: 35
---

# Spiegazione
C lavora direttamente sui **bit** dei numeri:

| Operatore | Nome | Esempio (in binario) |
|---|---|---|
| `&` | AND | `1100 & 1010 = 1000` |
| `\|` | OR | `1100 \| 1010 = 1110` |
| `^` | XOR | `1100 ^ 1010 = 0110` |
| `~` | NOT | inverte tutti i bit |
| `<<` | shift a sinistra | `0011 << 2 = 1100` (moltiplica per 4) |
| `>>` | shift a destra | `1100 >> 2 = 0011` (divide per 4) |

Uso tipico: le **flag**, tanti interruttori in un solo intero.

```c
#define VOLA   (1 << 0)   // 1
#define NUOTA  (1 << 1)   // 2
#define SCAVA  (1 << 2)   // 4

int poteri = VOLA | SCAVA;        // accende due bit
if (poteri & NUOTA) { ... }       // controlla un bit
poteri |= NUOTA;                  // accende
poteri &= ~VOLA;                  // spegne
poteri ^= SCAVA;                  // inverte
```

# Esempio
```c
int conta_bit(unsigned x) {
    int n = 0;
    while (x) { n += x & 1; x >>= 1; }
    return n;
}
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```c
#include <stdio.h>

int main(void) {
    int a = 12, b = 10;
    printf("%d %d %d\n", a & b, a | b, a ^ b);
    printf("%d %d\n", 1 << 4, 200 >> 3);
    int f = 0;
    f |= 1;
    f |= 4;
    f |= 8;
    printf("%d\n", f);
    f &= ~4;
    printf("%d %d\n", f, (f & 4) != 0);
    f ^= 3;
    printf("%d\n", f);
    return 0;
}
```

# Suggerimenti
1. 12 è `1100`, 10 è `1010`.
2. `1 << 4` è 16; `200 >> 3` è 200 / 8.
3. `f` diventa 1+4+8 = 13; spegnendo il 4 resta 9 (`1001`); poi XOR con `0011`.

# Soluzione
```
8 14 6
16 25
13
9 0
10
```
