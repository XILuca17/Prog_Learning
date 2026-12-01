---
title: "Boss: la rubrica dinamica"
type: boss
xp: 130
---

# Spiegazione
Il Golem della Memoria custodisce una rubrica che deve crescere senza limiti. Per sconfiggerlo dovrai gestire la memoria a mano: **struct, puntatori, malloc/realloc/free e stringhe**.

# Esempio
```c
typedef struct { char *dati; int n; } Buffer;
```

# Esercizio
Una `Rubrica` contiene un array dinamico di `Contatto` (nome e telefono) che raddoppia di capacità quando è pieno.

# Codice
```c
#include <stdlib.h>
#include <string.h>

typedef struct {
    char nome[32];
    char telefono[16];
} Contatto;

typedef struct {
    Contatto *voci;
    int n;
    int capacita;
} Rubrica;

Rubrica *crea_rubrica(void) {
    return NULL;
}

int aggiungi(Rubrica *r, const char *nome, const char *telefono) {
    return 0;
}

const char *cerca(const Rubrica *r, const char *nome) {
    return NULL;
}

int rimuovi(Rubrica *r, const char *nome) {
    return 0;
}

void libera(Rubrica *r) {
}
```

# Fase 1
`crea_rubrica` alloca una rubrica vuota con capacità 2. `aggiungi` copia nome e telefono (in modo sicuro: troncandoli se troppo lunghi) e, se l'array è pieno, **raddoppia** la capacità con `realloc`; restituisce il numero di contatti.

# Test 1
```c
Rubrica *r = crea_rubrica();
eq_int("vuota", r->n, 0);
eq_int("capacità iniziale", r->capacita, 2);
aggiungi(r, "Ada", "111");
aggiungi(r, "Bob", "222");
eq_int("terzo contatto", aggiungi(r, "Cid", "333"), 3);
eq_int("capacità raddoppiata", r->capacita, 4);
eq_str("copiato", r->voci[2].nome, "Cid");
aggiungi(r, "Nome lunghissimo che non entra nel campo", "4");
eq_int("troncato", (int)strlen(r->voci[3].nome), 31);
```

# Fase 2
`cerca` restituisce il telefono del contatto con quel nome (o `NULL`); `rimuovi` elimina il contatto spostando indietro quelli successivi e restituisce 1 se l'ha trovato, 0 altrimenti.

# Test 2
```c
Rubrica *r = crea_rubrica();
aggiungi(r, "Ada", "111");
aggiungi(r, "Bob", "222");
aggiungi(r, "Cid", "333");
eq_str("cerca", cerca(r, "Bob"), "222");
check("non trovato", cerca(r, "Zed") == NULL, "un nome inesistente deve dare NULL");
eq_int("rimuovi", rimuovi(r, "Bob"), 1);
eq_int("ne restano 2", r->n, 2);
eq_str("ordine mantenuto", r->voci[1].nome, "Cid");
eq_int("rimuovi inesistente", rimuovi(r, "Bob"), 0);
```

# Fase 3
`libera` restituisce tutta la memoria (l'array e la rubrica). Inoltre la rubrica deve reggere molti inserimenti: con 1000 contatti la capacità deve essere la potenza di 2 giusta.

# Test 3
```c
Rubrica *r = crea_rubrica();
char nome[32];
for (int i = 0; i < 1000; i++) {
    snprintf(nome, sizeof nome, "contatto%d", i);
    aggiungi(r, nome, "000");
}
eq_int("mille contatti", r->n, 1000);
eq_int("capacità 1024", r->capacita, 1024);
eq_str("ultimo", cerca(r, "contatto999"), "000");
libera(r);
check("liberata", 1, "");
```

# Suggerimenti
1. In `crea_rubrica`: `Rubrica *r = malloc(sizeof *r); r->voci = malloc(2 * sizeof(Contatto)); r->n = 0; r->capacita = 2;`. Per copiare in modo sicuro usa `snprintf(r->voci[i].nome, sizeof r->voci[i].nome, "%s", nome)`.
2. Prima di aggiungere: `if (r->n == r->capacita) { r->capacita *= 2; r->voci = realloc(r->voci, r->capacita * sizeof(Contatto)); }`. In `cerca` confronta con `strcmp(...) == 0`.
3. In `rimuovi` usa un ciclo che copia `r->voci[j] = r->voci[j + 1]` (oppure `memmove`); in `libera` chiama `free(r->voci)` e poi `free(r)`.

# Soluzione
```c
#include <stdlib.h>
#include <string.h>
#include <stdio.h>

typedef struct {
    char nome[32];
    char telefono[16];
} Contatto;

typedef struct {
    Contatto *voci;
    int n;
    int capacita;
} Rubrica;

Rubrica *crea_rubrica(void) {
    Rubrica *r = malloc(sizeof *r);
    r->capacita = 2;
    r->n = 0;
    r->voci = malloc(r->capacita * sizeof(Contatto));
    return r;
}

int aggiungi(Rubrica *r, const char *nome, const char *telefono) {
    if (r->n == r->capacita) {
        r->capacita *= 2;
        r->voci = realloc(r->voci, r->capacita * sizeof(Contatto));
    }
    snprintf(r->voci[r->n].nome, sizeof r->voci[r->n].nome, "%s", nome);
    snprintf(r->voci[r->n].telefono, sizeof r->voci[r->n].telefono, "%s", telefono);
    r->n++;
    return r->n;
}

const char *cerca(const Rubrica *r, const char *nome) {
    for (int i = 0; i < r->n; i++) {
        if (strcmp(r->voci[i].nome, nome) == 0) return r->voci[i].telefono;
    }
    return NULL;
}

int rimuovi(Rubrica *r, const char *nome) {
    for (int i = 0; i < r->n; i++) {
        if (strcmp(r->voci[i].nome, nome) == 0) {
            for (int j = i; j < r->n - 1; j++) r->voci[j] = r->voci[j + 1];
            r->n--;
            return 1;
        }
    }
    return 0;
}

void libera(Rubrica *r) {
    free(r->voci);
    free(r);
}
```
