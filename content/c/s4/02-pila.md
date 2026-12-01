---
title: Pila e coda
type: fill
xp: 35
---

# Spiegazione
Due strutture dati fondamentali:

- **pila** (stack, LIFO): l'ultimo inserito è il primo a uscire. Operazioni `push` e `pop`.
- **coda** (queue, FIFO): il primo inserito è il primo a uscire. Operazioni `enqueue` e `dequeue`.

Una pila si realizza bene con un array e un indice della cima. Una coda con un array **circolare**: due indici (`inizio` e `fine`) che, arrivati in fondo, ripartono da 0 grazie al resto della divisione `%`.

```c
c->fine = (c->fine + 1) % CAPACITA;
```

# Esempio
```c
typedef struct { int dati[100]; int cima; } Pila;
void push(Pila *p, int x) { p->dati[p->cima++] = x; }
int pop(Pila *p) { return p->dati[--p->cima]; }
```

# Esercizio
Completa la coda circolare di capacità 4. `accoda` restituisce 0 se la coda è piena, `estrai` restituisce 0 se è vuota (altrimenti mette il valore in `*out` e restituisce 1).

# Codice
```c
#define CAP 4

typedef struct {
    int dati[CAP];
    int inizio;
    int n;
} Coda;

int accoda(Coda *c, int x) {
    if (c->n == ___) return 0;
    int pos = (c->inizio + c->n) % CAP;
    c->dati[pos] = x;
    c->n++;
    return 1;
}

int estrai(Coda *c, int *out) {
    if (c->n == 0) return 0;
    *out = c->dati[c->inizio];
    c->inizio = (c->inizio + 1) ___ CAP;
    c->___--;
    return 1;
}
```

# Test
```c
Coda c = {{0}, 0, 0};
int x;
check("vuota", !estrai(&c, &x), "da una coda vuota non si estrae");
for (int i = 1; i <= 4; i++) accoda(&c, i * 10);
check("piena", !accoda(&c, 50), "la coda ha solo 4 posti");
estrai(&c, &x);
eq_int("primo uscito", x, 10);
estrai(&c, &x);
eq_int("secondo uscito", x, 20);
check("di nuovo spazio", accoda(&c, 50), "dopo due estrazioni c'è posto");
accoda(&c, 60);
estrai(&c, &x); estrai(&c, &x); estrai(&c, &x);
eq_int("giro completo", x, 50);
estrai(&c, &x);
eq_int("ultimo", x, 60);
eq_int("vuota alla fine", c.n, 0);
```

# Suggerimenti
1. La coda è piena quando contiene `CAP` elementi.
2. Per tornare a 0 dopo l'ultima casella si usa il resto: `%`.
3. Dopo un'estrazione diminuisce il numero di elementi `n`.

# Soluzione
```c
#define CAP 4

typedef struct {
    int dati[CAP];
    int inizio;
    int n;
} Coda;

int accoda(Coda *c, int x) {
    if (c->n == CAP) return 0;
    int pos = (c->inizio + c->n) % CAP;
    c->dati[pos] = x;
    c->n++;
    return 1;
}

int estrai(Coda *c, int *out) {
    if (c->n == 0) return 0;
    *out = c->dati[c->inizio];
    c->inizio = (c->inizio + 1) % CAP;
    c->n--;
    return 1;
}
```
