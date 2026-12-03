---
title: "Costruire testo: StringBuilder"
type: code
xp: 25
---

# Spiegazione
Le `String` non si possono modificare: ogni `+` ne crea una nuova. Per costruire un testo pezzo per pezzo si usa `StringBuilder`:

```java
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 3; i++) sb.append("ab");
sb.append('!');
sb.reverse();
String s = sb.toString();
```

# Esempio
```java
StringBuilder sb = new StringBuilder("pixel");
System.out.println(sb.reverse());
```

# Esercizio
Nella classe `Testi` completa `quadrato(int n)`: n righe di n `#` separate da `"\n"` (senza a capo finale), con uno `StringBuilder`.

# Codice
```java
class Testi {
    static String quadrato(int n) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
eq("2", Testi.quadrato(2), "##\n##");
eq("3", Testi.quadrato(3), "###\n###\n###");
eq("0", Testi.quadrato(0), "");
```

# Suggerimenti
1. `sb.append('#')` in un ciclo annidato.
2. Aggiungi `"\n"` solo tra le righe.

# Soluzione
```java
class Testi {
    static String quadrato(int n) {
        StringBuilder sb = new StringBuilder();
        for (int r = 0; r < n; r++) {
            if (r > 0) sb.append("\n");
            for (int c = 0; c < n; c++) sb.append('#');
        }
        return sb.toString();
    }
}
```
