---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non). In C++ si possono scrivere anche `and`, `or`, `not`.

```cpp
if (eta >= 12 && biglietto) { ... }
```

# Esempio
```cpp
bool pioggia = false;
std::cout << !pioggia << '\n';
```

# Esercizio
Completa `bool puo_entrare(int eta, bool biglietto)`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```cpp
#include <iostream>

bool puo_entrare(int eta, bool biglietto) {
    // scrivi qui
    return false;
}

int main() {
    std::cout << puo_entrare(14, true) << '\n';
    return 0;
}
```

# Test
```cpp
eq("ragazzo con biglietto", puo_entrare(14, true), true);
eq("ragazzo senza", puo_entrare(14, false), false);
eq("bambino", puo_entrare(8, true), false);
eq("anziano", puo_entrare(70, false), true);
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Restituisci direttamente l'espressione.

# Soluzione
```cpp
#include <iostream>

bool puo_entrare(int eta, bool biglietto) {
    return (eta >= 12 && biglietto) || eta >= 65;
}

int main() {
    std::cout << puo_entrare(14, true) << '\n';
    return 0;
}
```
