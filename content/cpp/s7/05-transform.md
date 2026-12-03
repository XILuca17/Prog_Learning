---
title: "Trasformare e sommare: transform, accumulate"
type: code
xp: 25
---

# Spiegazione
- `std::transform(da_inizio, da_fine, verso_inizio, funzione)` applica una funzione a ogni elemento
- `std::accumulate(inizio, fine, iniziale)` (da `<numeric>`) somma tutto partendo da `iniziale`

```cpp
std::vector<int> q(v.size());
std::transform(v.begin(), v.end(), q.begin(), [](int x) { return x * x; });
int somma = std::accumulate(v.begin(), v.end(), 0);
```

# Esempio
```cpp
std::vector<int> v = {1, 2, 3};
std::cout << std::accumulate(v.begin(), v.end(), 0) << '\n';
```

# Esercizio
Scrivi `std::vector<int> lunghezze(const std::vector<std::string> &parole)` con `transform` e `int lettere_totali(const std::vector<std::string> &parole)` con `accumulate` sulle lunghezze.

# Codice
```cpp
#include <algorithm>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

std::vector<int> lunghezze(const std::vector<std::string> &parole) {
    // scrivi qui
    return {};
}

int lettere_totali(const std::vector<std::string> &parole) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << lettere_totali({"re", "elfo"}) << '\n';
    return 0;
}
```

# Test
```cpp
eq("lunghezze", lunghezze({"re", "drago", "elfo"}), std::vector<int>{2, 5, 4});
eq("totale", lettere_totali({"re", "drago", "elfo"}), 11);
eq("vuoto", lettere_totali({}), 0);
```

# Suggerimenti
1. Il vector di destinazione deve già avere la dimensione giusta.
2. `std::accumulate(l.begin(), l.end(), 0)`

# Soluzione
```cpp
#include <algorithm>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

std::vector<int> lunghezze(const std::vector<std::string> &parole) {
    std::vector<int> r(parole.size());
    std::transform(parole.begin(), parole.end(), r.begin(), [](const std::string &p) { return (int)p.size(); });
    return r;
}

int lettere_totali(const std::vector<std::string> &parole) {
    std::vector<int> l = lunghezze(parole);
    return std::accumulate(l.begin(), l.end(), 0);
}

int main() {
    std::cout << lettere_totali({"re", "elfo"}) << '\n';
    return 0;
}
```
