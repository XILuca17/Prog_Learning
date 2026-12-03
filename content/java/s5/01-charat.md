---
title: "Lettere e lunghezza"
type: code
xp: 25
---

# Spiegazione
```java
String s = "pixel";
s.length()          // 5
s.charAt(0)         // 'p' (un char)
s.substring(1, 4)   // "ixe" (da 1 incluso a 4 escluso)
s.substring(3)      // "el"
```

# Esempio
```java
String n = "Leonardo";
System.out.println(n.charAt(0) + " " + n.length());
```

# Esercizio
Nella classe `Testi` completa `codice(String nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```java
class Testi {
    static String codice(String nome) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
eq("Leonardo", Testi.codice("Leonardo"), "Leodo");
eq("Pixel", Testi.codice("Pixel"), "Pixel");
```

# Suggerimenti
1. Le prime 3: `nome.substring(0, 3)`.
2. Le ultime 2: `nome.substring(nome.length() - 2)`.

# Soluzione
```java
class Testi {
    static String codice(String nome) {
        return nome.substring(0, 3) + nome.substring(nome.length() - 2);
    }
}
```
