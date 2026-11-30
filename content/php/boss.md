---
title: "Boss: il forum della gilda"
type: boss
xp: 100
---

# Spiegazione
La gilda vuole un piccolo **forum**. Userai classi, array, funzioni per le stringhe e `array_filter`/`array_map`.

- `array_filter($a, fn($x) => condizione)` tiene gli elementi che rispettano la condizione
- `array_map(fn($x) => trasformazione, $a)` trasforma ogni elemento
- `array_values($a)` rinumera le chiavi da 0
- `implode(", ", $a)` unisce gli elementi in una stringa

# Esempio
```php
<?php
$n = [1, 2, 3, 4];
$pari = array_values(array_filter($n, fn($x) => $x % 2 == 0));
echo implode(",", $pari);   // 2,4
```

# Esercizio
Crea la classe `Forum` con:

1. `pubblica(string $autore, string $testo): int` → salva il messaggio e restituisce il suo numero (il primo è 1)
2. `messaggiDi(string $autore): array` → i testi dell'autore, in ordine
3. `censura(string $parola): int` → sostituisce la parola con asterischi della stessa lunghezza in **tutti** i messaggi (usa `str_ireplace`, che ignora le maiuscole) e restituisce quanti messaggi sono cambiati
4. `riassunto(): string` → `"N messaggi da M autori"`

# Codice
```php
<?php
class Forum {
    private array $messaggi = [];
}
```

# Test
```php
$f = new Forum();
eq("primo messaggio", $f->pubblica("Ada", "Ciao a tutti!"), 1);
eq("secondo messaggio", $f->pubblica("Bob", "Che noia questo drago"), 2);
$f->pubblica("Ada", "Il drago dorme");
eq("messaggi di Ada", $f->messaggiDi("Ada"), ["Ciao a tutti!", "Il drago dorme"]);
eq("nessun messaggio", $f->messaggiDi("Zed"), []);
eq("censura", $f->censura("drago"), 2);
eq("testo censurato", $f->messaggiDi("Bob"), ["Che noia questo *****"]);
eq("riassunto", $f->riassunto(), "3 messaggi da 2 autori");
```

# Suggerimenti
1. Salva ogni messaggio come array: `["autore" => $autore, "testo" => $testo]`; il numero è `count($this->messaggi)`.
2. In `censura` scorri i messaggi **per riferimento** (`foreach ($this->messaggi as &$m)`) e confronta il testo prima e dopo `str_ireplace($parola, str_repeat("*", strlen($parola)), ...)`.
3. Per contare gli autori diversi: `count(array_unique(array_column($this->messaggi, "autore")))`.

# Soluzione
```php
<?php
class Forum {
    private array $messaggi = [];

    public function pubblica(string $autore, string $testo): int {
        $this->messaggi[] = ["autore" => $autore, "testo" => $testo];
        return count($this->messaggi);
    }

    public function messaggiDi(string $autore): array {
        $suoi = array_filter($this->messaggi, fn($m) => $m["autore"] === $autore);
        return array_values(array_map(fn($m) => $m["testo"], $suoi));
    }

    public function censura(string $parola): int {
        $cambiati = 0;
        foreach ($this->messaggi as &$m) {
            $nuovo = str_ireplace($parola, str_repeat("*", strlen($parola)), $m["testo"]);
            if ($nuovo !== $m["testo"]) {
                $m["testo"] = $nuovo;
                $cambiati++;
            }
        }
        unset($m);
        return $cambiati;
    }

    public function riassunto(): string {
        $autori = count(array_unique(array_column($this->messaggi, "autore")));
        return count($this->messaggi) . " messaggi da $autori autori";
    }
}
```
