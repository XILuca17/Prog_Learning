---
title: Sicurezza web
type: bug
xp: 35
---

# Spiegazione
PHP vive sul web, quindi la sicurezza è fondamentale. Le regole d'oro:

1. **Mai fidarsi dell'input**: tutto ciò che arriva da utenti (form, URL, cookie) può essere malevolo
2. **XSS**: prima di stampare in HTML un testo dell'utente, va "neutralizzato" con `htmlspecialchars($s, ENT_QUOTES)`, che trasforma `<` in `&lt;` e così via
3. **SQL injection**: mai incollare input nelle query! Si usano le **query preparate** (PDO: `$stmt = $pdo->prepare("SELECT * FROM utenti WHERE email = ?"); $stmt->execute([$email]);`)
4. **Password**: mai salvarle in chiaro. Si usano `password_hash($pw, PASSWORD_DEFAULT)` e `password_verify($pw, $hash)`
5. confronti stretti `===` per evitare conversioni a sorpresa

# Esempio
```php
<?php
$commento = '<script>alert("ciao")</script>';
echo htmlspecialchars($commento, ENT_QUOTES);
// &lt;script&gt;alert(&quot;ciao&quot;)&lt;/script&gt;
```

# Esercizio
Questo piccolo sistema di registrazione ha tre problemi di sicurezza: stampa il nome senza proteggerlo, salva la password in chiaro e controlla la password con un confronto debole. Correggili.

# Codice
```php
<?php
function benvenuto(string $nome): string {
    return "<p>Ciao $nome!</p>";
}

function registra(string $password): string {
    return $password;
}

function accedi(string $password, string $salvata): bool {
    return $password == $salvata;
}
```

# Test
```php
eq("html protetto", benvenuto('<b>Ada</b>'), "<p>Ciao &lt;b&gt;Ada&lt;/b&gt;!</p>");
eq("apici protetti", benvenuto("O'Neil"), "<p>Ciao O&#039;Neil!</p>");
$h = registra("segreta123");
check("password non in chiaro", $h !== "segreta123" && password_get_info($h)["algo"] !== null, "usa password_hash");
eq("accesso giusto", accedi("segreta123", $h), true);
eq("accesso sbagliato", accedi("sbagliata", $h), false);
```

# Suggerimenti
1. In `benvenuto` usa `htmlspecialchars($nome, ENT_QUOTES)` prima di inserire il nome.
2. In `registra` restituisci `password_hash($password, PASSWORD_DEFAULT)`.
3. In `accedi` usa `password_verify($password, $salvata)`.

# Soluzione
```php
<?php
function benvenuto(string $nome): string {
    $sicuro = htmlspecialchars($nome, ENT_QUOTES);
    return "<p>Ciao $sicuro!</p>";
}

function registra(string $password): string {
    return password_hash($password, PASSWORD_DEFAULT);
}

function accedi(string $password, string $salvata): bool {
    return password_verify($password, $salvata);
}
```
