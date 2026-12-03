---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
```cpp
if (voto >= 9) return "ottimo";
else if (voto >= 6) return "sufficiente";
return "insufficiente";
```

# Esempio
```cpp
int t = 18;
if (t > 25) std::cout << "caldo\n";
else if (t > 15) std::cout << "mite\n";
else std::cout << "freddo\n";
```

# Esercizio
Completa `std::string rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```cpp
#include <iostream>
#include <string>

std::string rango(int punti) {
    // scrivi qui
    return "";
}

int main() {
    std::cout << rango(75) << '\n';
    return 0;
}
```

# Test
```cpp
eq("95", rango(95), std::string("oro"));
eq("70", rango(70), std::string("argento"));
eq("55", rango(55), std::string("bronzo"));
eq("10", rango(10), std::string("nessuno"));
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. L'ultimo `return` copre il resto.

# Soluzione
```cpp
#include <iostream>
#include <string>

std::string rango(int punti) {
    if (punti >= 90) return "oro";
    else if (punti >= 70) return "argento";
    else if (punti >= 50) return "bronzo";
    return "nessuno";
}

int main() {
    std::cout << rango(75) << '\n';
    return 0;
}
```
