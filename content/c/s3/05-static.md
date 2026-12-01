---
title: static, const e visibilità
type: order
xp: 30
---

# Spiegazione
Alcune parole chiave cambiano **dove vive** e **chi vede** una variabile:

- `const` → il valore non si può modificare (`const int *p`: non modifichi ciò a cui punta; `int *const p`: non sposti il puntatore)
- `static` dentro una funzione → la variabile **sopravvive** tra una chiamata e l'altra (inizializzata una volta sola)
- `static` fuori dalle funzioni → la variabile o funzione è visibile **solo in quel file**
- `extern` → dichiara una variabile definita in un altro file

```c
int prossimo_id(void) {
    static int id = 0;   // ricorda il valore
    return ++id;         // 1, 2, 3, ...
}
```

# Esempio
```c
static int contatore_privato = 0;   // invisibile agli altri file
```

# Esercizio
Riordina le righe: `genera_codice()` restituisce codici crescenti `100, 101, 102, ...` e `reset_codici()` ricomincia da 100. Il contatore deve essere una variabile `static` a livello di file (così entrambe le funzioni la vedono).

# Codice
```c
static int prossimo = 100;
int genera_codice(void) {
    return prossimo++;
}
void reset_codici(void) {
    prossimo = 100;
}
```

# Test
```c
eq_int("primo", genera_codice(), 100);
eq_int("secondo", genera_codice(), 101);
eq_int("terzo", genera_codice(), 102);
reset_codici();
eq_int("dopo reset", genera_codice(), 100);
```

# Suggerimenti
1. La variabile `static` va definita prima delle funzioni che la usano.
2. Poi `genera_codice` con il suo `return prossimo++;` e la graffa di chiusura.
3. Infine `reset_codici`.

# Soluzione
```c
static int prossimo = 100;
int genera_codice(void) {
    return prossimo++;
}
void reset_codici(void) {
    prossimo = 100;
}
```
