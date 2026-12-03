---
title: "Il puntatore NULL"
type: code
xp: 25
---

# Spiegazione
`NULL` è un puntatore che **non punta a niente**. Si usa per dire "non trovato" o "non c'è"; prima di usare `*p` bisogna controllare che non sia `NULL`!

```c
int *trova(int v[], int n, int x) {
    for (int i = 0; i < n; i++)
        if (v[i] == x) return &v[i];
    return NULL;
}
```

# Esempio
```c
int *p = NULL;
if (p == NULL) printf("niente\n");
```

# Esercizio
Scrivi `int *primo_negativo(int v[], int n)`: l'indirizzo del primo numero negativo, oppure `NULL`.

# Codice
```c
#include <stdio.h>

int *primo_negativo(int v[], int n) {
    // scrivi qui
    return v;
}

int main(void) {
    int v[] = {3, -2, 5};
    int *p = primo_negativo(v, 3);
    if (p) printf("%d\n", *p);
    return 0;
}
```

# Test
```c
int v[] = {3, -2, 5, -7};
int *p = primo_negativo(v, 4);
check("trovato", p == &v[1], "deve puntare a v[1]");
if (p) *p = 0;
eq_int("modificabile", v[1], 0);
int w[] = {1, 2};
check("non trovato", primo_negativo(w, 2) == NULL, "senza negativi serve NULL");
```

# Suggerimenti
1. `return &v[i];` restituisce l'indirizzo.
2. Alla fine `return NULL;`

# Soluzione
```c
#include <stdio.h>

int *primo_negativo(int v[], int n) {
    for (int i = 0; i < n; i++) {
        if (v[i] < 0) return &v[i];
    }
    return NULL;
}

int main(void) {
    int v[] = {3, -2, 5};
    int *p = primo_negativo(v, 3);
    if (p) printf("%d\n", *p);
    return 0;
}
```
