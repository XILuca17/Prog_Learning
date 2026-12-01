---
title: String e StringBuilder
type: code
xp: 30
---

# Spiegazione
In Java le `String` sono **immutabili**: ogni metodo che sembra modificarle ne crea una nuova.

| Metodo | Esempio | Risultato |
|---|---|---|
| `length()` | `"drago".length()` | `5` |
| `charAt(i)` | `"drago".charAt(0)` | `'d'` |
| `substring(a, b)` | `"drago".substring(1, 3)` | `"ra"` |
| `indexOf(s)` | `"drago".indexOf("go")` | `3` |
| `toUpperCase()` | `"ciao".toUpperCase()` | `"CIAO"` |
| `trim()` / `strip()` | `"  x ".strip()` | `"x"` |
| `split(regex)` | `"a,b".split(",")` | `["a", "b"]` |
| `replace(a, b)` | `"aia".replace("a", "o")` | `"oio"` |
| `String.join(sep, ...)` | `String.join("-", "a", "b")` | `"a-b"` |

Attenzione: le stringhe si confrontano con **`equals`**, non con `==` (che confronta gli indirizzi degli oggetti)!

Per costruire una stringa pezzo per pezzo in un ciclo si usa `StringBuilder`, che evita di creare tante stringhe intermedie:

```java
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 3; i++) sb.append(i).append(";");
String s = sb.toString();   // "0;1;2;"
sb.reverse();               // inverte
```

# Esempio
```java
static boolean iniziaConVocale(String s) {
    return !s.isEmpty() && "aeiou".indexOf(Character.toLowerCase(s.charAt(0))) >= 0;
}
```

# Esercizio
Nella classe `Testi` scrivi i metodi statici:

1. `palindroma(String s)` → vera se la stringa letta al contrario è uguale (ignora maiuscole e spazi)
2. `iniziali(String frase)` → le iniziali maiuscole delle parole (`"ciao bel mondo"` → `"CBM"`)
3. `censura(String testo, String parola)` → sostituisce ogni occorrenza della parola con tanti `*` quante sono le sue lettere

# Codice
```java
class Testi {
    // scrivi qui
}
```

# Test
```java
eq("palindroma", Testi.palindroma("I topi non avevano nipoti"), true);
eq("non palindroma", Testi.palindroma("Pixel"), false);
eq("iniziali", Testi.iniziali("ciao bel mondo"), "CBM");
eq("iniziali spazi", Testi.iniziali("  uno   due "), "UD");
eq("censura", Testi.censura("il bug e un altro bug", "bug"), "il *** e un altro ***");
```

# Suggerimenti
1. Pulisci la stringa con `s.replace(" ", "").toLowerCase()` e confrontala con `new StringBuilder(pulita).reverse().toString()` usando `equals`.
2. Per le iniziali: `frase.strip().split("\\s+")` divide sugli spazi multipli.
3. `"*".repeat(parola.length())` crea gli asterischi.

# Soluzione
```java
class Testi {
    static boolean palindroma(String s) {
        String pulita = s.replace(" ", "").toLowerCase();
        return pulita.equals(new StringBuilder(pulita).reverse().toString());
    }

    static String iniziali(String frase) {
        StringBuilder sb = new StringBuilder();
        for (String p : frase.strip().split("\\s+")) {
            if (!p.isEmpty()) sb.append(Character.toUpperCase(p.charAt(0)));
        }
        return sb.toString();
    }

    static String censura(String testo, String parola) {
        return testo.replace(parola, "*".repeat(parola.length()));
    }
}
```
