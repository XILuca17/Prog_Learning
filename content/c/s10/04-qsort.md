---
title: "Ordinare con qsort"
type: code
xp: 25
---

# Spiegazione
`qsort` (da `stdlib.h`) ordina qualsiasi array. Vuole una funzione di confronto che riceve due `const void *` (puntatori "generici") e restituisce un numero negativo, zero o positivo:

```c
int crescente(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}
qsort(v, n, sizeof(int), crescente);
```

# Esempio
```c
int v[] = {3, 1, 2};
qsort(v, 3, sizeof(int), crescente);
```

# Esercizio
Con il tipo `Giocatore`, scrivi la funzione di confronto `int per_punti(const void *a, const void *b)` (punti **decrescenti**; a parità, nome in ordine alfabetico con `strcmp`) e `void classifica(Giocatore v[], int n)` che usa `qsort`.

# Codice
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    const char *nome;
    int punti;
} Giocatore;

int per_punti(const void *a, const void *b) {
    // scrivi qui
    return 0;
}

void classifica(Giocatore v[], int n) {
    // scrivi qui
}

int main(void) {
    Giocatore g[] = {{"Bob", 5}, {"Ada", 9}};
    classifica(g, 2);
    printf("%s\n", g[0].nome);
    return 0;
}
```

# Test
```c
Giocatore g[] = {{"Bob", 5}, {"Zoe", 9}, {"Ada", 9}, {"Cid", 1}};
classifica(g, 4);
eq_str("primo", g[0].nome, "Ada");
eq_str("secondo", g[1].nome, "Zoe");
eq_str("ultimo", g[3].nome, "Cid");
```

# Suggerimenti
1. Converti i `const void *` in `const Giocatore *`.
2. Decrescente: `y->punti - x->punti`.

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    const char *nome;
    int punti;
} Giocatore;

int per_punti(const void *a, const void *b) {
    const Giocatore *x = a, *y = b;
    if (x->punti != y->punti) return y->punti - x->punti;
    return strcmp(x->nome, y->nome);
}

void classifica(Giocatore v[], int n) {
    qsort(v, n, sizeof(Giocatore), per_punti);
}

int main(void) {
    Giocatore g[] = {{"Bob", 5}, {"Ada", 9}};
    classifica(g, 2);
    printf("%s\n", g[0].nome);
    return 0;
}
```
