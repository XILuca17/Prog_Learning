---
title: enum e switch
type: code
xp: 30
---

# Spiegazione
Un **enum** dà nomi leggibili a un insieme di costanti intere:

```c
typedef enum { NORD, EST, SUD, OVEST } Direzione;   // 0, 1, 2, 3
typedef enum { ROSSO = 1, VERDE = 2, BLU = 4 } Colore;
```

Si abbina benissimo a `switch`, che confronta un valore intero con tanti casi:

```c
switch (d) {
    case NORD:  y--; break;
    case SUD:   y++; break;
    case EST:
    case OVEST: x += (d == EST) ? 1 : -1; break;   // due casi insieme
    default:    break;
}
```

Senza `break` l'esecuzione **prosegue** nel caso successivo (fall-through): è una fonte classica di bug, ma a volte si usa apposta.

# Esempio
```c
const char *nome_dir(Direzione d) {
    switch (d) {
        case NORD: return "nord";
        case EST:  return "est";
        case SUD:  return "sud";
        default:   return "ovest";
    }
}
```

# Esercizio
Con `typedef enum { NORD, EST, SUD, OVEST } Direzione;` scrivi:

1. `Direzione gira_destra(Direzione d)` (NORD→EST→SUD→OVEST→NORD)
2. `void muovi(Direzione d, int *x, int *y)`: NORD fa `y--`, SUD `y++`, EST `x++`, OVEST `x--`
3. `int giorni_mese(int mese)` con uno `switch` (febbraio 28; aprile, giugno, settembre, novembre 30; gli altri 31)

# Codice
```c
typedef enum { NORD, EST, SUD, OVEST } Direzione;

// scrivi qui

```

# Test
```c
eq_int("destra da nord", gira_destra(NORD), EST);
eq_int("destra da ovest", gira_destra(OVEST), NORD);
int x = 0, y = 0;
muovi(NORD, &x, &y);
muovi(EST, &x, &y);
muovi(EST, &x, &y);
eq_int("x", x, 2);
eq_int("y", y, -1);
eq_int("febbraio", giorni_mese(2), 28);
eq_int("aprile", giorni_mese(4), 30);
eq_int("dicembre", giorni_mese(12), 31);
eq_int("novembre", giorni_mese(11), 30);
```

# Suggerimenti
1. Gli enum sono interi: `(d + 1) % 4` fa girare la direzione.
2. In `muovi` usa `switch (d)` e modifica `*x` o `*y`.
3. Più `case` possono condividere lo stesso codice: `case 4: case 6: case 9: case 11: return 30;`

# Soluzione
```c
typedef enum { NORD, EST, SUD, OVEST } Direzione;

Direzione gira_destra(Direzione d) {
    return (Direzione)((d + 1) % 4);
}

void muovi(Direzione d, int *x, int *y) {
    switch (d) {
        case NORD: (*y)--; break;
        case SUD:  (*y)++; break;
        case EST:  (*x)++; break;
        case OVEST: (*x)--; break;
    }
}

int giorni_mese(int mese) {
    switch (mese) {
        case 2: return 28;
        case 4: case 6: case 9: case 11: return 30;
        default: return 31;
    }
}
```
