---
title: "Scegliere tra tanti: switch"
type: code
xp: 25
---

# Spiegazione
Lo `switch` moderno usa le frecce `->` e può **restituire un valore**. Niente `break` da ricordare:

```java
String tipo = switch (giorno) {
    case 6, 7 -> "weekend";
    case 1 -> "lunedì";
    default -> "feriale";
};
```

Funziona anche con le `String`.

# Esempio
```java
int voto = 7;
String g = switch (voto) {
    case 9, 10 -> "ottimo";
    case 6, 7, 8 -> "buono";
    default -> "da rifare";
};
System.out.println(g);
```

# Esercizio
Nella classe `Regole` completa `valore(String rarita)` con uno `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.

# Codice
```java
class Regole {
    static int valore(String rarita) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("comune", Regole.valore("comune"), 1);
eq("raro", Regole.valore("raro"), 5);
eq("leggendario", Regole.valore("leggendario"), 20);
eq("altro", Regole.valore("boh"), 0);
```

# Suggerimenti
1. `return switch (rarita) { ... };`
2. Più valori nello stesso `case`, separati da virgola.

# Soluzione
```java
class Regole {
    static int valore(String rarita) {
        return switch (rarita) {
            case "comune" -> 1;
            case "raro" -> 5;
            case "epico", "leggendario" -> 20;
            default -> 0;
        };
    }
}
```
