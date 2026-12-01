---
title: Ordinare array associativi
type: order
xp: 30
---

# Spiegazione
PHP ha molte funzioni di ordinamento, che lavorano **sul posto** (modificano l'array) e restituiscono `true`:

| Funzione | Ordina per | Mantiene le chiavi |
|---|---|---|
| `sort` / `rsort` | valore | no |
| `asort` / `arsort` | valore | sì |
| `ksort` / `krsort` | chiave | sì |
| `usort` | funzione personalizzata | no |
| `uasort` | funzione personalizzata | sì |

Con l'operatore `<=>` e gli array si può ordinare per più criteri: `[$b["punti"], $a["nome"]] <=> [$a["punti"], $b["nome"]]`.

# Esempio
```php
<?php
$eta = ["Ada" => 36, "Bob" => 12];
asort($eta);   // ["Bob" => 12, "Ada" => 36]
```

# Esercizio
Riordina le righe di `classifica($punti)`: riceve un array `nome => punti` e restituisce le righe `"1. Ada (90)"`, dai punti più alti, a parità in ordine alfabetico.

# Codice
```php
<?php
function classifica(array $punti): array {
    $nomi = array_keys($punti);
    usort($nomi, fn($a, $b) => [$punti[$b], $a] <=> [$punti[$a], $b]);
    $righe = [];
    foreach ($nomi as $i => $nome) {
        $righe[] = ($i + 1) . ". $nome ({$punti[$nome]})";
    }
    return $righe;
}
```

# Test
```php
eq("classifica", classifica(["Bob" => 70, "Ada" => 90, "Cid" => 90]), ["1. Ada (90)", "2. Cid (90)", "3. Bob (70)"]);
eq("vuota", classifica([]), []);
```

# Suggerimenti
1. Prima si prendono i nomi e si ordinano, poi si prepara l'array delle righe.
2. Il `foreach` contiene una sola riga che aggiunge il testo.
3. Il `return` viene dopo il ciclo.

# Soluzione
```php
<?php
function classifica(array $punti): array {
    $nomi = array_keys($punti);
    usort($nomi, fn($a, $b) => [$punti[$b], $a] <=> [$punti[$a], $b]);
    $righe = [];
    foreach ($nomi as $i => $nome) {
        $righe[] = ($i + 1) . ". $nome ({$punti[$nome]})";
    }
    return $righe;
}
```
