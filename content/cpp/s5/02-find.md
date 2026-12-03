---
title: "Cercare: find"
type: code
xp: 25
---

# Spiegazione
`s.find(x)` restituisce la posizione della prima occorrenza, oppure la costante speciale `std::string::npos` se non c'è:

```cpp
std::string s = "banana";
s.find("nan")              // 2
s.find("x") == std::string::npos   // true
s.find('a', 2)             // 3 (cerca da 2 in poi)
```

# Esempio
```cpp
std::string f = "il drago rosso";
if (f.find("drago") != std::string::npos) std::cout << "trovato\n";
```

# Esercizio
Scrivi `int conta(const std::string &testo, const std::string &parola)`: quante volte compare `parola` (anche sovrapposta: in `"aaa"` la parola `"aa"` compare 2 volte).

# Codice
```cpp
#include <iostream>
#include <string>

int conta(const std::string &testo, const std::string &parola) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << conta("banana", "an") << '\n';
    return 0;
}
```

# Test
```cpp
eq("an", conta("banana", "an"), 2);
eq("sovrapposte", conta("aaa", "aa"), 2);
eq("nessuna", conta("ciao", "x"), 0);
```

# Suggerimenti
1. Un ciclo che continua finché `find` non dà `npos`.
2. La ricerca successiva parte da `pos + 1`.

# Soluzione
```cpp
#include <iostream>
#include <string>

int conta(const std::string &testo, const std::string &parola) {
    int n = 0;
    std::size_t pos = testo.find(parola);
    while (pos != std::string::npos) {
        n++;
        pos = testo.find(parola, pos + 1);
    }
    return n;
}

int main() {
    std::cout << conta("banana", "an") << '\n';
    return 0;
}
```
