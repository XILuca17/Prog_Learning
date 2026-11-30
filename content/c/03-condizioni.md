---
title: Condizioni e funzioni
type: bug
xp: 25
---

# Spiegazione
In C le funzioni dichiarano il tipo del risultato e dei parametri:

```c
int massimo(int a, int b) {
    if (a > b) {
        return a;
    } else {
        return b;
    }
}
```

Le condizioni vanno **tra parentesi**. In C non esiste un tipo booleano "vero" nelle versioni vecchie: `0` significa falso, qualsiasi altro numero vero.

Errore classico: scrivere `if (x = 5)` (assegnazione!) invece di `if (x == 5)` (confronto).

# Esempio
```c
int segno(int n) {
    if (n > 0) return 1;
    if (n < 0) return -1;
    return 0;
}
```

# Esercizio
La funzione `bisestile(anno)` deve restituire 1 se l'anno è bisestile, 0 altrimenti. Regola: è bisestile se divisibile per 4, **tranne** i secoli (divisibili per 100), che sono bisestili solo se divisibili per 400. Correggi i bug.

# Codice
```c
int bisestile(int anno) {
    if (anno % 400 = 0) {
        return 1;
    }
    if (anno % 100 == 0) {
        return 1;
    }
    return anno % 4 == 0;
}
```

# Test
```c
eq_int("2024 è bisestile", bisestile(2024), 1);
eq_int("2023 non lo è", bisestile(2023), 0);
eq_int("1900 non lo è", bisestile(1900), 0);
eq_int("2000 è bisestile", bisestile(2000), 1);
eq_int("2100 non lo è", bisestile(2100), 0);
```

# Suggerimenti
1. Il compilatore segnala un errore nella prima condizione: `=` assegna, `==` confronta.
2. Un anno divisibile per 100 (ma non per 400) **non** è bisestile: cosa dovrebbe restituire quel ramo?

# Soluzione
```c
int bisestile(int anno) {
    if (anno % 400 == 0) {
        return 1;
    }
    if (anno % 100 == 0) {
        return 0;
    }
    return anno % 4 == 0;
}
```
