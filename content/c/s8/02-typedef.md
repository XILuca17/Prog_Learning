---
title: "Nomi più corti: typedef"
type: code
xp: 25
---

# Spiegazione
`typedef` dà un nome nuovo a un tipo, così non serve scrivere `struct` ogni volta:

```c
typedef struct {
    double re, im;
} Complesso;

Complesso z = {1.0, 2.0};
```

Si può anche restituire una struct da una funzione.

# Esempio
```c
typedef struct {
    int b, h;
} Rett;

Rett r = {.b = 3, .h = 4};
```

# Esercizio
Definisci con `typedef` il tipo `Vettore` (campi `double x, y`) e scrivi `Vettore somma(Vettore a, Vettore b)` e `double lunghezza(Vettore v)` (usa `sqrt`).

# Codice
```c
#include <math.h>
#include <stdio.h>

// scrivi qui il tipo Vettore e le funzioni

int main(void) {
    printf("vettori\n");
    return 0;
}
```

# Test
```c
Vettore a = {1, 2}, b = {2, 2};
Vettore s = somma(a, b);
eq_double("x", s.x, 3);
eq_double("y", s.y, 4);
eq_double("lunghezza", lunghezza(s), 5);
```

# Suggerimenti
1. `typedef struct { double x, y; } Vettore;`
2. `sqrt(v.x * v.x + v.y * v.y)`

# Soluzione
```c
#include <math.h>
#include <stdio.h>

typedef struct {
    double x, y;
} Vettore;

Vettore somma(Vettore a, Vettore b) {
    Vettore r = {a.x + b.x, a.y + b.y};
    return r;
}

double lunghezza(Vettore v) {
    return sqrt(v.x * v.x + v.y * v.y);
}

int main(void) {
    Vettore v = {3, 4};
    printf("%.1f\n", lunghezza(v));
    return 0;
}
```
