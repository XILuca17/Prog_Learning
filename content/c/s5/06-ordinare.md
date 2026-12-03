---
title: "Ordinare a mano"
type: code
xp: 25
---

# Spiegazione
Il **bubble sort** è il modo più semplice di ordinare: confronta ogni coppia di vicini e li scambia se sono nell'ordine sbagliato; ripetendo, i valori grandi "salgono" in fondo.

```c
int tmp = v[j];
v[j] = v[j + 1];
v[j + 1] = tmp;     // scambio
```

# Esempio
```c
int a = 5, b = 2;
int tmp = a;
a = b;
b = tmp;
printf("%d %d\n", a, b);
```

# Esercizio
Scrivi `void ordina(int v[], int n)` con il bubble sort (crescente).

# Codice
```c
#include <stdio.h>

void ordina(int v[], int n) {
    // scrivi qui
}

int main(void) {
    int v[] = {3, 1, 2};
    ordina(v, 3);
    printf("%d %d %d\n", v[0], v[1], v[2]);
    return 0;
}
```

# Test
```c
int v[] = {5, 2, 9, 1, 5, 6};
ordina(v, 6);
int ok = 1;
for (int i = 0; i < 5; i++) if (v[i] > v[i + 1]) ok = 0;
check("ordinato", ok, "l'array non è in ordine crescente");
eq_int("primo", v[0], 1);
eq_int("ultimo", v[5], 9);
```

# Suggerimenti
1. Due cicli annidati.
2. Scambia quando `v[j] > v[j + 1]`.

# Soluzione
```c
#include <stdio.h>

void ordina(int v[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (v[j] > v[j + 1]) {
                int tmp = v[j];
                v[j] = v[j + 1];
                v[j + 1] = tmp;
            }
        }
    }
}

int main(void) {
    int v[] = {3, 1, 2};
    ordina(v, 3);
    printf("%d %d %d\n", v[0], v[1], v[2]);
    return 0;
}
```
