---
title: Gestire gli errori in C
type: bug
xp: 35
---

# Spiegazione
C non ha eccezioni. Gli errori si segnalano con il **valore di ritorno**:

- funzioni che restituiscono un `int`: 0 = successo, valore diverso = codice d'errore (o -1)
- funzioni che restituiscono un puntatore: `NULL` = errore
- il risultato vero si restituisce tramite un **parametro puntatore** (`int *out`)
- `errno` (in `<errno.h>`) contiene il motivo dell'ultimo errore delle funzioni di sistema

```c
int dividi(int a, int b, int *out) {
    if (b == 0) return -1;      // errore
    *out = a / b;
    return 0;                   // ok
}
if (dividi(10, 0, &r) != 0) { /* gestisci */ }
```

Per convertire stringhe in numeri in modo sicuro si usa `strtol`, che indica dove si è fermata la lettura: `atoi` invece non segnala errori.

# Esempio
```c
char *fine;
long v = strtol("42abc", &fine, 10);   // v = 42, fine punta a "abc"
```

# Esercizio
`leggi_numero(s, out)` deve restituire 0 e mettere il numero in `*out` solo se **tutta** la stringa è un intero valido (non vuota); altrimenti -1. `media(v, n, out)` deve restituire -1 se `n` è 0. Correggi i bug.

# Codice
```c
#include <stdlib.h>

int leggi_numero(const char *s, long *out) {
    *out = atoi(s);
    return 0;
}

int media(const int *v, int n, double *out) {
    int s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    *out = s / n;
    return 0;
}
```

# Test
```c
long x = 0;
eq_int("valido", leggi_numero("123", &x), 0);
eq_int("letto", x, 123);
eq_int("negativo", leggi_numero("-7", &x), 0);
eq_int("letto negativo", x, -7);
eq_int("lettere in fondo", leggi_numero("12abc", &x), -1);
eq_int("vuota", leggi_numero("", &x), -1);
eq_int("solo lettere", leggi_numero("ciao", &x), -1);
double m = 0;
int v[] = {1, 2};
eq_int("media ok", media(v, 2, &m), 0);
eq_double("media decimale", m, 1.5);
eq_int("media vuota", media(v, 0, &m), -1);
```

# Suggerimenti
1. Usa `char *fine; long r = strtol(s, &fine, 10);`: è valido se `fine != s` (ha letto qualcosa) e `*fine == '\0'` (è arrivato in fondo).
2. In `media` controlla `n == 0` prima di dividere, e dividi in `double`: `(double)s / n`.

# Soluzione
```c
#include <stdlib.h>

int leggi_numero(const char *s, long *out) {
    char *fine;
    long r = strtol(s, &fine, 10);
    if (fine == s || *fine != '\0') return -1;
    *out = r;
    return 0;
}

int media(const int *v, int n, double *out) {
    if (n == 0) return -1;
    int s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    *out = (double)s / n;
    return 0;
}
```
