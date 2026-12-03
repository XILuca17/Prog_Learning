---
title: "Insiemi: std::set"
type: code
xp: 25
---

# Spiegazione
Uno `std::set` (da `<set>`) contiene valori **senza doppioni**, sempre ordinati:

```cpp
std::set<int> s = {3, 1, 3, 2};   // {1, 2, 3}
s.insert(5);
s.count(2)     // 1: c'è
s.size()       // 4
```

# Esempio
```cpp
std::set<char> lettere;
for (char c : std::string("mamma")) lettere.insert(c);
std::cout << lettere.size() << '\n';
```

# Esercizio
Scrivi `std::vector<std::string> unici(const std::vector<std::string> &v)`: gli elementi senza doppioni, in ordine alfabetico (passa da un set).

# Codice
```cpp
#include <iostream>
#include <set>
#include <string>
#include <vector>

std::vector<std::string> unici(const std::vector<std::string> &v) {
    // scrivi qui
    return {};
}

int main() {
    std::cout << unici({"b", "a", "b"}).size() << '\n';
    return 0;
}
```

# Test
```cpp
eq("unici", unici({"mappa", "corda", "mappa", "arco"}), std::vector<std::string>{"arco", "corda", "mappa"});
eq("vuoto", unici({}).size(), size_t(0));
```

# Suggerimenti
1. Un set si può costruire da due iteratori: `std::set<std::string> s(v.begin(), v.end());`
2. E un vector dal set allo stesso modo.

# Soluzione
```cpp
#include <iostream>
#include <set>
#include <string>
#include <vector>

std::vector<std::string> unici(const std::vector<std::string> &v) {
    std::set<std::string> s(v.begin(), v.end());
    return std::vector<std::string>(s.begin(), s.end());
}

int main() {
    std::cout << unici({"b", "a", "b"}).size() << '\n';
    return 0;
}
```
