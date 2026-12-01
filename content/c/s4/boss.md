---
title: "Boss: il Drago della Memoria"
type: boss
xp: 160
---

# Spiegazione
Il boss finale di C: un mini interprete di comandi per una **pila di numeri** (come una calcolatrice in notazione polacca inversa). Userai liste concatenate, stringhe, `strtol`, codici d'errore e la liberazione della memoria.

# Esempio
```c
calcola("3 4 + 2 *", &r);   // (3 + 4) * 2 = 14
```

# Esercizio
La pila è una lista concatenata di `Elem`: la cima è la testa.

# Codice
```c
#include <stdlib.h>
#include <string.h>

typedef struct Elem {
    long v;
    struct Elem *sotto;
} Elem;

typedef struct {
    Elem *cima;
    int n;
} Pila;

void push(Pila *p, long v) {}
int pop(Pila *p, long *out) { return -1; }
void svuota(Pila *p) {}
int calcola(const char *espr, long *risultato) { return -1; }
```

# Fase 1
`push` aggiunge in cima (allocando un `Elem`); `pop` toglie la cima, mette il valore in `*out`, libera l'elemento e restituisce 0, oppure -1 se la pila è vuota; `svuota` libera tutti gli elementi e azzera la pila.

# Test 1
```c
Pila p = {NULL, 0};
long v;
eq_int("pop su vuota", pop(&p, &v), -1);
push(&p, 1);
push(&p, 2);
push(&p, 3);
eq_int("tre elementi", p.n, 3);
eq_int("pop ok", pop(&p, &v), 0);
eq_int("LIFO", v, 3);
pop(&p, &v);
eq_int("poi il 2", v, 2);
push(&p, 9);
svuota(&p);
eq_int("svuotata", p.n, 0);
check("cima nulla", p.cima == NULL, "dopo svuota la cima è NULL");
```

# Fase 2
`calcola` legge le parti separate da spazi: i numeri (anche negativi) vanno sulla pila, gli operatori `+ - * /` tolgono due numeri `b` (cima) e `a` e mettono `a op b`. Alla fine deve restare **un solo** numero, che va in `*risultato`; restituisce 0.

# Test 2
```c
long r = 0;
eq_int("somma", calcola("3 4 +", &r), 0);
eq_int("valore somma", r, 7);
calcola("3 4 + 2 *", &r);
eq_int("composta", r, 14);
calcola("10 3 -", &r);
eq_int("ordine sottrazione", r, 7);
calcola("-6 2 /", &r);
eq_int("negativo", r, -3);
calcola("5 1 2 + 4 * + 3 -", &r);
eq_int("lunga", r, 14);
```

# Fase 3
Gestione degli errori (restituendo -1 senza perdere memoria): divisione per zero, operandi mancanti, simboli sconosciuti, numeri rimasti in più sulla pila, espressione vuota.

# Test 3
```c
long r2 = 99;
eq_int("divisione per zero", calcola("4 0 /", &r2), -1);
eq_int("operandi mancanti", calcola("4 +", &r2), -1);
eq_int("simbolo sconosciuto", calcola("2 3 ^", &r2), -1);
eq_int("numeri in più", calcola("1 2 3 +", &r2), -1);
eq_int("vuota", calcola("", &r2), -1);
eq_int("risultato intatto", r2, 99);
eq_int("ancora funziona", calcola("2 3 *", &r2), 0);
eq_int("valore", r2, 6);
```

# Suggerimenti
1. `push`: `Elem *e = malloc(sizeof *e); e->v = v; e->sotto = p->cima; p->cima = e; p->n++;` e in `pop` salva la cima, sposta `p->cima = e->sotto`, poi `free(e)`.
2. Copia l'espressione in un buffer modificabile e spezzala con `strtok(buf, " ")`. Per capire se una parte è un numero usa `strtol` e controlla che `*fine == '\0'`.
3. Usa una `Pila` locale e, in ogni caso d'errore, chiama `svuota` prima di restituire -1.

# Soluzione
```c
#include <stdlib.h>
#include <string.h>

typedef struct Elem {
    long v;
    struct Elem *sotto;
} Elem;

typedef struct {
    Elem *cima;
    int n;
} Pila;

void push(Pila *p, long v) {
    Elem *e = malloc(sizeof *e);
    e->v = v;
    e->sotto = p->cima;
    p->cima = e;
    p->n++;
}

int pop(Pila *p, long *out) {
    if (!p->cima) return -1;
    Elem *e = p->cima;
    *out = e->v;
    p->cima = e->sotto;
    free(e);
    p->n--;
    return 0;
}

void svuota(Pila *p) {
    long tmp;
    while (pop(p, &tmp) == 0) {}
}

int calcola(const char *espr, long *risultato) {
    char buf[256];
    strncpy(buf, espr, sizeof buf - 1);
    buf[sizeof buf - 1] = '\0';
    Pila p = {NULL, 0};
    for (char *t = strtok(buf, " "); t; t = strtok(NULL, " ")) {
        char *fine;
        long num = strtol(t, &fine, 10);
        if (fine != t && *fine == '\0') {
            push(&p, num);
            continue;
        }
        if (strlen(t) != 1 || !strchr("+-*/", t[0])) { svuota(&p); return -1; }
        long a, b;
        if (pop(&p, &b) != 0 || pop(&p, &a) != 0) { svuota(&p); return -1; }
        long r;
        switch (t[0]) {
            case '+': r = a + b; break;
            case '-': r = a - b; break;
            case '*': r = a * b; break;
            default:
                if (b == 0) { svuota(&p); return -1; }
                r = a / b;
        }
        push(&p, r);
    }
    long fin;
    if (p.n != 1 || pop(&p, &fin) != 0) { svuota(&p); return -1; }
    *risultato = fin;
    return 0;
}
```
