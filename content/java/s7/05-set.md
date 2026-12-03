---
title: "Insiemi: Set"
type: code
xp: 25
---

# Spiegazione
Un `Set` non ha doppioni. `HashSet` è veloce; `TreeSet` li tiene in ordine.

```java
Set<String> visti = new HashSet<>();
visti.add("a");
visti.add("a");     // ignorato
visti.contains("a") // true
Set<Integer> ordinati = new TreeSet<>(List.of(3, 1, 2));   // [1, 2, 3]
```

# Esempio
```java
Set<Character> l = new TreeSet<>();
for (char c : "mamma".toCharArray()) l.add(c);
System.out.println(l);
```

# Esercizio
Nella classe `Mappe` completa `primoRipetuto(List<String> v)`: il primo elemento che compare per la seconda volta, oppure `null`.

# Codice
```java
import java.util.*;

class Mappe {
    static String primoRipetuto(List<String> v) {
        // scrivi qui
        return "";
    }
}
```

# Test
```java
eq("ripetuto", Mappe.primoRipetuto(List.of("a", "b", "c", "b", "a")), "b");
eq("nessuno", Mappe.primoRipetuto(List.of("x", "y")), null);
```

# Suggerimenti
1. `visti.add(x)` restituisce `false` se c'era già!
2. Altrimenti `return null;`

# Soluzione
```java
import java.util.*;

class Mappe {
    static String primoRipetuto(List<String> v) {
        Set<String> visti = new HashSet<>();
        for (String x : v) {
            if (!visti.add(x)) return x;
        }
        return null;
    }
}
```
