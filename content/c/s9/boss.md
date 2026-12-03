---
title: "Boss: il magazzino infinito"
type: boss
xp: 120
---

# Spiegazione
Il magazzino cresce senza limiti.

# Esempio
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

// scrivi qui le funzioni

int main(void) {
    printf("magazzino\n");
    return 0;
}
```

# Fase 1
Con il tipo `Nodo` (già dato come nel livello precedente), scrivi `Nodo *in_coda(Nodo *testa, int v)`: aggiunge in **fondo** e restituisce la testa (che cambia solo se la lista era vuota).

# Test 1
```c
Nodo *l = NULL;
l = in_coda(l, 1);
l = in_coda(l, 2);
l = in_coda(l, 3);
check("ordine", l && l->valore == 1 && l->next && l->next->valore == 2 && l->next->next && l->next->next->valore == 3, "attesa la lista 1 → 2 → 3");
```

# Suggerimenti 1
1. Crea il nodo con `next = NULL`.
2. Se la lista è vuota è lui la testa, altrimenti scorri fino all'ultimo.

# Fase 2
Scrivi `int lunghezza(const Nodo *t)` e `Nodo *togli(Nodo *t, int v)`: toglie (con `free`) il primo nodo con valore v e restituisce la testa.

# Test 2
```c
Nodo *l = NULL;
for (int i = 1; i <= 4; i++) l = in_coda(l, i);
l = togli(l, 1);
l = togli(l, 3);
l = togli(l, 9);
eq_int("lunghezza", lunghezza(l), 2);
check("rimasti", l && l->valore == 2 && l->next && l->next->valore == 4, "attesa la lista 2 → 4");
```

# Suggerimenti 2
1. Caso speciale: è la testa da togliere.
2. Altrimenti tieni il nodo precedente e ricollega `prec->next = nodo->next`.

# Fase 3
Scrivi `int *in_array(const Nodo *t, int *n)`: un array dinamico con i valori in ordine; la lunghezza va scritta in `*n`.

# Test 3
```c
Nodo *l = NULL;
for (int i = 1; i <= 3; i++) l = in_coda(l, i * 10);
int n = 0;
int *a = in_array(l, &n);
eq_int("n", n, 3);
if (a && n == 3) {
    eq_int("primo", a[0], 10);
    eq_int("ultimo", a[2], 30);
}
free(a);
```

# Suggerimenti 3
1. Prima conta con `lunghezza`.
2. Poi `malloc` e copia scorrendo la lista.

# Suggerimenti
1. Crea il nodo con `next = NULL`.
2. Se la lista è vuota è lui la testa, altrimenti scorri fino all'ultimo.

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

Nodo *in_coda(Nodo *testa, int v) {
    Nodo *n = malloc(sizeof(Nodo));
    n->valore = v;
    n->next = NULL;
    if (testa == NULL) return n;
    Nodo *p = testa;
    while (p->next) p = p->next;
    p->next = n;
    return testa;
}

int lunghezza(const Nodo *t) {
    int n = 0;
    for (; t; t = t->next) n++;
    return n;
}

Nodo *togli(Nodo *t, int v) {
    if (t == NULL) return NULL;
    if (t->valore == v) {
        Nodo *dopo = t->next;
        free(t);
        return dopo;
    }
    for (Nodo *p = t; p->next; p = p->next) {
        if (p->next->valore == v) {
            Nodo *x = p->next;
            p->next = x->next;
            free(x);
            break;
        }
    }
    return t;
}

int *in_array(const Nodo *t, int *n) {
    *n = lunghezza(t);
    int *a = malloc((*n > 0 ? *n : 1) * sizeof(int));
    for (int i = 0; t; t = t->next) a[i++] = t->valore;
    return a;
}

int main(void) {
    Nodo *l = in_coda(NULL, 1);
    printf("%d\n", lunghezza(l));
    return 0;
}
```
