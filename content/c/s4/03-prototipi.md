---
title: "Prototipi"
type: code
xp: 25
---

# Spiegazione
In C una funzione va **dichiarata prima** di essere usata. Se la scrivi dopo, metti in cima il suo **prototipo**: la firma seguita da `;`.

```c
int quadrato(int n);   // prototipo

int main(void) {
    printf("%d\n", quadrato(4));
    return 0;
}

int quadrato(int n) {
    return n * n;
}
```

# Esempio
```c
int triplo(int n);

int triplo(int n) { return n * 3; }
```

# Esercizio
Nel codice `cubo` usa `quadrato`, che è scritta dopo. Aggiungi il **prototipo** di `quadrato` in cima e scrivi il corpo di entrambe.

# Codice
```c
#include <stdio.h>

// prototipo qui

int cubo(int n) {
    // usa quadrato
    return 0;
}

int quadrato(int n) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", cubo(3));
    return 0;
}
```

# Test
```c
eq_int("cubo 3", cubo(3), 27);
eq_int("quadrato 5", quadrato(5), 25);
```

# Suggerimenti
1. Il prototipo: `int quadrato(int n);`
2. `cubo` restituisce `quadrato(n) * n`.

# Soluzione
```c
#include <stdio.h>

int quadrato(int n);

int cubo(int n) {
    return quadrato(n) * n;
}

int quadrato(int n) {
    return n * n;
}

int main(void) {
    printf("%d\n", cubo(3));
    return 0;
}
```
