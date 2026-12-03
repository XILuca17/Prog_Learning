---
title: "Boss: il ladro di puntatori"
type: boss
xp: 120
---

# Spiegazione
Il ladro sposta i valori in memoria.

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

// scrivi qui le funzioni

int main(void) {
    printf("puntatori\n");
    return 0;
}
```

# Fase 1
Scrivi `void ruota3(int *a, int *b, int *c)`: a prende il valore di b, b quello di c, c quello di a.

# Test 1
```c
int x = 1, y = 2, z = 3;
ruota3(&x, &y, &z);
eq_int("x", x, 2);
eq_int("y", y, 3);
eq_int("z", z, 1);
```

# Suggerimenti 1
1. Salva `*a` in una variabile.
2. Poi `*a = *b; *b = *c; *c = t;`

# Fase 2
Scrivi `int statistiche(const int v[], int n, int *somma, double *media)`: scrive somma e media e restituisce 1; se n è 0 restituisce 0 senza scrivere nulla.

# Test 2
```c
int v[] = {2, 4, 9};
int s = 0;
double m = 0;
eq_int("ok", statistiche(v, 3, &s, &m), 1);
eq_int("somma", s, 15);
eq_double("media", m, 5.0);
eq_int("vuoto", statistiche(v, 0, &s, &m), 0);
```

# Suggerimenti 2
1. Controlla subito `n == 0`.
2. `*media = (double)*somma / n;`

# Fase 3
Scrivi `int *massimo(int *inizio, int *fine)`: il puntatore al valore più grande tra inizio e fine (escluso), `NULL` se vuoto.

# Test 3
```c
int v[] = {4, 8, 2};
check("massimo", massimo(v, v + 3) == &v[1], "deve puntare a v[1]");
check("vuoto", massimo(v, v) == NULL, "con zero elementi serve NULL");
```

# Suggerimenti 3
1. Se `inizio == fine` restituisci `NULL`.
2. Tieni il puntatore migliore e avanza con `p++`.

# Suggerimenti
1. Salva `*a` in una variabile.
2. Poi `*a = *b; *b = *c; *c = t;`

# Soluzione
```c
#include <stdio.h>

void ruota3(int *a, int *b, int *c) {
    int t = *a;
    *a = *b;
    *b = *c;
    *c = t;
}

int statistiche(const int v[], int n, int *somma, double *media) {
    if (n == 0) return 0;
    *somma = 0;
    for (int i = 0; i < n; i++) *somma += v[i];
    *media = (double)*somma / n;
    return 1;
}

int *massimo(int *inizio, int *fine) {
    if (inizio == fine) return NULL;
    int *m = inizio;
    for (int *p = inizio; p < fine; p++) {
        if (*p > *m) m = p;
    }
    return m;
}

int main(void) {
    int x = 1, y = 2, z = 3;
    ruota3(&x, &y, &z);
    printf("%d %d %d\n", x, y, z);
    return 0;
}
```
