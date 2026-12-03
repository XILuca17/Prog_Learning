---
title: "Array"
type: code
xp: 25
---

# Spiegazione
Un **array** è una fila di valori dello stesso tipo, con una lunghezza fissa. Gli indici partono da 0:

```c
int voti[4] = {7, 9, 6, 8};
voti[0]          // 7
voti[3] = 10;    // cambia l'ultimo
```

C **non controlla** gli indici: leggere `voti[4]` è un errore grave (fuori dall'array).

# Esempio
```c
int n[3] = {4, 8, 15};
printf("%d\n", n[1] + n[2]);
```

# Esercizio
Completa `int somma3(void)`: crea l'array `int v[3] = {5, 10, 20};`, raddoppia il secondo elemento e restituisci la somma dei tre.

# Codice
```c
#include <stdio.h>

int somma3(void) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", somma3());
    return 0;
}
```

# Test
```c
eq_int("somma", somma3(), 45);
```

# Suggerimenti
1. Il secondo elemento è `v[1]`.
2. 5 + 20 + 20 = 45.

# Soluzione
```c
#include <stdio.h>

int somma3(void) {
    int v[3] = {5, 10, 20};
    v[1] *= 2;
    return v[0] + v[1] + v[2];
}

int main(void) {
    printf("%d\n", somma3());
    return 0;
}
```
