---
title: "Liste collegate"
type: code
xp: 25
---

# Spiegazione
Una **lista collegata** è fatta di **nodi** allocati uno per uno: ognuno contiene un valore e il puntatore al nodo successivo (`NULL` per l'ultimo).

```c
typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

Nodo *in_testa(Nodo *testa, int v) {
    Nodo *n = malloc(sizeof(Nodo));
    n->valore = v;
    n->next = testa;
    return n;   // la nuova testa
}
```

# Esempio
```c
for (Nodo *p = testa; p != NULL; p = p->next) {
    printf("%d\n", p->valore);
}
```

# Esercizio
Con il tipo `Nodo`, scrivi `Nodo *in_testa(Nodo *testa, int v)`, `int somma(const Nodo *testa)` e `void libera(Nodo *testa)`.

# Codice
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

Nodo *in_testa(Nodo *testa, int v) {
    // scrivi qui
    return testa;
}

int somma(const Nodo *testa) {
    // scrivi qui
    return -1;
}

void libera(Nodo *testa) {
    // scrivi qui
}

int main(void) {
    Nodo *l = in_testa(NULL, 1);
    printf("%d\n", somma(l));
    libera(l);
    return 0;
}
```

# Test
```c
Nodo *l = NULL;
for (int i = 1; i <= 4; i++) l = in_testa(l, i);
check("testa", l != NULL && l->valore == 4, "l'ultimo inserito è in testa");
eq_int("somma", somma(l), 10);
eq_int("vuota", somma(NULL), 0);
libera(l);
```

# Suggerimenti
1. In `libera` salva `next` **prima** di fare `free`.
2. Si scorre con `p = p->next`.

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

Nodo *in_testa(Nodo *testa, int v) {
    Nodo *n = malloc(sizeof(Nodo));
    n->valore = v;
    n->next = testa;
    return n;
}

int somma(const Nodo *testa) {
    int s = 0;
    for (const Nodo *p = testa; p != NULL; p = p->next) s += p->valore;
    return s;
}

void libera(Nodo *testa) {
    while (testa) {
        Nodo *dopo = testa->next;
        free(testa);
        testa = dopo;
    }
}

int main(void) {
    Nodo *l = in_testa(NULL, 1);
    l = in_testa(l, 2);
    printf("%d\n", somma(l));
    libera(l);
    return 0;
}
```
