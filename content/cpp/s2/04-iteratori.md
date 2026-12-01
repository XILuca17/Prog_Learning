---
title: Iteratori
type: predict
xp: 30
---

# Spiegazione
Gli **iteratori** sono "segnalibri" che indicano una posizione in un contenitore. Tutti i contenitori STL hanno:

- `begin()` → il primo elemento
- `end()` → la posizione **dopo** l'ultimo (non va letta!)
- `*it` → l'elemento; `++it` → avanza; `it + n` per i contenitori ad accesso diretto (vector, string)

```cpp
std::vector<int> v = {4, 8, 15};
for (auto it = v.begin(); it != v.end(); ++it) std::cout << *it;
v.insert(v.begin() + 1, 6);      // {4, 6, 8, 15}
v.erase(v.begin());              // {6, 8, 15}
std::reverse(v.begin(), v.end());
```

Attenzione: dopo `insert` o `erase` su un vector gli iteratori vecchi possono diventare **invalidi**.

L'idioma **erase-remove** elimina tutti gli elementi che soddisfano una condizione; in C++20 c'è la scorciatoia `std::erase_if(v, pred)`.

# Esempio
```cpp
std::erase_if(v, [](int x) { return x < 0; });
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

int main() {
    std::vector<int> v = {3, 1, 4, 1, 5, 9, 2, 6};
    auto it = std::find(v.begin(), v.end(), 5);
    std::cout << (it - v.begin()) << "\n";
    std::cout << *(it + 1) << "\n";
    std::sort(v.begin(), v.begin() + 4);
    for (int x : v) std::cout << x << " ";
    std::cout << "\n";
    std::erase_if(v, [](int x) { return x % 2 == 0; });
    for (int x : v) std::cout << x << " ";
    std::cout << "\n";
    v.insert(v.begin(), 7);
    std::reverse(v.begin(), v.end());
    std::cout << v.front() << " " << v.back() << " " << v.size() << "\n";
    return 0;
}
```

# Suggerimenti
1. Il 5 è in posizione 4; dopo c'è il 9.
2. Si ordinano solo i primi 4 elementi: `3 1 4 1` diventa `1 1 3 4`.
3. Togliendo i pari restano `1 1 3 5 9`; poi si inserisce 7 all'inizio e si inverte.

# Soluzione
```
4
9
1 1 3 4 5 9 2 6 
1 1 3 5 9 
9 7 6
```
