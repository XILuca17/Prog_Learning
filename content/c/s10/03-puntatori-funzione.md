---
title: "Puntatori a funzione"
type: code
xp: 25
---

# Spiegazione
Anche le funzioni hanno un indirizzo: un **puntatore a funzione** permette di passarle ad altre funzioni. La sintassi è un po' strana:

```c
int doppio(int x) { return x * 2; }

int (*f)(int) = doppio;   // f punta a una funzione int → int
f(5);                     // 10

void applica(int v[], int n, int (*f)(int)) {
    for (int i = 0; i < n; i++) v[i] = f(v[i]);
}
```

# Esempio
```c
int quadrato(int x) { return x * x; }

int (*op)(int) = quadrato;
printf("%d\n", op(9));
```

# Esercizio
Scrivi `int conta_se(const int v[], int n, int (*prova)(int))`: quanti elementi rendono vera la funzione `prova`.

# Codice
```c
#include <stdio.h>

int pari(int x) {
    return x % 2 == 0;
}

int conta_se(const int v[], int n, int (*prova)(int)) {
    // scrivi qui
    return -1;
}

int main(void) {
    int v[] = {1, 2, 4};
    printf("%d\n", conta_se(v, 3, pari));
    return 0;
}
```

# Test
```c
int v[] = {1, 2, 3, 4, 6};
eq_int("pari", conta_se(v, 5, pari), 3);
eq_int("nessuno", conta_se(v, 0, pari), 0);
```

# Suggerimenti
1. Il parametro: `int (*prova)(int)`.
2. Si chiama come una funzione normale: `prova(v[i])`.

# Soluzione
```c
#include <stdio.h>

int conta_se(const int v[], int n, int (*prova)(int)) {
    int c = 0;
    for (int i = 0; i < n; i++) {
        if (prova(v[i])) c++;
    }
    return c;
}

int pari(int x) {
    return x % 2 == 0;
}

int main(void) {
    int v[] = {1, 2, 4};
    printf("%d\n", conta_se(v, 3, pari));
    return 0;
}
```
