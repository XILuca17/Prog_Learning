---
title: Puntatori e array
type: predict
xp: 30
---

# Spiegazione
In C un array e un puntatore sono strettamente legati: il nome di un array "decade" nel puntatore al suo primo elemento.

```c
int v[4] = {10, 20, 30, 40};
int *p = v;           // p punta a v[0]
*(p + 2)              // è v[2] = 30   (aritmetica dei puntatori)
p[2]                  // la stessa cosa!
p++;                  // ora punta a v[1]
```

Sommare 1 a un puntatore lo sposta di **un elemento** (non di un byte): il compilatore conosce la dimensione del tipo. `sizeof(v)` dà la dimensione dell'array in byte (16 con 4 interi da 4 byte); su un puntatore dà la dimensione del puntatore.

# Esempio
```c
int somma(const int *inizio, const int *fine) {
    int s = 0;
    for (const int *p = inizio; p < fine; p++) s += *p;
    return s;
}
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```c
#include <stdio.h>

int main(void) {
    int v[5] = {2, 4, 6, 8, 10};
    int *p = v;
    printf("%d %d\n", *p, *(p + 3));
    p += 2;
    printf("%d %d\n", *p, p[1]);
    *p = 60;
    printf("%d\n", v[2]);
    int *q = &v[4];
    printf("%d\n", (int)(q - p));
    printf("%d\n", (int)(sizeof(v) / sizeof(v[0])));
    return 0;
}
```

# Suggerimenti
1. `*(p + 3)` è l'elemento in posizione 3.
2. Dopo `p += 2`, `p` punta a `v[2]` e `p[1]` è `v[3]`.
3. Sottraendo due puntatori si ottiene il numero di elementi tra loro; `sizeof(v) / sizeof(v[0])` è il numero di elementi dell'array.

# Soluzione
```
2 8
6 8
60
2
5
```
