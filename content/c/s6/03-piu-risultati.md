---
title: "Più risultati con i puntatori"
type: code
xp: 25
---

# Spiegazione
Una funzione C restituisce un solo valore. Per "restituirne" di più si passano dei puntatori in cui scrivere i risultati (*parametri di uscita*):

```c
void divmod(int a, int b, int *q, int *r) {
    *q = a / b;
    *r = a % b;
}
int q, r;
divmod(17, 5, &q, &r);
```

# Esempio
```c
void dimezza(int n, int *meta, int *avanzo) {
    *meta = n / 2;
    *avanzo = n % 2;
}
```

# Esercizio
Scrivi `void min_max(const int v[], int n, int *min, int *max)`.

# Codice
```c
#include <stdio.h>

void min_max(const int v[], int n, int *min, int *max) {
    // scrivi qui
}

int main(void) {
    int v[] = {3, 9, 1};
    int lo, hi;
    min_max(v, 3, &lo, &hi);
    printf("%d %d\n", lo, hi);
    return 0;
}
```

# Test
```c
int v[] = {3, 9, 1, 7};
int lo = 0, hi = 0;
min_max(v, 4, &lo, &hi);
eq_int("minimo", lo, 1);
eq_int("massimo", hi, 9);
```

# Suggerimenti
1. Parti da `*min = *max = v[0];`
2. Confronta con `*min` e `*max` nel ciclo.

# Soluzione
```c
#include <stdio.h>

void min_max(const int v[], int n, int *min, int *max) {
    *min = *max = v[0];
    for (int i = 1; i < n; i++) {
        if (v[i] < *min) *min = v[i];
        if (v[i] > *max) *max = v[i];
    }
}

int main(void) {
    int v[] = {3, 9, 1};
    int lo, hi;
    min_max(v, 3, &lo, &hi);
    printf("%d %d\n", lo, hi);
    return 0;
}
```
