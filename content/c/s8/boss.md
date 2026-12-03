---
title: "Boss: l'arena delle struct"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono struct.

# Esempio
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```c
#include <stdio.h>

// scrivi qui il tipo Combattente e le funzioni

int main(void) {
    printf("arena\n");
    return 0;
}
```

# Fase 1
Definisci `Combattente` (`const char *nome; int vita; int forza;`) e scrivi `void subisci(Combattente *c, int d)` (vita minima 0) e `void colpisci(const Combattente *a, Combattente *b)`.

# Test 1
```c
Combattente a = {"A", 30, 10}, b = {"B", 15, 4};
colpisci(&a, &b);
eq_int("colpo", b.vita, 5);
subisci(&b, 100);
eq_int("minimo 0", b.vita, 0);
```

# Suggerimenti 1
1. `b->vita` cala di `a->forza`.
2. Riusa `subisci` dentro `colpisci`.

# Fase 2
Scrivi `const char *duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore. (Le struct arrivano per copia: puoi modificarle.)

# Test 2
```c
Combattente a = {"Ada", 20, 8}, b = {"Bob", 30, 5};
eq_str("duello", duello(a, b), "Ada");
eq_int("copie", a.vita, 20);
Combattente c = {"Cid", 5, 1};
eq_str("duello 2", duello(c, b), "Bob");
```

# Suggerimenti 2
1. `while (a.vita > 0 && b.vita > 0)`
2. b risponde solo se è ancora vivo.

# Fase 3
Scrivi `int sopravvissuti(const Combattente v[], int n)`: quanti hanno vita maggiore di 0.

# Test 3
```c
Combattente v[] = {{"a", 0, 1}, {"b", 3, 1}, {"c", 9, 1}};
eq_int("vivi", sopravvissuti(v, 3), 2);
```

# Suggerimenti 3
1. Un contatore.
2. `v[i].vita > 0`

# Suggerimenti
1. `b->vita` cala di `a->forza`.
2. Riusa `subisci` dentro `colpisci`.

# Soluzione
```c
#include <stdio.h>

typedef struct {
    const char *nome;
    int vita;
    int forza;
} Combattente;

void subisci(Combattente *c, int d) {
    c->vita -= d;
    if (c->vita < 0) c->vita = 0;
}

void colpisci(const Combattente *a, Combattente *b) {
    subisci(b, a->forza);
}

const char *duello(Combattente a, Combattente b) {
    while (a.vita > 0 && b.vita > 0) {
        colpisci(&a, &b);
        if (b.vita > 0) colpisci(&b, &a);
    }
    return a.vita > 0 ? a.nome : b.nome;
}

int sopravvissuti(const Combattente v[], int n) {
    int c = 0;
    for (int i = 0; i < n; i++) if (v[i].vita > 0) c++;
    return c;
}

int main(void) {
    Combattente a = {"Ada", 20, 8}, b = {"Bob", 30, 5};
    printf("%s\n", duello(a, b));
    return 0;
}
```
