---
title: "Costanti con nome: enum"
type: code
xp: 25
---

# Spiegazione
Un `enum` dà un nome a una serie di costanti intere (0, 1, 2… se non indicato):

```c
typedef enum { NORD, EST, SUD, OVEST } Direzione;

Direzione d = EST;    // vale 1
d = (d + 1) % 4;      // SUD
```

# Esempio
```c
typedef enum { ROSSO, GIALLO, VERDE } Semaforo;
Semaforo s = VERDE;
printf("%d\n", s);
```

# Esercizio
Con il tipo `Direzione`, scrivi `Direzione gira_destra(Direzione d)` e `Direzione opposta(Direzione d)`.

# Codice
```c
#include <stdio.h>

typedef enum { NORD, EST, SUD, OVEST } Direzione;

Direzione gira_destra(Direzione d) {
    // scrivi qui
    return d;
}

Direzione opposta(Direzione d) {
    // scrivi qui
    return d;
}

int main(void) {
    printf("%d\n", gira_destra(OVEST));
    return 0;
}
```

# Test
```c
eq_int("nord → est", gira_destra(NORD), EST);
eq_int("ovest → nord", gira_destra(OVEST), NORD);
eq_int("opposta di est", opposta(EST), OVEST);
eq_int("opposta di sud", opposta(SUD), NORD);
```

# Suggerimenti
1. Le direzioni sono 0, 1, 2, 3 in senso orario.
2. Usa `% 4` per ricominciare.

# Soluzione
```c
#include <stdio.h>

typedef enum { NORD, EST, SUD, OVEST } Direzione;

Direzione gira_destra(Direzione d) {
    return (d + 1) % 4;
}

Direzione opposta(Direzione d) {
    return (d + 2) % 4;
}

int main(void) {
    printf("%d\n", gira_destra(OVEST));
    return 0;
}
```
