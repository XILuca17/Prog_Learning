---
title: "Raggruppare: group_by"
type: code
xp: 25
---

# Spiegazione
`group_by` divide gli elementi in un hash secondo un criterio:

```ruby
%w[re elfo su orco].group_by(&:length)
# { 2 => ["re", "su"], 4 => ["elfo", "orco"] }
```

# Esempio
```ruby
p (1..6).group_by(&:even?)[true]
```

# Esercizio
Definisci `per_iniziale(nomi)`: un hash iniziale → nomi con quell'iniziale.

# Codice
```ruby
def per_iniziale(nomi)
  # scrivi qui
end
```

# Test
```ruby
eq("gruppi", per_iniziale(%w[Ada Bob Alan]), { "A" => %w[Ada Alan], "B" => ["Bob"] })
```

# Suggerimenti
1. `group_by { |n| n[0] }`
2. L'ordine degli elementi resta quello originale.

# Soluzione
```ruby
def per_iniziale(nomi)
  nomi.group_by { |n| n[0] }
end
```
