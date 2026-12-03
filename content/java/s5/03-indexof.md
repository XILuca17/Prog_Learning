---
title: "Cercare: indexOf e contains"
type: code
xp: 25
---

# Spiegazione
```java
"banana".indexOf("nan")      // 2
"banana".indexOf("x")        // -1 (non c'è)
"banana".indexOf('a', 2)     // 3 (cerca da 2 in poi)
"banana".contains("ana")     // true
"banana".replace("a", "o")   // "bonono"
```

# Esempio
```java
String f = "il drago rosso";
System.out.println(f.contains("drago") + " " + f.indexOf("rosso"));
```

# Esercizio
Nella classe `Testi` completa `conta(String testo, String parola)`: quante volte compare `parola` (anche sovrapposta).

# Codice
```java
class Testi {
    static int conta(String testo, String parola) {
        // scrivi qui
        return -1;
    }
}
```

# Test
```java
eq("an", Testi.conta("banana", "an"), 2);
eq("sovrapposte", Testi.conta("aaa", "aa"), 2);
eq("nessuna", Testi.conta("ciao", "x"), 0);
```

# Suggerimenti
1. Un ciclo finché `indexOf` non dà -1.
2. Riparti da `pos + 1`.

# Soluzione
```java
class Testi {
    static int conta(String testo, String parola) {
        int n = 0;
        int pos = testo.indexOf(parola);
        while (pos != -1) {
            n++;
            pos = testo.indexOf(parola, pos + 1);
        }
        return n;
    }
}
```
