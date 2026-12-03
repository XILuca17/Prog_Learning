---
title: "Definire una funzione"
type: code
xp: 25
---

# Spiegazione
Una funzione dichiara il tipo del risultato, il nome e i parametri con il loro tipo:

```c
int area(int base, int altezza) {
    return base * altezza;
}
```

I parametri sono **copie**: modificarli dentro la funzione non cambia le variabili di chi chiama.

# Esempio
```c
int doppio(int n) {
    return n * 2;
}
```

# Esercizio
Scrivi `int perimetro(int base, int altezza)` per un rettangolo.

# Codice
```c
#include <stdio.h>

// scrivi qui la funzione perimetro

int main(void) {
    printf("rettangoli\n");
    return 0;
}
```

# Test
```c
eq_int("3x4", perimetro(3, 4), 14);
eq_int("1x1", perimetro(1, 1), 4);
```

# Suggerimenti
1. `int perimetro(int base, int altezza) { ... }`
2. `return 2 * (base + altezza);`

# Soluzione
```c
#include <stdio.h>

int perimetro(int base, int altezza) {
    return 2 * (base + altezza);
}

int main(void) {
    printf("%d\n", perimetro(3, 4));
    return 0;
}
```
