---
title: Tabelle hash
type: code
xp: 40
---

# Spiegazione
Una **tabella hash** trova un valore partendo da una chiave in tempo (quasi) costante:

1. una **funzione hash** trasforma la chiave (es. una stringa) in un numero
2. il numero modulo la dimensione indica il **secchio** (bucket) dove cercare
3. chiavi diverse possono finire nello stesso secchio (**collisione**): ogni secchio è una piccola lista

Una funzione hash classica per le stringhe è **djb2**:

```c
unsigned long hash(const char *s) {
    unsigned long h = 5381;
    for (; *s; s++) h = h * 33 + (unsigned char)*s;
    return h;
}
```

Così funzionano i dizionari di Python, gli oggetti di JS e le `map` di Go.

# Esempio
```c
#define NB 16
typedef struct Voce { char chiave[32]; int valore; struct Voce *next; } Voce;
Voce *secchi[NB];
```

# Esercizio
Con le strutture date, scrivi:

1. `void metti(Tabella *t, const char *k, int v)` → se la chiave esiste aggiorna il valore, altrimenti aggiunge una voce in testa al secchio `hash(k) % NB` e incrementa `t->n`
2. `int prendi(const Tabella *t, const char *k, int *out)` → 1 e il valore in `*out` se c'è, altrimenti 0

# Codice
```c
#include <stdlib.h>
#include <string.h>
#include <stdio.h>

#define NB 8

typedef struct Voce {
    char chiave[32];
    int valore;
    struct Voce *next;
} Voce;

typedef struct {
    Voce *secchi[NB];
    int n;
} Tabella;

unsigned long hash(const char *s) {
    unsigned long h = 5381;
    for (; *s; s++) h = h * 33 + (unsigned char)*s;
    return h;
}

// scrivi qui

```

# Test
```c
Tabella t = {{0}, 0};
metti(&t, "spada", 10);
metti(&t, "scudo", 5);
metti(&t, "spada", 12);
eq_int("due chiavi", t.n, 2);
int v = 0;
check("trovata", prendi(&t, "spada", &v), "la chiave spada esiste");
eq_int("valore aggiornato", v, 12);
check("mancante", !prendi(&t, "arco", &v), "arco non c'è");
char k[32];
for (int i = 0; i < 100; i++) { snprintf(k, sizeof k, "oggetto%d", i); metti(&t, k, i); }
eq_int("tante chiavi", t.n, 102);
prendi(&t, "oggetto77", &v);
eq_int("collisioni gestite", v, 77);
```

# Suggerimenti
1. Calcola il secchio con `size_t b = hash(k) % NB;` e scorri la lista `t->secchi[b]` cercando `strcmp(p->chiave, k) == 0`.
2. Se non la trovi: alloca una `Voce`, copia la chiave con `snprintf`, metti `next = t->secchi[b]` e `t->secchi[b] = nuova`.

# Soluzione
```c
#include <stdlib.h>
#include <string.h>
#include <stdio.h>

#define NB 8

typedef struct Voce {
    char chiave[32];
    int valore;
    struct Voce *next;
} Voce;

typedef struct {
    Voce *secchi[NB];
    int n;
} Tabella;

unsigned long hash(const char *s) {
    unsigned long h = 5381;
    for (; *s; s++) h = h * 33 + (unsigned char)*s;
    return h;
}

void metti(Tabella *t, const char *k, int v) {
    size_t b = hash(k) % NB;
    for (Voce *p = t->secchi[b]; p; p = p->next) {
        if (strcmp(p->chiave, k) == 0) {
            p->valore = v;
            return;
        }
    }
    Voce *nuova = malloc(sizeof *nuova);
    snprintf(nuova->chiave, sizeof nuova->chiave, "%s", k);
    nuova->valore = v;
    nuova->next = t->secchi[b];
    t->secchi[b] = nuova;
    t->n++;
}

int prendi(const Tabella *t, const char *k, int *out) {
    size_t b = hash(k) % NB;
    for (Voce *p = t->secchi[b]; p; p = p->next) {
        if (strcmp(p->chiave, k) == 0) {
            *out = p->valore;
            return 1;
        }
    }
    return 0;
}
```
