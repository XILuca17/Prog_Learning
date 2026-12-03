---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro conta l'inventario della nave.

# Esempio
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```c
#include <stdio.h>

// scrivi qui le funzioni

int main(void) {
    printf("inventario\n");
    return 0;
}
```

# Fase 1
Scrivi `int conta(const int v[], int n, int x)`: quante volte compare x.

# Test 1
```c
int v[] = {1, 3, 1, 1, 2};
eq_int("tre 1", conta(v, 5, 1), 3);
eq_int("nessun 9", conta(v, 5, 9), 0);
```

# Suggerimenti 1
1. Un contatore e un `for`.
2. Confronta `v[i] == x`.

# Fase 2
Scrivi `void inverti(int v[], int n)`: rovescia l'array sul posto.

# Test 2
```c
int v[] = {1, 2, 3, 4, 5};
inverti(v, 5);
eq_int("primo", v[0], 5);
eq_int("centro", v[2], 3);
eq_int("ultimo", v[4], 1);
```

# Suggerimenti 2
1. Scambia `v[i]` con `v[n - 1 - i]`.
2. Solo fino a metà: `i < n / 2`.

# Fase 3
Scrivi `int somma_righe_max(int m[][4], int righe)`: la somma più alta tra le righe.

# Test 3
```c
int m[3][4] = {{1, 1, 1, 1}, {5, 0, 0, 5}, {2, 2, 2, 2}};
eq_int("max", somma_righe_max(m, 3), 10);
```

# Suggerimenti 3
1. Per ogni riga calcola la somma.
2. Tieni la migliore; parti dalla prima riga.

# Suggerimenti
1. Un contatore e un `for`.
2. Confronta `v[i] == x`.

# Soluzione
```c
#include <stdio.h>

int conta(const int v[], int n, int x) {
    int c = 0;
    for (int i = 0; i < n; i++) if (v[i] == x) c++;
    return c;
}

void inverti(int v[], int n) {
    for (int i = 0; i < n / 2; i++) {
        int t = v[i];
        v[i] = v[n - 1 - i];
        v[n - 1 - i] = t;
    }
}

int somma_righe_max(int m[][4], int righe) {
    int best = 0;
    for (int r = 0; r < righe; r++) {
        int s = 0;
        for (int c = 0; c < 4; c++) s += m[r][c];
        if (r == 0 || s > best) best = s;
    }
    return best;
}

int main(void) {
    int v[] = {1, 2, 1};
    printf("%d\n", conta(v, 3, 1));
    return 0;
}
```
