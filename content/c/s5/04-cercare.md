---
title: "Cercare e modificare"
type: code
xp: 25
---

# Spiegazione
Una funzione può **modificare** l'array che riceve:

```c
void raddoppia(int v[], int n) {
    for (int i = 0; i < n; i++) v[i] *= 2;
}
```

# Esempio
```c
int v[] = {1, 2, 3};
for (int i = 0; i < 3; i++) v[i] *= 10;
printf("%d\n", v[2]);
```

# Esercizio
Scrivi `int indice_massimo(const int v[], int n)` (la posizione del valore più grande, la prima a parità) e `void limita(int v[], int n, int max)` che abbassa a `max` i valori più grandi.

# Codice
```c
#include <stdio.h>

int indice_massimo(const int v[], int n) {
    // scrivi qui
    return -1;
}

void limita(int v[], int n, int max) {
    // scrivi qui
}

int main(void) {
    int v[] = {3, 9, 4};
    printf("%d\n", indice_massimo(v, 3));
    return 0;
}
```

# Test
```c
int v[] = {3, 9, 4, 9};
eq_int("indice", indice_massimo(v, 4), 1);
limita(v, 4, 5);
eq_int("v[1]", v[1], 5);
eq_int("v[2]", v[2], 4);
eq_int("v[3]", v[3], 5);
```

# Suggerimenti
1. In `indice_massimo` tieni l'indice, non il valore.
2. `limita` cambia direttamente `v[i]`.

# Soluzione
```c
#include <stdio.h>

int indice_massimo(const int v[], int n) {
    int im = 0;
    for (int i = 1; i < n; i++) {
        if (v[i] > v[im]) im = i;
    }
    return im;
}

void limita(int v[], int n, int max) {
    for (int i = 0; i < n; i++) {
        if (v[i] > max) v[i] = max;
    }
}

int main(void) {
    int v[] = {3, 9, 4};
    printf("%d\n", indice_massimo(v, 3));
    return 0;
}
```
