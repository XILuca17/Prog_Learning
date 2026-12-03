---
title: "Il primo programma"
type: code
xp: 25
---

# Spiegazione
In C++ si stampa con `std::cout` e l'operatore `<<`, che "spinge" i valori verso l'output. `'\n'` (o `std::endl`) va a capo. Serve `#include <iostream>`.

```cpp
#include <iostream>

int main() {
    std::cout << "Ciao!" << '\n';
    std::cout << "Punti: " << 42 << '\n';
    return 0;
}
```

# Esempio
```cpp
std::cout << "Benvenuto in PixelCode\n";
```

# Esercizio
Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice).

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
Ciao, mondo!
Il risultato è 21
```

# Suggerimenti
1. Puoi concatenare più `<<` di fila.
2. Ricorda di andare a capo con `'\n'`.

# Soluzione
```cpp
#include <iostream>

int main() {
    std::cout << "Ciao, mondo!" << '\n';
    std::cout << "Il risultato è " << 3 * 7 << '\n';
    return 0;
}
```
