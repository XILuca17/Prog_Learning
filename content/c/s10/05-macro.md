---
title: "Macro del preprocessore"
type: code
xp: 25
---

# Spiegazione
Prima della compilazione, il **preprocessore** sostituisce le macro. Una macro con parametri sembra una funzione, ma è solo testo sostituito: per questo i parametri vanno sempre **tra parentesi**!

```c
#define QUADRATO(x) ((x) * (x))
#define MIN(a, b) ((a) < (b) ? (a) : (b))

QUADRATO(1 + 2)   // ((1 + 2) * (1 + 2)) = 9
```

Senza parentesi, `x * x` con `1 + 2` darebbe `1 + 2 * 1 + 2` = 5!

# Esempio
```c
#define DOPPIO(x) (2 * (x))
printf("%d\n", DOPPIO(3 + 1));
```

# Esercizio
Definisci le macro `MAX(a, b)` e `LIMITA(x, lo, hi)` (x tenuto tra lo e hi, usando anche `MAX` e una `MIN` che scrivi tu).

# Codice
```c
#include <stdio.h>

// scrivi qui le macro MAX, MIN e LIMITA

int main(void) {
    printf("macro\n");
    return 0;
}
```

# Test
```c
eq_int("max", MAX(3, 9), 9);
eq_int("max espressioni", MAX(1 + 1, 2 * 0), 2);
eq_int("sopra", LIMITA(15, 0, 10), 10);
eq_int("sotto", LIMITA(-4, 0, 10), 0);
eq_int("dentro", LIMITA(2 + 3, 0, 10), 5);
```

# Suggerimenti
1. `#define MAX(a, b) ((a) > (b) ? (a) : (b))`
2. `LIMITA` = il minimo tra `MAX(x, lo)` e `hi`.

# Soluzione
```c
#include <stdio.h>

#define MAX(a, b) ((a) > (b) ? (a) : (b))
#define MIN(a, b) ((a) < (b) ? (a) : (b))
#define LIMITA(x, lo, hi) MIN(MAX((x), (lo)), (hi))

int main(void) {
    printf("%d\n", LIMITA(15, 0, 10));
    return 0;
}
```
