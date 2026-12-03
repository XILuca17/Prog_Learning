---
title: "Indirizzi e puntatori"
type: code
xp: 25
---

# Spiegazione
Ogni variabile sta in memoria a un **indirizzo**. `&x` è l'indirizzo di x; un **puntatore** (`int *p`) è una variabile che contiene un indirizzo. `*p` è "la variabile puntata":

```c
int x = 5;
int *p = &x;   // p punta a x
*p = 9;        // ora x vale 9
```

# Esempio
```c
int vite = 3;
int *p = &vite;
*p -= 1;
printf("%d\n", vite);
```

# Esercizio
Crea `int oro = 10;` e un puntatore `p` a `oro`; **usando solo `p`** aggiungi 5 e poi raddoppia; infine stampa `oro` (deve stampare `30`).

# Codice
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Output atteso
```
30
```

# Suggerimenti
1. `int *p = &oro;`
2. `*p += 5;` cambia proprio `oro`.

# Soluzione
```c
#include <stdio.h>

int main(void) {
    int oro = 10;
    int *p = &oro;
    *p += 5;
    *p *= 2;
    printf("%d\n", oro);
    return 0;
}
```
