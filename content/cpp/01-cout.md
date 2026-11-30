---
title: Stampare con cout
type: code
xp: 20
---

# Spiegazione
In C++ si stampa con `std::cout` e l'operatore `<<`, che "spinge" i valori verso l'output:

```cpp
#include <iostream>

int main() {
    std::cout << "Ciao " << 42 << "\n";
    return 0;
}
```

- `#include <iostream>` porta gli strumenti di input/output
- `std::` indica che `cout` fa parte della libreria **std**ard
- puoi concatenare tanti `<<` di fila, con valori di tipi diversi
- `std::endl` o `"\n"` vanno a capo

# Esempio
```cpp
#include <iostream>

int main() {
    int monete = 5;
    std::cout << "Monete: " << monete << "\n";
    std::cout << "Doppio: " << monete * 2 << std::endl;
}
```

# Esercizio
Scrivi un programma che, usando una variabile `int livello = 9;`, stampi:

```output
Livello attuale: 9
Mancano 1 livelli al 10
```

# Codice
```cpp
#include <iostream>

int main() {
    // scrivi qui
    return 0;
}
```

# Output atteso
```
Livello attuale: 9
Mancano 1 livelli al 10
```

# Suggerimenti
1. Dichiara `int livello = 9;` e poi usa `std::cout << "Livello attuale: " << livello << "\n";`
2. Nella seconda riga calcola `10 - livello`.

# Soluzione
```cpp
#include <iostream>

int main() {
    int livello = 9;
    std::cout << "Livello attuale: " << livello << "\n";
    std::cout << "Mancano " << 10 - livello << " livelli al 10\n";
    return 0;
}
```
