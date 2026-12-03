---
title: "Caratteri e numeri"
type: code
xp: 25
---

# Spiegazione
- `Character.isDigit(c)`, `Character.isLetter(c)`, `Character.toUpperCase(c)`
- `Integer.parseInt("42")` → 42 (lancia `NumberFormatException` se non è un numero)
- `String.valueOf(7)` → `"7"`

```java
for (char c : s.toCharArray()) {
    if (Character.isDigit(c)) ...
}
```

# Esempio
```java
int n = Integer.parseInt("12");
System.out.println(n * 2 + " " + Character.isLetter('x'));
```

# Esercizio
Nella classe `Testi` completa `sommaCifre(String s)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4). `c - '0'` dà il valore di una cifra.

# Codice
```java
class Testi {
    static int sommaCifre(String s) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("R2-D2", Testi.sommaCifre("R2-D2"), 4);
eq("data", Testi.sommaCifre("3/12"), 6);
eq("nessuna", Testi.sommaCifre("ciao"), 0);
```

# Suggerimenti
1. `for (char c : s.toCharArray())`
2. `t += c - '0';`

# Soluzione
```java
class Testi {
    static int sommaCifre(String s) {
        int t = 0;
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) t += c - '0';
        }
        return t;
    }
}
```
