---
title: Stringhe e regex
type: code
xp: 30
---

# Spiegazione
Ruby è famoso per la comodità con il testo. Le regex si scrivono tra barre `/.../`:

```ruby
"tel: 333-1234" =~ /\d{3}-\d{4}/        # posizione della prima corrispondenza (5)
"a1b22c333".scan(/\d+/)                  # ["1", "22", "333"]
"ciao mondo".gsub(/o/, "0")              # "cia0 m0nd0"
"2026-12-01".match(/(?<anno>\d+)-(?<mese>\d+)/)[:anno]   # "2026"
"Mario Rossi".sub(/(\w+) (\w+)/, '\2 \1') # "Rossi Mario"
```

Altri metodi utili: `split`, `strip`, `center`, `ljust`, `start_with?`, `end_with?`, `tr` (sostituisce caratteri), `squeeze` (toglie i doppioni), `each_char`, `chars`.

# Esempio
```ruby
parole = "Il gatto, il cane e IL topo".downcase.scan(/\w+/)
p parole.tally["il"]   # 3
```

# Esercizio
Scrivi:

1. `snake_case(testo)` → da `"NomeUtente"` a `"nome_utente"`
2. `hashtag(testo)` → l'array degli hashtag senza il `#` (es. `"#ruby e #codice"` → `["ruby", "codice"]`)
3. `maschera_email(email)` → tiene la prima lettera del nome, sostituisce il resto del nome con `*` e lascia il dominio (es. `"ada@pixel.it"` → `"a**@pixel.it"`)

# Codice
```ruby
def snake_case(testo)
end

def hashtag(testo)
end

def maschera_email(email)
end
```

# Test
```ruby
eq("snake", snake_case("NomeUtente"), "nome_utente")
eq("snake lungo", snake_case("PrimoLivelloBoss"), "primo_livello_boss")
eq("hashtag", hashtag("Oggi #ruby e #codice!"), ["ruby", "codice"])
eq("nessun hashtag", hashtag("niente"), [])
eq("email", maschera_email("ada@pixel.it"), "a**@pixel.it")
eq("email lunga", maschera_email("linus.t@mail.com"), "l******@mail.com")
```

# Suggerimenti
1. Inserisci `_` prima di ogni maiuscola che non sta all'inizio: `testo.gsub(/(?<!^)([A-Z])/, '_\1').downcase`.
2. `testo.scan(/#(\w+)/).flatten` (con un gruppo, `scan` restituisce array di array).
3. Dividi con `nome, dominio = email.split("@")` e ricomponi con `nome[0] + "*" * (nome.length - 1)`.

# Soluzione
```ruby
def snake_case(testo)
  testo.gsub(/(?<!^)([A-Z])/, '_\1').downcase
end

def hashtag(testo)
  testo.scan(/#(\w+)/).flatten
end

def maschera_email(email)
  nome, dominio = email.split("@")
  "#{nome[0]}#{"*" * (nome.length - 1)}@#{dominio}"
end
```
