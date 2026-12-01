---
title: Move semantics
type: predict
xp: 40
---

# Spiegazione
Copiare un oggetto grande (un vector con un milione di elementi) costa. Spesso però l'originale **non serve più**: allora si può **spostare** (move) il contenuto, rubando il buffer interno invece di duplicarlo.

```cpp
std::vector<int> a(1000000, 7);
std::vector<int> b = std::move(a);   // nessuna copia: b prende il buffer, a resta vuoto (ma valido)
```

- `std::move(x)` non sposta nulla da solo: trasforma `x` in un **rvalue** (`T&&`), segnalando "puoi rubarmi le risorse"
- i temporanei (es. il risultato di una funzione) sono già rvalue e vengono spostati automaticamente
- una classe può definire il costruttore di spostamento `T(T&& o) noexcept`
- dopo un move, l'oggetto di partenza è in uno stato "valido ma non specificato": non fare affidamento sul suo contenuto

# Esempio
```cpp
std::vector<std::string> nomi;
std::string s = "un nome molto lungo...";
nomi.push_back(std::move(s));   // sposta, non copia
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```cpp
#include <iostream>
#include <string>
#include <utility>
#include <vector>

struct Pacco {
    std::string nome;
    Pacco(std::string n) : nome(std::move(n)) { std::cout << "crea " << nome << "\n"; }
    Pacco(const Pacco& o) : nome(o.nome) { std::cout << "copia " << nome << "\n"; }
    Pacco(Pacco&& o) noexcept : nome(std::move(o.nome)) { std::cout << "sposta " << nome << "\n"; }
};

int main() {
    Pacco a("A");
    Pacco b = a;
    Pacco c = std::move(a);
    std::cout << "a vuoto: " << a.nome.empty() << "\n";
    std::vector<Pacco> v;
    v.reserve(4);
    v.push_back(b);
    v.push_back(Pacco("T"));
    v.emplace_back("E");
    std::cout << v.size() << "\n";
    return 0;
}
```

# Suggerimenti
1. `Pacco b = a;` copia, `std::move(a)` sposta e lascia vuota la stringa di `a`.
2. `push_back(b)` copia `b`; `push_back(Pacco("T"))` crea un temporaneo e poi lo sposta.
3. `emplace_back("E")` costruisce l'oggetto direttamente dentro il vector: solo "crea".

# Soluzione
```
crea A
copia A
sposta A
a vuoto: 1
copia A
crea T
sposta T
crea E
3
```
