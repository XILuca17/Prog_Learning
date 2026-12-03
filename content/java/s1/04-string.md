---
title: "Testo: String"
type: code
xp: 25
---

# Spiegazione
Le `String` si uniscono con `+` e hanno tanti metodi. `String.format` usa dei segnaposto come `%d` (intero), `%s` (testo) e `%.2f` (2 decimali):

```java
String s = "Pixel" + "Code";
s.length()                        // 9
s.toUpperCase()                   // "PIXELCODE"
String.format("%s lv%d", "Ada", 7)   // "Ada lv7"
```

# Esempio
```java
String nome = "Luna";
System.out.println(String.format("%s ha %.1f punti", nome, 9.25));
```

# Esercizio
Nella classe `Schede` completa `scheda(String nome, int livello, double oro)` → ad esempio `"Luna lv4 - 12.50 oro"`.

# Codice
```java
class Schede {
    static String scheda(String nome, int livello, double oro) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
eq("Luna", Schede.scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro");
eq("Bob", Schede.scheda("Bob", 10, 3), "Bob lv10 - 3.00 oro");
```

# Suggerimenti
1. `String.format("%s lv%d - %.2f oro", nome, livello, oro)`
2. `%.2f` dà sempre due decimali.

# Soluzione
```java
class Schede {
    static String scheda(String nome, int livello, double oro) {
        return String.format("%s lv%d - %.2f oro", nome, livello, oro);
    }
}
```
