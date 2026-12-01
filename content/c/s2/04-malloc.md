---
title: Memoria dinamica
type: bug
xp: 35
---

# Spiegazione
Le variabili locali vivono sullo **stack** e spariscono quando la funzione termina. Per memoria che deve sopravvivere, o la cui dimensione si conosce solo durante l'esecuzione, si usa lo **heap**:

```c
#include <stdlib.h>

int *v = malloc(n * sizeof(int));   // chiede memoria (non inizializzata)
if (v == NULL) { /* memoria esaurita */ }
int *z = calloc(n, sizeof(int));    // come malloc, ma azzerata
v = realloc(v, 2 * n * sizeof(int)); // cambia dimensione
free(v);                            // restituisce la memoria: SEMPRE!
```

Errori classici:

- dimenticare `free` → **memory leak**
- usare la memoria dopo `free` → comportamento indefinito
- restituire l'indirizzo di una variabile **locale**: dopo il `return` non esiste più!
- `malloc(n)` invece di `malloc(n * sizeof(int))`

# Esempio
```c
char *copia(const char *s) {
    char *r = malloc(strlen(s) + 1);   // +1 per il '\0'
    strcpy(r, s);
    return r;                           // chi la riceve dovrà fare free
}
```

# Esercizio
`sequenza(n)` deve restituire un nuovo array di `n` interi con i valori 1, 2, …, n; `duplica(s)` deve restituire una copia della stringa allocata sullo heap. Correggi i bug.

# Codice
```c
#include <stdlib.h>
#include <string.h>

int *sequenza(int n) {
    int *v = malloc(n);
    for (int i = 0; i < n; i++) {
        v[i] = i + 1;
    }
    return v;
}

char *duplica(const char *s) {
    char copia[100];
    strcpy(copia, s);
    return copia;
}
```

# Test
```c
int *v = sequenza(1000);
eq_int("primo", v[0], 1);
eq_int("ultimo", v[999], 1000);
free(v);
char *d = duplica("drago");
eq_str("copia", d, "drago");
char *d2 = duplica("altro testo");
eq_str("copie indipendenti", d, "drago");
free(d);
free(d2);
```

# Suggerimenti
1. `malloc` vuole il numero di **byte**: `n * sizeof(int)`.
2. `copia` è una variabile locale: sparisce al `return`. Alloca la memoria con `malloc(strlen(s) + 1)`.

# Soluzione
```c
#include <stdlib.h>
#include <string.h>

int *sequenza(int n) {
    int *v = malloc(n * sizeof(int));
    for (int i = 0; i < n; i++) {
        v[i] = i + 1;
    }
    return v;
}

char *duplica(const char *s) {
    char *copia = malloc(strlen(s) + 1);
    strcpy(copia, s);
    return copia;
}
```
