---
title: "Boss: l'inventario a bit"
type: boss
xp: 140
---

# Spiegazione
Il Robot Compilatore ha nascosto gli oggetti dell'inventario in un groviglio di bit. Dovrai usare **enum, operatori sui bit, puntatori a funzione e qsort** per riordinarlo.

# Esempio
```c
#define INCANTATO (1u << 0)
```

# Esercizio
Ogni `Oggetto` ha nome, tipo, valore e un campo `flag` con delle proprietà accese come bit.

# Codice
```c
#include <stdlib.h>
#include <string.h>

typedef enum { ARMA, ARMATURA, POZIONE } Tipo;

#define INCANTATO  (1u << 0)
#define MALEDETTO  (1u << 1)
#define LEGGENDARIO (1u << 2)

typedef struct {
    const char *nome;
    Tipo tipo;
    int valore;
    unsigned flag;
} Oggetto;

// due criteri di esempio da usare con filtra (non modificarli)
int e_arma(const Oggetto *o) { return o->tipo == ARMA; }
int e_magico(const Oggetto *o) { return (o->flag & INCANTATO) != 0; }

int ha_flag(const Oggetto *o, unsigned f) { return 0; }
void imposta_flag(Oggetto *o, unsigned f, int acceso) {}
int valore_reale(const Oggetto *o) { return 0; }
void ordina_inventario(Oggetto *v, int n) {}
int filtra(const Oggetto *v, int n, int (*pred)(const Oggetto *), const Oggetto **out) { return 0; }
```

# Fase 1
`ha_flag` dice se **tutti** i bit di `f` sono accesi; `imposta_flag` accende (`acceso` vero) o spegne i bit di `f`.

# Test 1
```c
Oggetto spada = {"Spada", ARMA, 100, INCANTATO};
check("incantata", ha_flag(&spada, INCANTATO), "la spada è incantata");
check("non maledetta", !ha_flag(&spada, MALEDETTO), "la spada non è maledetta");
imposta_flag(&spada, LEGGENDARIO, 1);
eq_int("leggendaria", spada.flag, INCANTATO | LEGGENDARIO);
check("entrambe", ha_flag(&spada, INCANTATO | LEGGENDARIO), "deve avere entrambi i bit");
imposta_flag(&spada, INCANTATO, 0);
eq_int("spenta", spada.flag, LEGGENDARIO);
```

# Fase 2
`valore_reale`: parte da `valore`; se INCANTATO raddoppia, se LEGGENDARIO moltiplica per 5, se MALEDETTO vale 0 (qualunque altra flag abbia). `ordina_inventario` usa `qsort` per ordinare per **valore reale decrescente** e, a parità, per nome alfabetico.

# Test 2
```c
Oggetto inv[] = {
    {"Elmo", ARMATURA, 30, 0},
    {"Ascia", ARMA, 20, INCANTATO},
    {"Anello", ARMATURA, 50, MALEDETTO | LEGGENDARIO},
    {"Corona", ARMATURA, 10, LEGGENDARIO | INCANTATO},
    {"Elisir", POZIONE, 40, 0},
};
eq_int("normale", valore_reale(&inv[0]), 30);
eq_int("incantato", valore_reale(&inv[1]), 40);
eq_int("maledetto", valore_reale(&inv[2]), 0);
eq_int("leggendario incantato", valore_reale(&inv[3]), 100);
ordina_inventario(inv, 5);
eq_str("primo", inv[0].nome, "Corona");
eq_str("parità: Ascia prima", inv[1].nome, "Ascia");
eq_str("poi Elisir", inv[2].nome, "Elisir");
eq_str("ultimo", inv[4].nome, "Anello");
```

# Fase 3
`filtra` (che riceve un criterio come `e_arma` o `e_magico`) copia in `out` i puntatori agli oggetti per cui `pred` restituisce vero e ne restituisce il numero.

# Test 3
```c
Oggetto zaino[] = {
    {"Arco", ARMA, 10, 0},
    {"Scudo", ARMATURA, 15, INCANTATO},
    {"Pugnale", ARMA, 5, INCANTATO},
};
const Oggetto *trovati[3];
eq_int("armi", filtra(zaino, 3, e_arma, trovati), 2);
eq_str("seconda arma", trovati[1]->nome, "Pugnale");
eq_int("magici", filtra(zaino, 3, e_magico, trovati), 2);
eq_str("primo magico", trovati[0]->nome, "Scudo");
```

# Suggerimenti
1. `return (o->flag & f) == f;` controlla che tutti i bit siano accesi. Per accendere: `o->flag |= f;` per spegnere: `o->flag &= ~f;`
2. In `valore_reale` controlla prima MALEDETTO. Il confronto per `qsort` può calcolare `valore_reale` dei due oggetti e, se uguali, usare `strcmp` sui nomi.
3. In `filtra`: `if (pred(&v[i])) out[k++] = &v[i];`

# Suggerimenti 3
1. Il parametro `int (*pred)(const Oggetto *)` si chiama come una funzione normale: `pred(&v[i])`.

# Soluzione
```c
#include <stdlib.h>
#include <string.h>

typedef enum { ARMA, ARMATURA, POZIONE } Tipo;

#define INCANTATO  (1u << 0)
#define MALEDETTO  (1u << 1)
#define LEGGENDARIO (1u << 2)

typedef struct {
    const char *nome;
    Tipo tipo;
    int valore;
    unsigned flag;
} Oggetto;

// due criteri di esempio da usare con filtra (non modificarli)
int e_arma(const Oggetto *o) { return o->tipo == ARMA; }
int e_magico(const Oggetto *o) { return (o->flag & INCANTATO) != 0; }

int ha_flag(const Oggetto *o, unsigned f) {
    return (o->flag & f) == f;
}

void imposta_flag(Oggetto *o, unsigned f, int acceso) {
    if (acceso) o->flag |= f;
    else o->flag &= ~f;
}

int valore_reale(const Oggetto *o) {
    if (o->flag & MALEDETTO) return 0;
    int v = o->valore;
    if (o->flag & INCANTATO) v *= 2;
    if (o->flag & LEGGENDARIO) v *= 5;
    return v;
}

static int cmp_oggetti(const void *a, const void *b) {
    const Oggetto *x = a, *y = b;
    int vx = valore_reale(x), vy = valore_reale(y);
    if (vx != vy) return vy - vx;
    return strcmp(x->nome, y->nome);
}

void ordina_inventario(Oggetto *v, int n) {
    qsort(v, n, sizeof(Oggetto), cmp_oggetti);
}

int filtra(const Oggetto *v, int n, int (*pred)(const Oggetto *), const Oggetto **out) {
    int k = 0;
    for (int i = 0; i < n; i++) {
        if (pred(&v[i])) out[k++] = &v[i];
    }
    return k;
}
```
