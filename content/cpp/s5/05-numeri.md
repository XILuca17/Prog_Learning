---
title: "Testo e numeri: stoi e to_string"
type: code
xp: 25
---

# Spiegazione
- `std::stoi("42")` → 42 (`std::stod` per i decimali)
- `std::to_string(7)` → `"7"`

Attenzione: `stoi` su un testo che non è un numero lancia un'eccezione (qui disattivate: il programma si fermerebbe). Meglio controllare prima con `std::isdigit`.

# Esempio
```cpp
std::cout << std::stoi("12") * 2 << " " << std::to_string(3) + "!" << '\n';
```

# Esercizio
Scrivi `int somma_numeri(const std::string &frase)`: somma le parole fatte **solo di cifre**, ignorando le altre.

# Codice
```cpp
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

int somma_numeri(const std::string &frase) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << somma_numeri("3 mele e 4 pere") << '\n';
    return 0;
}
```

# Test
```cpp
eq("frase", somma_numeri("3 mele e 4 pere"), 7);
eq("misti", somma_numeri("10 x2 5"), 15);
eq("niente", somma_numeri("ciao"), 0);
```

# Suggerimenti
1. Una funzione d'aiuto che controlla ogni carattere con `std::isdigit`.
2. Solo allora `std::stoi(p)`.

# Soluzione
```cpp
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

bool solo_cifre(const std::string &s) {
    if (s.empty()) return false;
    for (char c : s) if (!std::isdigit(c)) return false;
    return true;
}

int somma_numeri(const std::string &frase) {
    std::istringstream in(frase);
    std::string p;
    int t = 0;
    while (in >> p) {
        if (solo_cifre(p)) t += std::stoi(p);
    }
    return t;
}

int main() {
    std::cout << somma_numeri("3 mele e 4 pere") << '\n';
    return 0;
}
```
