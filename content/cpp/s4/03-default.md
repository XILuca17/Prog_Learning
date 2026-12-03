---
title: "Parametri predefiniti"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un valore **predefinito**, usato se chi chiama non lo passa. Vanno messi in fondo:

```cpp
std::string saluta(std::string nome, std::string saluto = "Ciao") {
    return saluto + " " + nome;
}
saluta("Ada");          // "Ciao Ada"
saluta("Ada", "Ehi");   // "Ehi Ada"
```

# Esempio
```cpp
int potenza(int b, int e = 2) {
    int r = 1;
    for (int i = 0; i < e; i++) r *= b;
    return r;
}
```

# Esercizio
Scrivi `double prezzo_finale(double prezzo, int sconto = 0)` (sconto in percentuale).

# Codice
```cpp
#include <iostream>

// scrivi qui la funzione prezzo_finale

int main() {
    std::cout << "listino\n";
    return 0;
}
```

# Test
```cpp
eq("senza sconto", prezzo_finale(50), 50.0);
eq("20%", prezzo_finale(50, 20), 40.0);
```

# Suggerimenti
1. `int sconto = 0` tra i parametri.
2. `prezzo` è già `double`: la divisione ha la virgola.

# Soluzione
```cpp
#include <iostream>

double prezzo_finale(double prezzo, int sconto = 0) {
    return prezzo * (100 - sconto) / 100;
}

int main() {
    std::cout << prezzo_finale(50) << '\n';
    return 0;
}
```
