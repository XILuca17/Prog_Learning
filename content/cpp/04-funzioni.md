---
title: Riferimenti e funzioni
type: bug
xp: 25
---

# Spiegazione
In C++ i parametri di solito sono **copie**: se la funzione li cambia, l'originale non cambia.

Per modificare l'originale si usa un **riferimento** con `&`:

```cpp
void aumenta(int &n) {   // n è un altro nome per la variabile originale
    n++;
}
```

Per oggetti grandi (come `std::string` o `std::vector`) si usa spesso `const &`: niente copia, ma nemmeno modifiche.

# Esempio
```cpp
void raddoppia(std::vector<int> &v) {
    for (int &x : v) x *= 2;
}
```

# Esercizio
`normalizza(punti, massimo)` deve "tagliare" i punteggi: ogni valore maggiore di `massimo` diventa `massimo` e ogni valore negativo diventa 0. Deve **modificare** il vector ricevuto. Ci sono dei bug.

# Codice
```cpp
#include <vector>

void normalizza(std::vector<int> punti, int massimo) {
    for (int p : punti) {
        if (p > massimo) {
            p = massimo;
        }
        if (p < 0) {
            p = 0;
        }
    }
}
```

# Test
```cpp
std::vector<int> v = {5, 120, -3, 99, 100};
normalizza(v, 100);
eq("valori tagliati", v, std::vector<int>{5, 100, 0, 99, 100});
std::vector<int> w = {-1, -2};
normalizza(w, 10);
eq("negativi a zero", w, std::vector<int>{0, 0});
```

# Suggerimenti
1. Se il vector viene passato per copia, la funzione modifica solo la copia: serve un `&` nel parametro.
2. Anche nel for-each: `int p` è una copia dell'elemento. Usa `int &p`.

# Soluzione
```cpp
#include <vector>

void normalizza(std::vector<int> &punti, int massimo) {
    for (int &p : punti) {
        if (p > massimo) {
            p = massimo;
        }
        if (p < 0) {
            p = 0;
        }
    }
}
```
