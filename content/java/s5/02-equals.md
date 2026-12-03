---
title: "Confrontare stringhe: equals"
type: code
xp: 25
---

# Spiegazione
**Attenzione**: con le stringhe `==` controlla se sono lo *stesso oggetto*, non se hanno lo stesso testo! Si usa sempre `equals` (o `equalsIgnoreCase` per ignorare le maiuscole).

```java
String a = "ciao";
String b = new String("ciao");
a == b             // false!
a.equals(b)        // true
"Ciao".equalsIgnoreCase("CIAO")   // true
```

# Esempio
```java
String s = "drago";
System.out.println(s.equals("drago") + " " + s.compareTo("elfo"));
```

# Esercizio
Nella classe `Testi` completa `stessaParola(String a, String b)`: vero se sono uguali ignorando maiuscole e spazi ai lati (`strip()`).

# Codice
```java
class Testi {
    static boolean stessaParola(String a, String b) {
        // scrivi qui
        return a == b;
    }
}
```

# Test
```java
eq("maiuscole", Testi.stessaParola("Drago", "DRAGO"), true);
eq("spazi", Testi.stessaParola("  elfo ", "Elfo"), true);
eq("diverse", Testi.stessaParola("orco", "orchi"), false);
eq("oggetti diversi", Testi.stessaParola(new String("re"), "re"), true);
```

# Suggerimenti
1. `a.strip()` toglie gli spazi ai lati.
2. `equalsIgnoreCase`

# Soluzione
```java
class Testi {
    static boolean stessaParola(String a, String b) {
        return a.strip().equalsIgnoreCase(b.strip());
    }
}
```
