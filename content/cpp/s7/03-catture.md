---
title: "Catturare variabili"
type: code
xp: 25
---

# Spiegazione
Tra le quadre si indicano le variabili esterne che la lambda può usare (**cattura**): `[soglia]` per copia, `[&totale]` per riferimento (per modificarla), `[=]` o `[&]` per tutte.

```cpp
int soglia = 5;
auto grande = [soglia](int x) { return x > soglia; };

int totale = 0;
auto aggiungi = [&totale](int x) { totale += x; };
```

# Esempio
```cpp
int k = 3;
auto per_k = [k](int x) { return x * k; };
std::cout << per_k(4) << '\n';
```

# Esercizio
Scrivi `std::function<int(int)> moltiplicatore(int k)` che restituisce una lambda che moltiplica per k. (`std::function`, da `<functional>`, è il tipo di "una funzione da int a int".)

# Codice
```cpp
#include <functional>
#include <iostream>

std::function<int(int)> moltiplicatore(int k) {
    // scrivi qui
    return nullptr;
}

int main() {
    std::cout << "moltiplicatori\n";
    return 0;
}
```

# Test
```cpp
auto triplo = moltiplicatore(3);
eq("triplo", triplo(5), 15);
eq("doppio", moltiplicatore(2)(21), 42);
```

# Suggerimenti
1. `return [k](int x) { return x * k; };`
2. Senza `[k]` la lambda non vedrebbe `k`.

# Soluzione
```cpp
#include <functional>
#include <iostream>

std::function<int(int)> moltiplicatore(int k) {
    return [k](int x) { return x * k; };
}

int main() {
    std::cout << moltiplicatore(3)(5) << '\n';
    return 0;
}
```
