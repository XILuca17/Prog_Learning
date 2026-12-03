---
title: "Dizionari: std::map"
type: code
xp: 25
---

# Spiegazione
`std::map` (da `<map>`) associa chiavi e valori, **ordinati per chiave**:

```cpp
std::map<std::string, int> prezzi = {{"spada", 50}};
prezzi["arco"] = 70;           // aggiunge o modifica
prezzi.count("mela")           // 0: non c'è
for (const auto &[nome, p] : prezzi) {
    std::cout << nome << ": " << p << '\n';   // in ordine alfabetico
}
```

Attenzione: leggere `prezzi["mela"]` la **crea** con valore 0! Per controllare si usa `count` o `find`.

# Esempio
```cpp
std::map<std::string, std::string> capitali = {{"Italia", "Roma"}};
std::cout << capitali["Italia"] << '\n';
```

# Esercizio
Scrivi `int prezzo(const std::map<std::string, int> &listino, const std::string &oggetto)`: il prezzo oppure -1 se manca. (Con un `const map` si usa `find` o `at`.)

# Codice
```cpp
#include <iostream>
#include <map>
#include <string>

int prezzo(const std::map<std::string, int> &listino, const std::string &oggetto) {
    // scrivi qui
    return 0;
}

int main() {
    std::cout << prezzo({{"spada", 50}}, "spada") << '\n';
    return 0;
}
```

# Test
```cpp
std::map<std::string, int> l = {{"spada", 50}, {"sasso", 0}};
eq("presente", prezzo(l, "spada"), 50);
eq("gratis", prezzo(l, "sasso"), 0);
eq("assente", prezzo(l, "arco"), -1);
eq("non creato", l.size(), size_t(2));
```

# Suggerimenti
1. `auto it = listino.find(oggetto);`
2. Se `it == listino.end()` non c'è; altrimenti il valore è `it->second`.

# Soluzione
```cpp
#include <iostream>
#include <map>
#include <string>

int prezzo(const std::map<std::string, int> &listino, const std::string &oggetto) {
    auto it = listino.find(oggetto);
    if (it == listino.end()) return -1;
    return it->second;
}

int main() {
    std::cout << prezzo({{"spada", 50}}, "spada") << '\n';
    return 0;
}
```
