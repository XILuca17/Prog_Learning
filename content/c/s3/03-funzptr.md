---
title: Puntatori a funzione e qsort
type: fill
xp: 35
---

# Spiegazione
In C anche le funzioni hanno un indirizzo: si possono memorizzare in variabili e passare ad altre funzioni.

```c
int doppio(int x) { return 2 * x; }

int (*f)(int) = doppio;   // f è un puntatore a funzione int -> int
f(5);                     // 10

typedef int (*Operazione)(int);   // un nome più leggibile
```

La libreria standard usa questa idea in `qsort` (in `<stdlib.h>`), che ordina **qualsiasi** array se gli dai una funzione di confronto:

```c
int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);      // negativo, zero o positivo
}
qsort(v, n, sizeof(int), cmp_int);
```

`void *` è un "puntatore generico": va convertito al tipo vero prima di leggerlo.

# Esempio
```c
void applica(int *v, int n, int (*f)(int)) {
    for (int i = 0; i < n; i++) v[i] = f(v[i]);
}
```

# Esercizio
Completa: `applica` usa il puntatore a funzione; `cmp_desc` ordina in modo **decrescente**; `ordina_per_punti` ordina un array di `Giocatore` per punti decrescenti.

# Codice
```c
#include <stdlib.h>

typedef struct { const char *nome; int punti; } Giocatore;

int quadrato(int x) { return x * x; }

void applica(int *v, int n, int (___)(int)) {
    for (int i = 0; i < n; i++) v[i] = f(v[i]);
}

int cmp_desc(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return ___;
}

int cmp_giocatore(const void *a, const void *b) {
    const Giocatore *g1 = a, *g2 = b;
    return g2->punti - g1->punti;
}

void ordina_per_punti(Giocatore *g, int n) {
    qsort(g, n, ___, cmp_giocatore);
}
```

# Test
```c
int v[] = {1, 2, 3};
applica(v, 3, quadrato);
eq_int("quadrati", v[2], 9);
int w[] = {5, 1, 9, 3};
qsort(w, 4, sizeof(int), cmp_desc);
eq_int("primo", w[0], 9);
eq_int("ultimo", w[3], 1);
Giocatore g[] = {{"Ada", 50}, {"Bob", 90}, {"Cid", 70}};
ordina_per_punti(g, 3);
eq_str("primo giocatore", g[0].nome, "Bob");
eq_str("ultimo giocatore", g[2].nome, "Ada");
```

# Suggerimenti
1. Un parametro puntatore a funzione si scrive `int (*f)(int)`.
2. Per l'ordine decrescente inverti il confronto: `(y > x) - (y < x)`.
3. La dimensione di un elemento è `sizeof(Giocatore)`.

# Soluzione
```c
#include <stdlib.h>

typedef struct { const char *nome; int punti; } Giocatore;

int quadrato(int x) { return x * x; }

void applica(int *v, int n, int (*f)(int)) {
    for (int i = 0; i < n; i++) v[i] = f(v[i]);
}

int cmp_desc(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (y > x) - (y < x);
}

int cmp_giocatore(const void *a, const void *b) {
    const Giocatore *g1 = a, *g2 = b;
    return g2->punti - g1->punti;
}

void ordina_per_punti(Giocatore *g, int n) {
    qsort(g, n, sizeof(Giocatore), cmp_giocatore);
}
```
