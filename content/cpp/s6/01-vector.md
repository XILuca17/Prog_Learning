---
title: "vector a fondo"
type: code
xp: 25
---

# Spiegazione
Altre operazioni utili:

```cpp
std::vector<int> v = {4, 8, 15};
v.front(); v.back();     // primo e ultimo
v.pop_back();            // toglie l'ultimo
v.insert(v.begin(), 1);  // inserisce in testa
v.erase(v.begin() + 1);  // toglie il secondo
v.empty();               // è vuoto?
```

# Esempio
```cpp
std::vector<int> v = {1, 2, 3};
v.pop_back();
v.insert(v.begin(), 0);
for (int x : v) std::cout << x << ' ';
```

# Esercizio
Scrivi `std::string turno(std::vector<std::string> &coda, const std::string &nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.

# Codice
```cpp
#include <iostream>
#include <string>
#include <vector>

std::string turno(std::vector<std::string> &coda, const std::string &nuovo) {
    // scrivi qui
    return "";
}

int main() {
    std::vector<std::string> c = {"Ada"};
    std::cout << turno(c, "Bob") << '\n';
    return 0;
}
```

# Test
```cpp
std::vector<std::string> c = {"Ada", "Bob"};
eq("esce il primo", turno(c, "Cid"), std::string("Ada"));
eq("coda aggiornata", c, std::vector<std::string>{"Bob", "Cid"});
```

# Suggerimenti
1. Salva `coda.front()` prima di toglierlo.
2. `coda.erase(coda.begin());`

# Soluzione
```cpp
#include <iostream>
#include <string>
#include <vector>

std::string turno(std::vector<std::string> &coda, const std::string &nuovo) {
    coda.push_back(nuovo);
    std::string primo = coda.front();
    coda.erase(coda.begin());
    return primo;
}

int main() {
    std::vector<std::string> c = {"Ada"};
    std::cout << turno(c, "Bob") << '\n';
    return 0;
}
```
