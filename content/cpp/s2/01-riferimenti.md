---
title: Riferimenti e const
type: code
xp: 30
---

# Spiegazione
Un **riferimento** (`&`) è un altro nome per una variabile esistente. Rispetto ai puntatori del C è più comodo: non serve `*` né `->`, e non può essere nullo.

```cpp
void raddoppia(int& x) { x *= 2; }   // modifica l'originale
int n = 5;
raddoppia(n);                         // n vale 10
```

Tre modi di passare un parametro:

| Firma | Copia? | Può modificare? | Quando |
|---|---|---|---|
| `void f(std::string s)` | sì | solo la copia | tipi piccoli (int, double) |
| `void f(std::string& s)` | no | sì | quando la funzione deve cambiare l'argomento |
| `void f(const std::string& s)` | no | no | oggetti grandi da leggere soltanto |

`const std::string&` è il modo più comune di passare stringhe e vettori.

# Esempio
```cpp
int conta_vocali(const std::string& s) {
    int n = 0;
    for (char c : s) if (std::string("aeiou").find(c) != std::string::npos) n++;
    return n;
}
```

# Esercizio
Scrivi:

1. `void scambia(int& a, int& b)`
2. `void normalizza(std::vector<int>& v, int massimo)` → ogni valore maggiore di `massimo` diventa `massimo` (modifica il vettore)
3. `int piu_lunga(const std::vector<std::string>& parole)` → la lunghezza della parola più lunga (0 se vuoto)

# Codice
```cpp
#include <string>
#include <vector>

// scrivi qui

```

# Test
```cpp
int a = 1, b = 2;
scambia(a, b);
eq("a", a, 2);
eq("b", b, 1);
std::vector<int> v = {5, 120, 30, 999};
normalizza(v, 100);
eq("normalizzato", v, std::vector<int>{5, 100, 30, 100});
eq("più lunga", piu_lunga({"re", "drago", "elfo"}), 5);
eq("vuoto", piu_lunga({}), 0);
```

# Suggerimenti
1. `int t = a; a = b; b = t;` (oppure `std::swap(a, b)`)
2. Nel ciclo usa un riferimento per modificare gli elementi: `for (int& x : v) if (x > massimo) x = massimo;`
3. Scorri con `for (const auto& p : parole)` e confronta `p.size()`.

# Soluzione
```cpp
#include <string>
#include <vector>

void scambia(int& a, int& b) {
    int t = a;
    a = b;
    b = t;
}

void normalizza(std::vector<int>& v, int massimo) {
    for (int& x : v) {
        if (x > massimo) x = massimo;
    }
}

int piu_lunga(const std::vector<std::string>& parole) {
    int m = 0;
    for (const auto& p : parole) {
        if ((int)p.size() > m) m = (int)p.size();
    }
    return m;
}
```
