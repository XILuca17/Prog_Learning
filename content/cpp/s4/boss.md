---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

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
#include <vector>

// scrivi qui le funzioni

int main() {
    std::cout << "alchimia\n";
    return 0;
}
```

# Fase 1
Scrivi `double converti(double gradi, char verso = 'F')`: se verso è `'F'` da Celsius a Fahrenheit (× 9 / 5 + 32), se è `'C'` il contrario.

# Test 1
```cpp
eq("37 C", converti(37), 98.6);
eq("212 F", converti(212, 'C'), 100.0);
```

# Suggerimenti 1
1. Un `if` sul verso.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Fase 2
Scrivi `void min_max(const std::vector<int> &v, int &min, int &max)` (v non vuoto).

# Test 2
```cpp
int lo = 0, hi = 0;
min_max({3, 9, 1, 7}, lo, hi);
eq("minimo", lo, 1);
eq("massimo", hi, 9);
```

# Suggerimenti 2
1. Parti da `min = max = v[0];`
2. I riferimenti scrivono nelle variabili di chi chiama.

# Fase 3
Scrivi `int mcd(int a, int b)` ricorsiva (Euclide).

# Test 3
```cpp
eq("12 e 18", mcd(12, 18), 6);
eq("17 e 5", mcd(17, 5), 1);
eq("con 0", mcd(7, 0), 7);
```

# Suggerimenti 3
1. Caso base `b == 0`.
2. `return mcd(b, a % b);`

# Suggerimenti
1. Un `if` sul verso.
2. Il contrario: `(gradi - 32) * 5 / 9`.

# Soluzione
```cpp
#include <iostream>
#include <vector>

double converti(double gradi, char verso = 'F') {
    if (verso == 'F') return gradi * 9 / 5 + 32;
    return (gradi - 32) * 5 / 9;
}

void min_max(const std::vector<int> &v, int &min, int &max) {
    min = max = v[0];
    for (int x : v) {
        if (x < min) min = x;
        if (x > max) max = x;
    }
}

int mcd(int a, int b) {
    if (b == 0) return a;
    return mcd(b, a % b);
}

int main() {
    std::cout << mcd(12, 18) << '\n';
    return 0;
}
```
