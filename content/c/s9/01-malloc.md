---
title: "Chiedere memoria: malloc e free"
type: code
xp: 25
---

# Spiegazione
`malloc(byte)` (da `stdlib.h`) chiede al sistema un blocco di memoria e ne restituisce l'indirizzo (o `NULL` se non c'è spazio). Quando non serve più, va **restituita** con `free`, altrimenti si "perde" (*memory leak*).

```c
int *v = malloc(n * sizeof(int));
if (v == NULL) return;   // memoria finita
v[0] = 42;
free(v);
```

# Esempio
```c
int *p = malloc(sizeof(int));
*p = 7;
printf("%d\n", *p);
free(p);
```

# Esercizio
Scrivi `int *quadrati(int n)`: crea con `malloc` un array di n interi con i quadrati 0, 1, 4, 9… e lo restituisce (sarà chi chiama a fare `free`).

# Codice
```c
#include <stdio.h>
#include <stdlib.h>

int *quadrati(int n) {
    // scrivi qui
    return NULL;
}

int main(void) {
    int *q = quadrati(4);
    if (q) printf("%d\n", q[3]);
    free(q);
    return 0;
}
```

# Test
```c
int *q = quadrati(5);
check("non NULL", q != NULL, "malloc ha restituito NULL");
if (q) {
    eq_int("q[0]", q[0], 0);
    eq_int("q[4]", q[4], 16);
    free(q);
}
```

# Suggerimenti
1. `malloc(n * sizeof(int))`
2. Riempi con un `for` e restituisci il puntatore.

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>

int *quadrati(int n) {
    int *v = malloc(n * sizeof(int));
    if (v == NULL) return NULL;
    for (int i = 0; i < n; i++) v[i] = i * i;
    return v;
}

int main(void) {
    int *q = quadrati(4);
    printf("%d\n", q[3]);
    free(q);
    return 0;
}
```
