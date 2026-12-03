---
title: "Il tipo std::string"
type: code
xp: 25
---

# Spiegazione
`std::string` (da `<string>`) è un testo comodo: si unisce con `+`, si confronta con `==` e conosce la sua lunghezza con `.size()`. `std::to_string` trasforma un numero in testo.

```cpp
std::string nome = "Ada";
std::string saluto = "Ciao " + nome + "!";
saluto.size()          // 9
"lv" + std::to_string(7)
```

# Esempio
```cpp
std::string s = "Pixel";
s += "Code";
std::cout << s << " " << s.size() << '\n';
```

# Esercizio
Completa `std::string scheda(std::string nome, int livello)` → ad esempio `"Luna (lv 4)"`.

# Codice
```cpp
#include <iostream>
#include <string>

std::string scheda(std::string nome, int livello) {
    // scrivi qui
    return "";
}

int main() {
    std::cout << scheda("Luna", 4) << '\n';
    return 0;
}
```

# Test
```cpp
eq("Luna", scheda("Luna", 4), std::string("Luna (lv 4)"));
eq("Bob", scheda("Bob", 10), std::string("Bob (lv 10)"));
```

# Suggerimenti
1. Unisci i pezzi con `+`.
2. `std::to_string(livello)`

# Soluzione
```cpp
#include <iostream>
#include <string>

std::string scheda(std::string nome, int livello) {
    return nome + " (lv " + std::to_string(livello) + ")";
}

int main() {
    std::cout << scheda("Luna", 4) << '\n';
    return 0;
}
```
