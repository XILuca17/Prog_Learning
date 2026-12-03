---
title: "Far crescere: realloc"
type: code
xp: 25
---

# Spiegazione
`realloc(p, nuovi_byte)` cambia la dimensione di un blocco (copiando i dati se deve spostarlo) e restituisce il nuovo indirizzo. Così si costruiscono array che **crescono**:

```c
typedef struct {
    int *dati;
    int n, cap;
} Lista;

if (l->n == l->cap) {
    l->cap = l->cap ? l->cap * 2 : 4;
    l->dati = realloc(l->dati, l->cap * sizeof(int));
}
l->dati[l->n++] = x;
```

# Esempio
```c
int *v = malloc(2 * sizeof(int));
v = realloc(v, 10 * sizeof(int));
v[9] = 1;
free(v);
```

# Esercizio
Con il tipo `Lista` (inizialmente `{NULL, 0, 0}`), scrivi `void aggiungi(Lista *l, int x)` che raddoppia la capacità quando è piena (partendo da 4), e `void libera(Lista *l)`.

# Codice
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *dati;
    int n, cap;
} Lista;

void aggiungi(Lista *l, int x) {
    // scrivi qui
}

void libera(Lista *l) {
    // scrivi qui
}

int main(void) {
    Lista l = {NULL, 0, 0};
    aggiungi(&l, 5);
    libera(&l);
    return 0;
}
```

# Test
```c
Lista l = {NULL, 0, 0};
for (int i = 0; i < 100; i++) aggiungi(&l, i * 2);
eq_int("n", l.n, 100);
check("capacità", l.cap >= 100, "la capacità deve bastare");
if (l.n == 100) eq_int("ultimo", l.dati[99], 198);
libera(&l);
check("liberata", l.dati == NULL && l.n == 0, "libera deve azzerare la lista");
```

# Suggerimenti
1. Quando `l->n == l->cap`, nuova capacità e `realloc`.
2. `realloc(NULL, ...)` funziona come `malloc`.

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *dati;
    int n, cap;
} Lista;

void aggiungi(Lista *l, int x) {
    if (l->n == l->cap) {
        l->cap = l->cap ? l->cap * 2 : 4;
        l->dati = realloc(l->dati, l->cap * sizeof(int));
    }
    l->dati[l->n++] = x;
}

void libera(Lista *l) {
    free(l->dati);
    l->dati = NULL;
    l->n = l->cap = 0;
}

int main(void) {
    Lista l = {NULL, 0, 0};
    aggiungi(&l, 5);
    printf("%d\n", l.dati[0]);
    libera(&l);
    return 0;
}
```
