---
title: std::vector
type: fill
xp: 25
---

# Spiegazione
`std::vector` è un array che può crescere:

```cpp
#include <vector>
std::vector<int> v = {4, 8, 15};
v.push_back(16);     // aggiunge in fondo
v.size();            // 4
v[0];                // 4
```

Si scorre comodamente con il **for-each**:

```cpp
for (int x : v) {
    std::cout << x << " ";
}
```

Se vuoi modificare gli elementi mentre li scorri usa un **riferimento**: `for (int &x : v) x *= 2;`

# Esempio
```cpp
std::vector<std::string> nomi = {"Ada", "Bob"};
nomi.push_back("Cid");
for (const std::string &n : nomi) std::cout << n << "\n";
```

# Esercizio
Completa `filtra_pari(v)`, che restituisce un **nuovo** vector con i soli numeri pari di `v`, nello stesso ordine.

# Codice
```cpp
#include <vector>

std::vector<int> filtra_pari(const std::vector<int> &v) {
    std::___<int> risultato;
    for (int x ___ v) {
        if (x % 2 ___ 0) {
            risultato.___(x);
        }
    }
    return risultato;
}
```

# Test
```cpp
eq("misti", filtra_pari({1, 2, 3, 4, 5, 6}), std::vector<int>{2, 4, 6});
eq("nessun pari", filtra_pari({1, 3, 5}), std::vector<int>{});
eq("negativi", filtra_pari({-4, -3, 0}), std::vector<int>{-4, 0});
```

# Suggerimenti
1. Il tipo del risultato è un `vector`.
2. Il for-each si scrive `for (int x : v)`.
3. Un numero è pari se il resto della divisione per 2 è uguale (`==`) a 0. Per aggiungere si usa `push_back`.

# Soluzione
```cpp
#include <vector>

std::vector<int> filtra_pari(const std::vector<int> &v) {
    std::vector<int> risultato;
    for (int x : v) {
        if (x % 2 == 0) {
            risultato.push_back(x);
        }
    }
    return risultato;
}
```
