---
title: "Lavorare sui caratteri"
type: code
xp: 25
---

# Spiegazione
Un range-for su una stringa dà i suoi caratteri (`char`). Le funzioni di `<cctype>` li riconoscono e trasformano: `std::isdigit`, `std::isalpha`, `std::toupper`, `std::tolower`. Con `char &` si modificano sul posto:

```cpp
std::string s = "ciao";
for (char &c : s) c = std::toupper(c);   // "CIAO"
```

# Esempio
```cpp
std::string s = "R2-D2";
int cifre = 0;
for (char c : s) if (std::isdigit(c)) cifre++;
std::cout << cifre << '\n';
```

# Esercizio
Scrivi `std::string titolo(std::string s)`: maiuscola la prima lettera di ogni parola, minuscole le altre (`"il DRAGO rosso"` → `"Il Drago Rosso"`).

# Codice
```cpp
#include <cctype>
#include <iostream>
#include <string>

std::string titolo(std::string s) {
    // scrivi qui
    return s;
}

int main() {
    std::cout << titolo("il DRAGO rosso") << '\n';
    return 0;
}
```

# Test
```cpp
eq("frase", titolo("il DRAGO rosso"), std::string("Il Drago Rosso"));
eq("spazi", titolo("  bit  farm"), std::string("  Bit  Farm"));
```

# Suggerimenti
1. Una variabile `inizio` dice se sei all'inizio di una parola.
2. Il parametro è una copia: puoi modificarlo e restituirlo.

# Soluzione
```cpp
#include <cctype>
#include <iostream>
#include <string>

std::string titolo(std::string s) {
    bool inizio = true;
    for (char &c : s) {
        if (c == ' ') {
            inizio = true;
        } else {
            c = inizio ? std::toupper(c) : std::tolower(c);
            inizio = false;
        }
    }
    return s;
}

int main() {
    std::cout << titolo("il DRAGO rosso") << '\n';
    return 0;
}
```
