---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

# Esempio
```cpp
#include <iostream>

int main() {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```cpp
#include <iostream>
#include <string>

// scrivi qui le funzioni

int main() {
    std::cout << "il ponte\n";
    return 0;
}
```

# Fase 1
Scrivi `int pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```cpp
eq("bambino", pedaggio(6), 0);
eq("adulto", pedaggio(30), 5);
eq("10 anni", pedaggio(10), 5);
eq("anziano", pedaggio(70), 2);
```

# Suggerimenti 1
1. Una catena di `if` / `else if`.
2. Attenzione ai confini.

# Fase 2
Scrivi `bool puo_passare(int eta, int monete)`.

# Test 2
```cpp
eq("bastano", puo_passare(30, 5), true);
eq("non bastano", puo_passare(30, 4), false);
```

# Suggerimenti 2
1. `return monete >= pedaggio(eta);`
2. Riusa `pedaggio`.

# Fase 3
Scrivi `std::string messaggio(int eta, int monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```cpp
eq("passa", messaggio(30, 9), std::string("Passa pure"));
eq("mancano", messaggio(30, 2), std::string("Ti mancano 3 monete"));
```

# Suggerimenti 3
1. Usa `puo_passare`.
2. `std::to_string(pedaggio(eta) - monete)`

# Suggerimenti
1. Una catena di `if` / `else if`.
2. Attenzione ai confini.

# Soluzione
```cpp
#include <iostream>
#include <string>

int pedaggio(int eta) {
    if (eta < 10) return 0;
    else if (eta >= 65) return 2;
    return 5;
}

bool puo_passare(int eta, int monete) {
    return monete >= pedaggio(eta);
}

std::string messaggio(int eta, int monete) {
    return puo_passare(eta, monete) ? "Passa pure" : "Ti mancano " + std::to_string(pedaggio(eta) - monete) + " monete";
}

int main() {
    std::cout << messaggio(30, 2) << '\n';
    return 0;
}
```
