---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
```java
if (voto >= 9) return "ottimo";
else if (voto >= 6) return "sufficiente";
return "insufficiente";
```

# Esempio
```java
int t = 18;
if (t > 25) System.out.println("caldo");
else if (t > 15) System.out.println("mite");
else System.out.println("freddo");
```

# Esercizio
Nella classe `Regole` completa `rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```java
class Regole {
    static String rango(int punti) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
eq("95", Regole.rango(95), "oro");
eq("70", Regole.rango(70), "argento");
eq("55", Regole.rango(55), "bronzo");
eq("10", Regole.rango(10), "nessuno");
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. L'ultimo `return` copre il resto.

# Soluzione
```java
class Regole {
    static String rango(int punti) {
        if (punti >= 90) return "oro";
        else if (punti >= 70) return "argento";
        else if (punti >= 50) return "bronzo";
        return "nessuno";
    }
}
```
