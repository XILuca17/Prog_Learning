---
title: Array e cicli
type: fill
xp: 25
---

# Spiegazione
Un **array** è una fila di valori dello stesso tipo, di lunghezza fissa:

```c
int voti[5] = {7, 8, 6, 9, 10};
voti[0];     // il primo: 7
voti[4];     // l'ultimo: 10 (gli indici vanno da 0 a 4)
```

In C un array **non sa quanto è lungo**: quando lo passi a una funzione devi passare anche la lunghezza.

Il ciclo `for` ha tre parti: inizio, condizione, passo:

```c
for (int i = 0; i < 5; i++) {
    printf("%d\n", voti[i]);
}
```

# Esempio
```c
int somma(int v[], int n) {
    int s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    return s;
}
```

# Esercizio
Completa `conta_sopra(v, n, soglia)`, che conta quanti elementi dell'array sono **strettamente maggiori** di `soglia`.

# Codice
```c
int conta_sopra(int v[], int n, int soglia) {
    int conta = ___;
    for (int i = 0; i ___ n; i++) {
        if (v[___] > soglia) {
            conta___;
        }
    }
    return conta;
}
```

# Test
```c
int a[] = {5, 12, 7, 20, 3};
eq_int("sopra 6", conta_sopra(a, 5, 6), 3);
eq_int("sopra 100", conta_sopra(a, 5, 100), 0);
eq_int("sopra 0", conta_sopra(a, 5, 0), 5);
eq_int("array vuoto", conta_sopra(a, 0, 1), 0);
```

# Suggerimenti
1. Il contatore parte da zero.
2. Il ciclo deve fermarsi prima di `n`: `i < n`.
3. L'elemento corrente è `v[i]`; per aumentare di 1 si scrive `++`.

# Soluzione
```c
int conta_sopra(int v[], int n, int soglia) {
    int conta = 0;
    for (int i = 0; i < n; i++) {
        if (v[i] > soglia) {
            conta++;
        }
    }
    return conta;
}
```
