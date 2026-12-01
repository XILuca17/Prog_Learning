---
title: Metaprogrammazione
type: fill
xp: 35
---

# Spiegazione
Ruby permette al codice di **scrivere codice** mentre il programma gira:

- `send(:nome, args)` chiama un metodo il cui nome è in una variabile
- `respond_to?(:nome)` dice se un oggetto ha quel metodo
- `define_method(:nome) { ... }` crea un metodo
- `instance_variable_get(:@x)` / `instance_variable_set` leggono e scrivono variabili d'istanza
- `method_missing(nome, *args)` intercetta le chiamate a metodi inesistenti (da usare con cautela, insieme a `respond_to_missing?`)

È così che funzionano `attr_accessor` e molte magie di Ruby on Rails!

# Esempio
```ruby
class Robot
  %w[avanti indietro].each do |dir|
    define_method("vai_#{dir}") { "vado #{dir}" }
  end
end
puts Robot.new.vai_avanti   # vado avanti
```

# Esercizio
Completa la classe `Impostazioni`: per ogni opzione passata al costruttore crea automaticamente il metodo per leggerla e quello con il `?` che dice se è attiva; i metodi sconosciuti che finiscono con `=` impostano una nuova opzione.

# Codice
```ruby
class Impostazioni
  def initialize(opzioni)
    @valori = {}
    opzioni.each { |nome, valore| registra(nome, valore) }
  end

  def registra(nome, valore)
    @valori[nome.to_sym] = valore
    self.class.___(nome) { @valori[nome.to_sym] }
    self.class.define_method("#{nome}?") { !!@valori[nome.to_sym] }
  end

  def ___(metodo, *args)
    if metodo.to_s.end_with?("=")
      registra(metodo.to_s.chomp("="), args.first)
    else
      super
    end
  end

  def respond_to_missing?(metodo, privato = false)
    metodo.to_s.end_with?("=") || super
  end
end
```

# Test
```ruby
imp = Impostazioni.new(suono: true, volume: 7)
eq("lettura", imp.volume, 7)
eq("attivo?", imp.suono?, true)
imp.musica = false
eq("nuova opzione", imp.musica, false)
eq("musica?", imp.musica?, false)
check("respond_to?", imp.respond_to?(:tema=))
eq("send", imp.send(:volume), 7)
```

# Suggerimenti
1. Per creare un metodo dinamicamente si usa `define_method`.
2. Il metodo che intercetta le chiamate a metodi inesistenti si chiama `method_missing`.

# Soluzione
```ruby
class Impostazioni
  def initialize(opzioni)
    @valori = {}
    opzioni.each { |nome, valore| registra(nome, valore) }
  end

  def registra(nome, valore)
    @valori[nome.to_sym] = valore
    self.class.define_method(nome) { @valori[nome.to_sym] }
    self.class.define_method("#{nome}?") { !!@valori[nome.to_sym] }
  end

  def method_missing(metodo, *args)
    if metodo.to_s.end_with?("=")
      registra(metodo.to_s.chomp("="), args.first)
    else
      super
    end
  end

  def respond_to_missing?(metodo, privato = false)
    metodo.to_s.end_with?("=") || super
  end
end
```
