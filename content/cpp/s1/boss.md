---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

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
    std::cout << "negozio aperto\n";
    return 0;
}
```

# Fase 1
Scrivi `int totale(int prezzo, int quantita)`.

# Test 1
```cpp
eq("totale", totale(12, 5), 60);
```

# Suggerimenti 1
1. `return prezzo * quantita;`
2. Il tipo restituito è `int`.

# Fase 2
Scrivi `double prezzo_scontato(int prezzo, int sconto)` (sconto in percentuale).

# Test 2
```cpp
eq("20%", prezzo_scontato(50, 20), 40.0);
eq("15%", prezzo_scontato(10, 15), 8.5);
```

# Suggerimenti 2
1. `prezzo * (100 - sconto) / 100.0`
2. Usa `100.0` per la virgola.

# Fase 3
Scrivi `std::string scontrino(int quantita, int prezzo)` → `"5 pozioni x 12 = 60"`.

# Test 3
```cpp
eq("scontrino", scontrino(5, 12), std::string("5 pozioni x 12 = 60"));
```

# Suggerimenti 3
1. `std::to_string` per ogni numero.
2. Riusa `totale`.

# Suggerimenti
1. `return prezzo * quantita;`
2. Il tipo restituito è `int`.

# Soluzione
```cpp
#include <iostream>
#include <string>

int totale(int prezzo, int quantita) {
    return prezzo * quantita;
}

double prezzo_scontato(int prezzo, int sconto) {
    return prezzo * (100 - sconto) / 100.0;
}

std::string scontrino(int quantita, int prezzo) {
    return std::to_string(quantita) + " pozioni x " + std::to_string(prezzo) + " = " + std::to_string(totale(prezzo, quantita));
}

int main() {
    std::cout << scontrino(5, 12) << '\n';
    return 0;
}
```
