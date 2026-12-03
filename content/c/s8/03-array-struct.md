---
title: "Array di struct"
type: code
xp: 25
---

# Spiegazione
Le struct si possono mettere in un array, come qualsiasi altro tipo:

```c
typedef struct {
    const char *nome;
    int prezzo;
} Oggetto;

Oggetto zaino[] = {{"spada", 50}, {"mela", 1}};
zaino[0].prezzo   // 50
```

# Esempio
```c
typedef struct {
    const char *nome;
    int voto;
} Studente;

Studente c[] = {{"Ada", 9}, {"Bob", 6}};
```

# Esercizio
Dato il tipo `Oggetto`, scrivi `const char *piu_caro(const Oggetto v[], int n)`: il nome dell'oggetto con il prezzo più alto.

# Codice
```c
#include <stdio.h>

typedef struct {
    const char *nome;
    int prezzo;
} Oggetto;

const char *piu_caro(const Oggetto v[], int n) {
    // scrivi qui
    return "";
}

int main(void) {
    Oggetto z[] = {{"spada", 50}, {"arco", 70}};
    printf("%s\n", piu_caro(z, 2));
    return 0;
}
```

# Test
```c
Oggetto z[] = {{"spada", 50}, {"arco", 70}, {"mela", 1}};
eq_str("più caro", piu_caro(z, 3), "arco");
eq_str("uno solo", piu_caro(z + 2, 1), "mela");
```

# Suggerimenti
1. Tieni l'indice del migliore.
2. `v[i].prezzo` è il prezzo dell'i-esimo.

# Soluzione
```c
#include <stdio.h>

typedef struct {
    const char *nome;
    int prezzo;
} Oggetto;

const char *piu_caro(const Oggetto v[], int n) {
    int m = 0;
    for (int i = 1; i < n; i++) {
        if (v[i].prezzo > v[m].prezzo) m = i;
    }
    return v[m].nome;
}

int main(void) {
    Oggetto z[] = {{"spada", 50}, {"arco", 70}};
    printf("%s\n", piu_caro(z, 2));
    return 0;
}
```
