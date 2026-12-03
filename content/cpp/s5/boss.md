---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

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
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

// scrivi qui le funzioni

int main() {
    std::cout << "pergamene\n";
    return 0;
}
```

# Fase 1
Scrivi `std::string acronimo(const std::string &frase)`: le iniziali maiuscole delle parole.

# Test 1
```cpp
eq("PNG", acronimo("portable network graphics"), std::string("PNG"));
eq("spazi", acronimo("  ciao  mondo "), std::string("CM"));
```

# Suggerimenti 1
1. Leggi le parole con un `istringstream`.
2. `std::toupper(p[0])`

# Fase 2
Scrivi `bool palindroma(const std::string &s)`: ignora spazi e maiuscole.

# Test 2
```cpp
eq("Anna", palindroma("Anna"), true);
eq("frase", palindroma("I topi non avevano nipoti"), true);
eq("no", palindroma("pixel"), false);
```

# Suggerimenti 2
1. Costruisci una stringa pulita in minuscolo senza spazi.
2. Confrontala con la sua copia rovesciata: `std::string(p.rbegin(), p.rend())`.

# Fase 3
Scrivi `std::string censura(std::string frase, const std::string &parola)`: ogni occorrenza diventa tanti `*`.

# Test 3
```cpp
eq("bug", censura("un bug e un altro bug", "bug"), std::string("un *** e un altro ***"));
eq("niente", censura("tutto ok", "bug"), std::string("tutto ok"));
```

# Suggerimenti 3
1. Cerca con `find` in un ciclo.
2. `frase.replace(pos, parola.size(), std::string(parola.size(), '*'))`

# Suggerimenti
1. Leggi le parole con un `istringstream`.
2. `std::toupper(p[0])`

# Soluzione
```cpp
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

std::string acronimo(const std::string &frase) {
    std::istringstream in(frase);
    std::string p, r;
    while (in >> p) r += static_cast<char>(std::toupper(p[0]));
    return r;
}

bool palindroma(const std::string &s) {
    std::string p;
    for (char c : s) if (c != ' ') p += static_cast<char>(std::tolower(c));
    return p == std::string(p.rbegin(), p.rend());
}

std::string censura(std::string frase, const std::string &parola) {
    std::size_t pos = frase.find(parola);
    while (pos != std::string::npos) {
        frase.replace(pos, parola.size(), std::string(parola.size(), '*'));
        pos = frase.find(parola, pos + parola.size());
    }
    return frase;
}

int main() {
    std::cout << acronimo("portable network graphics") << '\n';
    return 0;
}
```
