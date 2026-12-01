---
title: struct e typedef
type: code
xp: 30
---

# Spiegazione
Uno **struct** raggruppa variabili diverse sotto un unico nome:

```c
struct Punto {
    int x;
    int y;
};
struct Punto p = {3, 4};
p.x = 10;
```

Con `typedef` gli si dà un nome più comodo:

```c
typedef struct {
    char nome[20];
    int vita;
} Eroe;

Eroe e = {"Ada", 100};
```

- si accede ai campi con il punto: `e.vita`
- con un **puntatore** allo struct si usa la freccia: `Eroe *pe = &e; pe->vita -= 10;`
- gli struct si possono passare e restituire dalle funzioni (vengono **copiati**)

# Esempio
```c
typedef struct { double x, y; } Vettore;

Vettore somma(Vettore a, Vettore b) {
    Vettore r = {a.x + b.x, a.y + b.y};
    return r;
}
```

# Esercizio
Definisci con `typedef` il tipo `Rettangolo` con i campi interi `base` e `altezza`, poi scrivi:

1. `int area(Rettangolo r)`
2. `void scala(Rettangolo *r, int fattore)` che moltiplica le dimensioni **dell'originale**
3. `Rettangolo piu_grande(Rettangolo a, Rettangolo b)` che restituisce quello con l'area maggiore (a parità, il primo)

# Codice
```c
// scrivi qui

```

# Test
```c
Rettangolo a = {3, 4};
Rettangolo b = {2, 5};
eq_int("area", area(a), 12);
eq_int("più grande", area(piu_grande(a, b)), 12);
scala(&b, 3);
eq_int("scalato base", b.base, 6);
eq_int("scalato altezza", b.altezza, 15);
eq_int("ora più grande", piu_grande(a, b).base, 6);
```

# Suggerimenti
1. `typedef struct { int base; int altezza; } Rettangolo;`
2. Con un puntatore si scrive `r->base *= fattore;`
3. `return area(a) >= area(b) ? a : b;`

# Soluzione
```c
typedef struct {
    int base;
    int altezza;
} Rettangolo;

int area(Rettangolo r) {
    return r.base * r.altezza;
}

void scala(Rettangolo *r, int fattore) {
    r->base *= fattore;
    r->altezza *= fattore;
}

Rettangolo piu_grande(Rettangolo a, Rettangolo b) {
    return area(a) >= area(b) ? a : b;
}
```
