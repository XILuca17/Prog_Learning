---
title: Puntatori
type: order
xp: 30
---

# Spiegazione
Un **puntatore** contiene l'**indirizzo** in memoria di una variabile.

```c
int x = 5;
int *p = &x;   // p "punta" a x  (& = indirizzo di)
*p = 9;        // scrive 9 dove punta p: ora x vale 9  (* = valore puntato)
```

I puntatori servono, per esempio, per far **modificare** a una funzione le variabili di chi la chiama: in C i parametri sono copie, ma se passi l'indirizzo la funzione può cambiare l'originale.

# Esempio
```c
void raddoppia(int *n) {
    *n = *n * 2;
}
int v = 4;
raddoppia(&v);   // ora v vale 8
```

# Esercizio
Riordina le righe della funzione `scambia(a, b)`, che scambia i valori di due interi usando una variabile temporanea.

# Codice
```c
void scambia(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}
```

# Test
```c
int x = 3, y = 8;
scambia(&x, &y);
eq_int("x diventa 8", x, 8);
eq_int("y diventa 3", y, 3);
int z = 5;
scambia(&z, &z);
eq_int("scambio con sé stesso", z, 5);
```

# Suggerimenti
1. Prima di sovrascrivere `*a` devi salvare il suo valore in `tmp`.
2. L'ordine è: salva `*a`, copia `*b` in `*a`, metti `tmp` in `*b`.

# Soluzione
```c
void scambia(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}
```
