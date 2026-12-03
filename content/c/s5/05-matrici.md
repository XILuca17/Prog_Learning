---
title: "Matrici"
type: code
xp: 25
---

# Spiegazione
Un array di array è una **matrice**: `int m[righe][colonne]`.

```c
int m[2][3] = {
    {1, 2, 3},
    {4, 5, 6},
};
m[1][2]   // 6 (riga 1, colonna 2)
```

Passandola a una funzione, il numero di colonne va scritto: `int f(int m[][3], int righe)`.

# Esempio
```c
int g[2][2] = {{1, 2}, {3, 4}};
printf("%d\n", g[0][1] + g[1][0]);
```

# Esercizio
Scrivi `int traccia(int m[3][3])`: la somma della diagonale principale (`m[0][0] + m[1][1] + m[2][2]`), con un ciclo.

# Codice
```c
#include <stdio.h>

int traccia(int m[3][3]) {
    // scrivi qui
    return -1;
}

int main(void) {
    int m[3][3] = {{1, 0, 0}, {0, 2, 0}, {0, 0, 3}};
    printf("%d\n", traccia(m));
    return 0;
}
```

# Test
```c
int m[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
eq_int("traccia", traccia(m), 15);
int z[3][3] = {{0}};
eq_int("zeri", traccia(z), 0);
```

# Suggerimenti
1. Sulla diagonale riga e colonna coincidono.
2. `s += m[i][i];`

# Soluzione
```c
#include <stdio.h>

int traccia(int m[3][3]) {
    int s = 0;
    for (int i = 0; i < 3; i++) s += m[i][i];
    return s;
}

int main(void) {
    int m[3][3] = {{1, 0, 0}, {0, 2, 0}, {0, 0, 3}};
    printf("%d\n", traccia(m));
    return 0;
}
```
