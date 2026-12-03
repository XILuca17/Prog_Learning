---
title: "Spezzare in parole: stringstream"
type: code
xp: 25
---

# Spiegazione
Uno `std::istringstream` (da `<sstream>`) legge da una stringa come se fosse l'input: con `>>` estrae una parola alla volta, saltando gli spazi.

```cpp
std::istringstream in("il gatto nero");
std::string parola;
while (in >> parola) {
    std::cout << parola << '\n';
}
```

# Esempio
```cpp
std::istringstream in("3 4");
int a, b;
in >> a >> b;
std::cout << a + b << '\n';
```

# Esercizio
Scrivi `std::vector<std::string> parole(const std::string &frase)`.

# Codice
```cpp
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

std::vector<std::string> parole(const std::string &frase) {
    // scrivi qui
    return {};
}

int main() {
    std::cout << parole("a b c").size() << '\n';
    return 0;
}
```

# Test
```cpp
eq("tre", parole("il drago rosso"), std::vector<std::string>{"il", "drago", "rosso"});
eq("spazi", parole("  ciao   mondo "), std::vector<std::string>{"ciao", "mondo"});
eq("vuota", parole("").size(), size_t(0));
```

# Suggerimenti
1. `std::istringstream in(frase);`
2. `while (in >> p) r.push_back(p);`

# Soluzione
```cpp
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

std::vector<std::string> parole(const std::string &frase) {
    std::istringstream in(frase);
    std::vector<std::string> r;
    std::string p;
    while (in >> p) r.push_back(p);
    return r;
}

int main() {
    std::cout << parole("a b c").size() << '\n';
    return 0;
}
```
