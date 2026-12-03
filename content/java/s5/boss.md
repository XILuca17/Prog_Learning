---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

# Esempio
```java
public class Main {
    public static void main(String[] args) {
        // scrivi qui
    }
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```java
class Scriba {
    // scrivi qui i metodi static
}
```

# Fase 1
Nella classe `Scriba` scrivi `static String acronimo(String frase)`: le iniziali maiuscole.

# Test 1
```java
eq("PNG", Scriba.acronimo("portable network graphics"), "PNG");
eq("spazi", Scriba.acronimo("  ciao  mondo "), "CM");
```

# Suggerimenti 1
1. `frase.strip().split("\\s+")`
2. Uno `StringBuilder` con `Character.toUpperCase(p.charAt(0))`.

# Fase 2
Aggiungi `static boolean palindroma(String s)` (ignora spazi e maiuscole).

# Test 2
```java
eq("Anna", Scriba.palindroma("Anna"), true);
eq("frase", Scriba.palindroma("I topi non avevano nipoti"), true);
eq("no", Scriba.palindroma("pixel"), false);
```

# Suggerimenti 2
1. `s.replace(" ", "").toLowerCase()`
2. Confrontala con `new StringBuilder(p).reverse().toString()` usando `equals`.

# Fase 3
Aggiungi `static String censura(String frase, String parola)`: ogni occorrenza diventa tanti `*`.

# Test 3
```java
eq("bug", Scriba.censura("un bug e un altro bug", "bug"), "un *** e un altro ***");
eq("niente", Scriba.censura("tutto ok", "bug"), "tutto ok");
```

# Suggerimenti 3
1. `"*".repeat(parola.length())`
2. `frase.replace(parola, ...)`

# Suggerimenti
1. `frase.strip().split("\\s+")`
2. Uno `StringBuilder` con `Character.toUpperCase(p.charAt(0))`.

# Soluzione
```java
class Scriba {
    static String acronimo(String frase) {
        StringBuilder sb = new StringBuilder();
        for (String p : frase.strip().split("\\s+")) {
            if (!p.isEmpty()) sb.append(Character.toUpperCase(p.charAt(0)));
        }
        return sb.toString();
    }

    static boolean palindroma(String s) {
        String p = s.replace(" ", "").toLowerCase();
        return p.equals(new StringBuilder(p).reverse().toString());
    }

    static String censura(String frase, String parola) {
        return frase.replace(parola, "*".repeat(parola.length()));
    }
}
```
