---
title: std::string
type: predict
xp: 20
---

# Spiegazione
`std::string` è una stringa "intelligente": sa quanto è lunga e cresce da sola.

```cpp
#include <string>
std::string s = "pixel";
s += "art";            // "pixelart"
s.size();              // 8
s[0];                  // 'p'
s.substr(0, 5);        // "pixel" (da posizione 0, 5 caratteri)
s.find("art");         // 5 (posizione dove inizia)
```

Le stringhe si confrontano con `==` e si uniscono con `+`.

# Esempio
```cpp
std::string nome = "Ada";
std::string saluto = "Ciao, " + nome + "!";
std::cout << saluto << " (" << saluto.size() << ")\n";
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```cpp
#include <iostream>
#include <string>

int main() {
    std::string s = "drago";
    std::cout << s.size() << "\n";
    s += "ne";
    std::cout << s << "\n";
    std::cout << s.substr(1, 3) << "\n";
    std::cout << s.find("one") << "\n";
    std::cout << (s[0] == 'd') << "\n";
    return 0;
}
```

# Suggerimenti
1. "drago" ha 5 lettere; dopo `+=` diventa "dragone".
2. `substr(1, 3)` parte dalla posizione 1 (la seconda lettera) e prende 3 caratteri.
3. In "dragone" la sottostringa "one" inizia alla posizione 4. Un confronto vero stampato con cout dà `1`.

# Soluzione
```
5
dragone
rag
4
1
```
