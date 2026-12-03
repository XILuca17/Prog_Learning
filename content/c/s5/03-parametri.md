---
title: "Passare un array a una funzione"
type: code
xp: 25
---

# Spiegazione
Quando passi un array a una funzione, lei **non sa** quanto è lungo: bisogna passare anche la lunghezza. In compenso la funzione lavora sull'array **originale** (non su una copia).

```c
int somma(const int v[], int n) {
    int s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    return s;
}
```

`const` promette che la funzione non lo modifica.

# Esempio
```c
void azzera(int v[], int n) {
    for (int i = 0; i < n; i++) v[i] = 0;
}
```

# Esercizio
Scrivi `double media(const int v[], int n)` (n > 0).

# Codice
```c
#include <stdio.h>

double media(const int v[], int n) {
    // scrivi qui
    return 0;
}

int main(void) {
    int v[] = {6, 7};
    printf("%.1f\n", media(v, 2));
    return 0;
}
```

# Test
```c
int a[] = {6, 7, 8, 10};
eq_double("4 voti", media(a, 4), 7.75);
int b[] = {5};
eq_double("uno", media(b, 1), 5.0);
```

# Suggerimenti
1. Somma con un `for`, poi dividi.
2. Il cast: `(double)s / n`.

# Soluzione
```c
#include <stdio.h>

double media(const int v[], int n) {
    int s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    return (double)s / n;
}

int main(void) {
    int v[] = {6, 7};
    printf("%.1f\n", media(v, 2));
    return 0;
}
```
