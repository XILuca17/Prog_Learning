---
title: "Puntatori e array"
type: code
xp: 25
---

# Spiegazione
Il nome di un array è (quasi) un puntatore al suo primo elemento. `p + 1` punta all'elemento **successivo** e `*(p + i)` è lo stesso di `p[i]`:

```c
int v[] = {10, 20, 30};
int *p = v;
*(p + 2)    // 30
p++;        // ora punta a v[1]
```

# Esempio
```c
int v[] = {10, 20, 30};
int *p = v;
p++;
printf("%d\n", *p);
```

# Esercizio
Scrivi `int somma_puntatori(const int *inizio, const int *fine)`: somma gli elementi da `inizio` incluso a `fine` escluso, facendo avanzare un puntatore (senza indici).

# Codice
```c
#include <stdio.h>

int somma_puntatori(const int *inizio, const int *fine) {
    // scrivi qui
    return -1;
}

int main(void) {
    int v[] = {1, 2, 3};
    printf("%d\n", somma_puntatori(v, v + 3));
    return 0;
}
```

# Test
```c
int v[] = {1, 2, 3, 4, 5};
eq_int("tutti", somma_puntatori(v, v + 5), 15);
eq_int("in mezzo", somma_puntatori(v + 1, v + 3), 5);
eq_int("nessuno", somma_puntatori(v, v), 0);
```

# Suggerimenti
1. `for (const int *p = inizio; p < fine; p++)`
2. Somma `*p`.

# Soluzione
```c
#include <stdio.h>

int somma_puntatori(const int *inizio, const int *fine) {
    int s = 0;
    for (const int *p = inizio; p < fine; p++) {
        s += *p;
    }
    return s;
}

int main(void) {
    int v[] = {1, 2, 3};
    printf("%d\n", somma_puntatori(v, v + 3));
    return 0;
}
```
