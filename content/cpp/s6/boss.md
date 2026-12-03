---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in contenitori.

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
#include <map>
#include <optional>
#include <string>
#include <vector>

// scrivi qui le funzioni

int main() {
    std::cout << "biblioteca\n";
    return 0;
}
```

# Fase 1
Scrivi `std::map<char, std::vector<std::string>> per_iniziale(const std::vector<std::string> &nomi)`.

# Test 1
```cpp
auto g = per_iniziale({"Ada", "Bob", "Alan"});
eq("A", g['A'], std::vector<std::string>{"Ada", "Alan"});
eq("B", g['B'].size(), size_t(1));
```

# Suggerimenti 1
1. `g[n[0]].push_back(n);`
2. La map crea da sola i vector vuoti.

# Fase 2
Scrivi `std::string piu_frequente(const std::vector<std::string> &v)` (a parità, il primo in ordine alfabetico; v non vuoto).

# Test 2
```cpp
eq("frequente", piu_frequente({"b", "a", "b", "a", "c"}), std::string("a"));
```

# Suggerimenti 2
1. Conta in una `std::map`: è già in ordine alfabetico.
2. Aggiorna il migliore solo se il conteggio è **strettamente** maggiore.

# Fase 3
Scrivi `std::optional<std::string> cerca(const std::map<std::string, std::string> &catalogo, const std::string &codice)`.

# Test 3
```cpp
std::map<std::string, std::string> c = {{"A1", "Odissea"}};
check("trovato", cerca(c, "A1") == std::optional<std::string>("Odissea"));
check("assente", !cerca(c, "Z9").has_value());
```

# Suggerimenti 3
1. Usa `find`.
2. `return std::nullopt;` se manca.

# Suggerimenti
1. `g[n[0]].push_back(n);`
2. La map crea da sola i vector vuoti.

# Soluzione
```cpp
#include <iostream>
#include <map>
#include <optional>
#include <string>
#include <vector>

std::map<char, std::vector<std::string>> per_iniziale(const std::vector<std::string> &nomi) {
    std::map<char, std::vector<std::string>> g;
    for (const auto &n : nomi) g[n[0]].push_back(n);
    return g;
}

std::string piu_frequente(const std::vector<std::string> &v) {
    std::map<std::string, int> c;
    for (const auto &x : v) c[x]++;
    std::string best;
    int n = 0;
    for (const auto &[k, q] : c) {
        if (q > n) {
            best = k;
            n = q;
        }
    }
    return best;
}

std::optional<std::string> cerca(const std::map<std::string, std::string> &catalogo, const std::string &codice) {
    auto it = catalogo.find(codice);
    if (it == catalogo.end()) return std::nullopt;
    return it->second;
}

int main() {
    std::cout << piu_frequente({"b", "a", "b"}) << '\n';
    return 0;
}
```
