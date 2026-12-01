---
title: Funzioni variadiche e union
type: predict
xp: 35
---

# Spiegazione
**Funzioni variadiche.** `printf` accetta un numero variabile di argomenti. Anche tu puoi farlo con `<stdarg.h>`:

```c
#include <stdarg.h>
int somma(int quanti, ...) {
    va_list ap;
    va_start(ap, quanti);
    int s = 0;
    for (int i = 0; i < quanti; i++) s += va_arg(ap, int);
    va_end(ap);
    return s;
}
somma(3, 10, 20, 30);   // 60
```

La funzione non sa quanti argomenti ci sono: glielo devi dire tu (con un numero o un valore "sentinella").

**Union.** Una `union` è come uno struct, ma tutti i campi **condividono la stessa memoria**: se ne usa uno alla volta. Spesso si accompagna con un enum che dice quale campo è valido ("tagged union").

```c
typedef struct {
    enum { INTERO, DECIMALE } tipo;
    union { int i; double d; } val;
} Numero;
```

# Esempio
```c
Numero n = { .tipo = DECIMALE, .val.d = 3.5 };
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```c
#include <stdio.h>
#include <stdarg.h>

int massimo(int quanti, ...) {
    va_list ap;
    va_start(ap, quanti);
    int m = va_arg(ap, int);
    for (int i = 1; i < quanti; i++) {
        int x = va_arg(ap, int);
        if (x > m) m = x;
    }
    va_end(ap);
    return m;
}

typedef struct {
    enum { INTERO, TESTO } tipo;
    union { int i; const char *s; } val;
} Valore;

void stampa(Valore v) {
    if (v.tipo == INTERO) printf("int:%d\n", v.val.i);
    else printf("str:%s\n", v.val.s);
}

int main(void) {
    printf("%d\n", massimo(4, 7, 42, 3, 19));
    printf("%d\n", massimo(1, -5));
    Valore a = { .tipo = INTERO, .val.i = 8 };
    Valore b = { .tipo = TESTO, .val.s = "pixel" };
    stampa(a);
    stampa(b);
    union { unsigned char byte[4]; unsigned int u; } x;
    x.u = 0;
    x.byte[0] = 1;
    printf("%u\n", x.u);
    printf("%d\n", (int)sizeof(x));
    return 0;
}
```

# Suggerimenti
1. `massimo` prende il più grande fra gli argomenti dopo il primo.
2. `stampa` guarda il tipo per sapere quale campo leggere.
3. La union `x` è grande 4 byte: il byte 0 è il meno significativo su WebAssembly (little-endian), quindi `u` vale 1.

# Soluzione
```
42
-5
int:8
str:pixel
1
4
```
