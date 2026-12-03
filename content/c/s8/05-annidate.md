---
title: "Struct dentro struct"
type: code
xp: 25
---

# Spiegazione
Un campo può essere a sua volta una struct:

```c
typedef struct { int x, y; } Punto;
typedef struct {
    Punto alto_sx;
    int lato;
} Quadrato;

Quadrato q = {{0, 0}, 5};
q.alto_sx.x   // 0
```

# Esempio
```c
typedef struct { int g, m, a; } Data;
typedef struct {
    const char *titolo;
    Data uscita;
} Gioco;
```

# Esercizio
Con i tipi `Punto` e `Rettangolo` (angolo in basso a sinistra `min` e in alto a destra `max`), scrivi `int contiene(const Rettangolo *r, Punto p)`: 1 se il punto è dentro o sul bordo.

# Codice
```c
#include <stdio.h>

typedef struct {
    int x, y;
} Punto;

typedef struct {
    Punto min, max;
} Rettangolo;

int contiene(const Rettangolo *r, Punto p) {
    // scrivi qui
    return -1;
}

int main(void) {
    Rettangolo r = {{0, 0}, {10, 5}};
    Punto p = {3, 3};
    printf("%d\n", contiene(&r, p));
    return 0;
}
```

# Test
```c
Rettangolo r = {{0, 0}, {10, 5}};
Punto dentro = {3, 3}, bordo = {10, 0}, fuori = {11, 2}, sotto = {5, -1};
eq_int("dentro", contiene(&r, dentro), 1);
eq_int("bordo", contiene(&r, bordo), 1);
eq_int("fuori", contiene(&r, fuori), 0);
eq_int("sotto", contiene(&r, sotto), 0);
```

# Suggerimenti
1. `r->min.x` è la x dell'angolo minimo.
2. Quattro confronti uniti da `&&`.

# Soluzione
```c
#include <stdio.h>

typedef struct {
    int x, y;
} Punto;

typedef struct {
    Punto min, max;
} Rettangolo;

int contiene(const Rettangolo *r, Punto p) {
    return p.x >= r->min.x && p.x <= r->max.x && p.y >= r->min.y && p.y <= r->max.y;
}

int main(void) {
    Rettangolo r = {{0, 0}, {10, 5}};
    Punto p = {3, 3};
    printf("%d\n", contiene(&r, p));
    return 0;
}
```
