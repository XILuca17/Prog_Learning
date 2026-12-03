---
title: "Copiare in memoria nuova"
type: code
xp: 25
---

# Spiegazione
Spesso si crea una **copia** indipendente di un array. `memcpy(dest, src, byte)` (da `string.h`) copia un blocco di memoria:

```c
int *copia = malloc(n * sizeof(int));
memcpy(copia, originale, n * sizeof(int));
```

# Esempio
```c
int a[] = {1, 2, 3};
int b[3];
memcpy(b, a, sizeof a);
printf("%d\n", b[2]);
```

# Esercizio
Scrivi `int *unisci(const int a[], int na, const int b[], int nb)`: un nuovo array con prima gli elementi di a e poi quelli di b.

# Codice
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int *unisci(const int a[], int na, const int b[], int nb) {
    // scrivi qui
    return NULL;
}

int main(void) {
    int a[] = {1}, b[] = {2, 3};
    int *u = unisci(a, 1, b, 2);
    if (u) printf("%d\n", u[0]);
    free(u);
    return 0;
}
```

# Test
```c
int a[] = {1, 2}, b[] = {7, 8, 9};
int *u = unisci(a, 2, b, 3);
check("non NULL", u != NULL, "malloc ha restituito NULL");
if (u) {
    eq_int("u[0]", u[0], 1);
    eq_int("u[2]", u[2], 7);
    eq_int("u[4]", u[4], 9);
    free(u);
}
```

# Suggerimenti
1. La dimensione totale è `(na + nb) * sizeof(int)`.
2. La seconda copia parte da `r + na`.

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int *unisci(const int a[], int na, const int b[], int nb) {
    int *r = malloc((na + nb) * sizeof(int));
    if (r == NULL) return NULL;
    memcpy(r, a, na * sizeof(int));
    memcpy(r + na, b, nb * sizeof(int));
    return r;
}

int main(void) {
    int a[] = {1}, b[] = {2, 3};
    int *u = unisci(a, 1, b, 2);
    printf("%d %d %d\n", u[0], u[1], u[2]);
    free(u);
    return 0;
}
```
