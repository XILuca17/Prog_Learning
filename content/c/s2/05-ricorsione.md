---
title: Ricorsione
type: order
xp: 30
---

# Spiegazione
Anche in C una funzione può chiamare sé stessa. Ogni chiamata ha le sue variabili locali sullo stack: una ricorsione troppo profonda (o infinita) esaurisce lo stack e il programma va in crash.

```c
int potenza(int base, int esp) {
    if (esp == 0) return 1;                 // caso base
    return base * potenza(base, esp - 1);   // passo ricorsivo
}
```

Un classico è la **ricerca binaria** su un array ordinato: si guarda l'elemento centrale e si continua solo nella metà giusta, dimezzando il problema a ogni passo (complessità logaritmica).

# Esempio
```c
void stampa_al_contrario(const char *s) {
    if (*s == '\0') return;
    stampa_al_contrario(s + 1);
    putchar(*s);
}
```

# Esercizio
Riordina le righe della ricerca binaria ricorsiva `cerca(v, sx, dx, x)`: restituisce la posizione di `x` nell'array ordinato tra gli indici `sx` e `dx` compresi, oppure -1.

# Codice
```c
int cerca(const int *v, int sx, int dx, int x) {
    if (sx > dx) return -1;
    int m = sx + (dx - sx) / 2;
    if (v[m] == x) return m;
    if (v[m] < x) return cerca(v, m + 1, dx, x);
    return cerca(v, sx, m - 1, x);
}
```

# Test
```c
int v[] = {1, 3, 5, 7, 9, 11, 13};
eq_int("trova 7", cerca(v, 0, 6, 7), 3);
eq_int("trova il primo", cerca(v, 0, 6, 1), 0);
eq_int("trova l'ultimo", cerca(v, 0, 6, 13), 6);
eq_int("non c'è", cerca(v, 0, 6, 8), -1);
```

# Suggerimenti
1. Il caso base (intervallo vuoto) viene subito dopo la firma.
2. Poi si calcola il centro e si controlla se è l'elemento cercato.
3. Infine le due chiamate ricorsive: a destra se il centro è più piccolo, altrimenti a sinistra.

# Soluzione
```c
int cerca(const int *v, int sx, int dx, int x) {
    if (sx > dx) return -1;
    int m = sx + (dx - sx) / 2;
    if (v[m] == x) return m;
    if (v[m] < x) return cerca(v, m + 1, dx, x);
    return cerca(v, sx, m - 1, x);
}
```
