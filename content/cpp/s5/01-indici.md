---
title: "Lettere e pezzi"
type: code
xp: 25
---

# Spiegazione
```cpp
std::string s = "pixel";
s[0]            // 'p'
s.back()        // 'l'
s.size()        // 5
s.substr(1, 3)  // "ixe" (da 1, lunghi 3)
s.substr(3)     // "el" (da 3 alla fine)
```

# Esempio
```cpp
std::string n = "Leonardo";
std::cout << n.substr(0, 3) << n.size() << '\n';
```

# Esercizio
Scrivi `std::string codice(const std::string &nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```cpp
#include <iostream>
#include <string>

std::string codice(const std::string &nome) {
    // scrivi qui
    return "";
}

int main() {
    std::cout << codice("Leonardo") << '\n';
    return 0;
}
```

# Test
```cpp
eq("Leonardo", codice("Leonardo"), std::string("Leodo"));
eq("Pixel", codice("Pixel"), std::string("Pixel"));
```

# Suggerimenti
1. Le prime 3: `nome.substr(0, 3)`.
2. Le ultime 2: `nome.substr(nome.size() - 2)`.

# Soluzione
```cpp
#include <iostream>
#include <string>

std::string codice(const std::string &nome) {
    return nome.substr(0, 3) + nome.substr(nome.size() - 2);
}

int main() {
    std::cout << codice("Leonardo") << '\n';
    return 0;
}
```
