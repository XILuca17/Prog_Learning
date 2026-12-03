---
title: "Contare con una map"
type: code
xp: 25
---

# Spiegazione
Visto che `m[chiave]` crea la chiave con valore 0, contare è facilissimo:

```cpp
std::map<char, int> c;
for (char l : std::string("mamma")) c[l]++;
// c['m'] == 3, c['a'] == 2
```

# Esempio
```cpp
std::map<std::string, int> c;
for (auto p : {"a", "b", "a"}) c[p]++;
std::cout << c["a"] << '\n';
```

# Esercizio
Scrivi `std::map<std::string, int> conta_parole(const std::string &frase)`.

# Codice
```cpp
#include <iostream>
#include <map>
#include <sstream>
#include <string>

std::map<std::string, int> conta_parole(const std::string &frase) {
    // scrivi qui
    return {};
}

int main() {
    std::cout << conta_parole("a b a")["a"] << '\n';
    return 0;
}
```

# Test
```cpp
auto c = conta_parole("il gatto e il topo");
eq("il", c["il"], 2);
eq("gatto", c["gatto"], 1);
eq("chiavi", c.size(), size_t(4));
```

# Suggerimenti
1. Leggi le parole con un `istringstream`.
2. `c[p]++`

# Soluzione
```cpp
#include <iostream>
#include <map>
#include <sstream>
#include <string>

std::map<std::string, int> conta_parole(const std::string &frase) {
    std::map<std::string, int> c;
    std::istringstream in(frase);
    std::string p;
    while (in >> p) c[p]++;
    return c;
}

int main() {
    std::cout << conta_parole("a b a")["a"] << '\n';
    return 0;
}
```
