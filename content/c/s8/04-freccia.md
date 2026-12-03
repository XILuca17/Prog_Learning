---
title: "Puntatori a struct: ->"
type: code
xp: 25
---

# Spiegazione
Per modificare una struct in una funzione si passa il suo indirizzo. Con un puntatore, i campi si raggiungono con la **freccia** `->` (che è lo stesso di `(*p).campo`):

```c
void cura(Eroe *e, int n) {
    e->vita += n;
}
cura(&ada, 20);
```

# Esempio
```c
typedef struct {
    int n;
} Contatore;

void incrementa(Contatore *c) {
    c->n++;
}
```

# Esercizio
Dato il tipo `Eroe`, scrivi `void colpito(Eroe *e, int danno)` (vita minima 0) e `int vivo(const Eroe *e)`.

# Codice
```c
#include <stdio.h>

typedef struct {
    char nome[20];
    int vita;
} Eroe;

void colpito(Eroe *e, int danno) {
    // scrivi qui
}

int vivo(const Eroe *e) {
    // scrivi qui
    return -1;
}

int main(void) {
    Eroe a = {"Ada", 100};
    colpito(&a, 30);
    printf("%d\n", a.vita);
    return 0;
}
```

# Test
```c
Eroe a = {"Ada", 100};
colpito(&a, 30);
eq_int("colpo", a.vita, 70);
check("vivo", vivo(&a), "con 70 PV è vivo");
colpito(&a, 500);
eq_int("minimo 0", a.vita, 0);
check("sconfitto", !vivo(&a), "con 0 PV non è vivo");
```

# Suggerimenti
1. `e->vita -= danno;`
2. Poi controlla se è sceso sotto zero.

# Soluzione
```c
#include <stdio.h>

typedef struct {
    char nome[20];
    int vita;
} Eroe;

void colpito(Eroe *e, int danno) {
    e->vita -= danno;
    if (e->vita < 0) e->vita = 0;
}

int vivo(const Eroe *e) {
    return e->vita > 0;
}

int main(void) {
    Eroe a = {"Ada", 100};
    colpito(&a, 30);
    printf("%d\n", a.vita);
    return 0;
}
```
