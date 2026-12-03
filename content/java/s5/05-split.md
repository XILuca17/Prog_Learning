---
title: "Spezzare e unire: split e join"
type: code
xp: 25
---

# Spiegazione
- `s.split(" ")` spezza in un array di `String`; `split("\\s+")` spezza su uno o più spazi
- `String.join("-", parti)` unisce

```java
String[] p = "a,b,c".split(",");
String.join(" / ", p)   // "a / b / c"
```

Attenzione: se la stringa inizia con spazi, `split` dà prima una parola vuota: meglio fare `strip()` prima.

# Esempio
```java
String[] p = "rosso verde blu".split(" ");
System.out.println(p.length + " " + String.join("+", p));
```

# Esercizio
Nella classe `Testi` completa `slug(String titolo)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).

# Codice
```java
class Testi {
    static String slug(String titolo) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
eq("titolo", Testi.slug("  Il Drago  Rosso "), "il-drago-rosso");
eq("una parola", Testi.slug("Pixel"), "pixel");
```

# Suggerimenti
1. Prima `strip()` e `toLowerCase()`.
2. `split("\\s+")` e poi `String.join("-", ...)`.

# Soluzione
```java
class Testi {
    static String slug(String titolo) {
        return String.join("-", titolo.strip().toLowerCase().split("\\s+"));
    }
}
```
