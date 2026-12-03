---
title: "Dizionari: HashMap"
type: code
xp: 25
---

# Spiegazione
Una `Map` associa chiavi e valori:

```java
Map<String, Integer> prezzi = new HashMap<>();
prezzi.put("spada", 50);
prezzi.get("spada")          // 50
prezzi.get("arco")           // null: non c'è
prezzi.containsKey("arco")   // false
prezzi.size()
```

# Esempio
```java
Map<String, String> capitali = new HashMap<>();
capitali.put("Italia", "Roma");
System.out.println(capitali.get("Italia"));
```

# Esercizio
Nella classe `Mappe` completa `drago()`: crea una mappa con `"vita"` → 100 e `"forza"` → 12, togli 30 alla vita, aggiungi `"livello"` → 5 e restituiscila.

# Codice
```java
import java.util.*;

class Mappe {
    static Map<String, Integer> drago() {
        // scrivi qui
        return null;
    }
}
```

# Test
```java
eq("drago", Mappe.drago(), Map.of("vita", 70, "forza", 12, "livello", 5));
```

# Suggerimenti
1. `put` aggiunge o sostituisce.
2. `d.put("vita", d.get("vita") - 30);`

# Soluzione
```java
import java.util.*;

class Mappe {
    static Map<String, Integer> drago() {
        Map<String, Integer> d = new HashMap<>();
        d.put("vita", 100);
        d.put("forza", 12);
        d.put("vita", d.get("vita") - 30);
        d.put("livello", 5);
        return d;
    }
}
```
