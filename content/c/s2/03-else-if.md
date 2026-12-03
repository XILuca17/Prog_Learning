---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
`else if` aggiunge altri casi, controllati in ordine. Una funzione può anche restituire un testo: il tipo è `const char *` (lo capirai bene con i puntatori).

```c
const char *giudizio(int voto) {
    if (voto >= 9) return "ottimo";
    else if (voto >= 6) return "sufficiente";
    return "insufficiente";
}
```

# Esempio
```c
int t = 18;
if (t > 25) printf("caldo\n");
else if (t > 15) printf("mite\n");
else printf("freddo\n");
```

# Esercizio
Completa `const char *rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```c
#include <stdio.h>

const char *rango(int punti) {
    // scrivi qui
    return "";
}

int main(void) {
    printf("%s\n", rango(75));
    return 0;
}
```

# Test
```c
eq_str("95", rango(95), "oro");
eq_str("70", rango(70), "argento");
eq_str("55", rango(55), "bronzo");
eq_str("10", rango(10), "nessuno");
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. Con una sola istruzione le graffe si possono omettere.

# Soluzione
```c
#include <stdio.h>

const char *rango(int punti) {
    if (punti >= 90) return "oro";
    else if (punti >= 70) return "argento";
    else if (punti >= 50) return "bronzo";
    return "nessuno";
}

int main(void) {
    printf("%s\n", rango(75));
    return 0;
}
```
