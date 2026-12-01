---
title: Liste concatenate
type: code
xp: 35
---

# Spiegazione
Una **lista concatenata** è una catena di nodi allocati sullo heap: ognuno contiene un valore e il puntatore al successivo. L'ultimo punta a `NULL`.

```c
typedef struct Nodo {
    int valore;
    struct Nodo *next;    // dentro lo struct serve il nome completo
} Nodo;

Nodo *nuovo(int v, Nodo *next) {
    Nodo *n = malloc(sizeof *n);
    n->valore = v;
    n->next = next;
    return n;
}
```

Si scorre così:

```c
for (Nodo *p = testa; p != NULL; p = p->next) { ... }
```

Rispetto a un array: inserire in testa costa O(1), ma per raggiungere l'elemento i-esimo bisogna scorrere la catena.

# Esempio
```c
Nodo *lista = nuovo(1, nuovo(2, nuovo(3, NULL)));   // 1 -> 2 -> 3
```

# Esercizio
Usando lo struct `Nodo` già definito scrivi:

1. `Nodo *in_testa(Nodo *testa, int v)` → aggiunge in testa e restituisce la nuova testa
2. `int lunghezza(const Nodo *testa)`
3. `int somma_lista(const Nodo *testa)`
4. `void libera_lista(Nodo *testa)` → libera tutti i nodi (attenzione: salva `next` **prima** di fare `free`!)

# Codice
```c
#include <stdlib.h>

typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

// scrivi qui

```

# Test
```c
Nodo *l = NULL;
eq_int("vuota", lunghezza(l), 0);
l = in_testa(l, 3);
l = in_testa(l, 2);
l = in_testa(l, 1);
eq_int("testa", l->valore, 1);
eq_int("lunghezza", lunghezza(l), 3);
eq_int("somma", somma_lista(l), 6);
eq_int("ultimo", l->next->next->valore, 3);
check("fine lista", l->next->next->next == NULL, "l'ultimo nodo deve puntare a NULL");
libera_lista(l);
```

# Suggerimenti
1. `in_testa`: alloca un nodo, mettigli `next = testa` e restituiscilo.
2. Per contare: `for (const Nodo *p = testa; p; p = p->next) n++;`
3. Per liberare: `while (testa) { Nodo *dopo = testa->next; free(testa); testa = dopo; }`

# Soluzione
```c
#include <stdlib.h>

typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

Nodo *in_testa(Nodo *testa, int v) {
    Nodo *n = malloc(sizeof *n);
    n->valore = v;
    n->next = testa;
    return n;
}

int lunghezza(const Nodo *testa) {
    int n = 0;
    for (const Nodo *p = testa; p; p = p->next) n++;
    return n;
}

int somma_lista(const Nodo *testa) {
    int s = 0;
    for (const Nodo *p = testa; p; p = p->next) s += p->valore;
    return s;
}

void libera_lista(Nodo *testa) {
    while (testa) {
        Nodo *dopo = testa->next;
        free(testa);
        testa = dopo;
    }
}
```
