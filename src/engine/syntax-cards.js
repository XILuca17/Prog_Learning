// Schede di sintassi della Volpe: per ogni linguaggio, gli argomenti principali con un esempio
// generico (volutamente diverso dagli esercizi). Viene scelta la scheda più vicina alla lezione.

const TOPICS = {
  variabili: ['variabil', 'tipo', 'tipi', 'costant', 'let ', 'var ', 'val '],
  condizioni: ['condizion', 'if', 'else', 'switch', 'match', 'case', 'when'],
  cicli: ['cicl', 'for', 'while', 'loop', 'range', 'ripet', 'each'],
  funzioni: ['funzion', 'def ', 'func', 'fn ', 'metod', 'return', 'lambda', 'parametr'],
  liste: ['list', 'array', 'vector', 'slice', 'tupl', 'vettor', 'elenc'],
  mappe: ['dizionar', 'map', 'dict', 'hash', 'insiem', 'set', 'chiav'],
  classi: ['class', 'oggett', 'struct', 'record', 'interfac', 'trait', 'protocol', 'eredit'],
  stringhe: ['string', 'testo', 'caratter', 'format', 'interpol'],
  errori: ['errore', 'eccezion', 'exception', 'try', 'catch', 'result', 'optional', 'nil', 'null'],
};

const C = (title, topic, code) => ({ title, topic, code });

const CARDS = {
  python: [
    C('variabili e tipi', 'variabili', 'eta = 30\nnome = "Lia"\naltezza = 1.65\nattivo = True\nprint(type(altezza))  # <class \'float\'>'),
    C('if / elif / else', 'condizioni', 'temperatura = 18\nif temperatura > 25:\n    print("caldo")\nelif temperatura > 15:\n    print("mite")\nelse:\n    print("freddo")'),
    C('cicli for e while', 'cicli', 'for i in range(1, 4):\n    print("giro", i)\n\nconto = 3\nwhile conto > 0:\n    conto -= 1'),
    C('funzioni', 'funzioni', 'def area_triangolo(base, altezza=2):\n    return base * altezza / 2\n\nprint(area_triangolo(6))       # 6.0\nraddoppia = lambda x: x * 2'),
    C('liste', 'liste', 'frutti = ["mela", "kiwi"]\nfrutti.append("pera")\nprint(frutti[0], frutti[-1], len(frutti))\nquadrati = [n * n for n in range(4)]'),
    C('dizionari e set', 'mappe', 'capitali = {"Italia": "Roma"}\ncapitali["Francia"] = "Parigi"\nfor paese, citta in capitali.items():\n    print(paese, citta)\nunici = set([1, 1, 2])  # {1, 2}'),
    C('classi', 'classi', 'class Lampada:\n    def __init__(self, colore):\n        self.colore = colore\n        self.accesa = False\n\n    def accendi(self):\n        self.accesa = True'),
    C('stringhe', 'stringhe', 'citta = "torino"\nprint(citta.upper(), citta[0:3], len(citta))\nprint(f"Benvenuti a {citta.title()}!")\nparole = "a b c".split()'),
    C('gestire gli errori', 'errori', 'try:\n    numero = int("abc")\nexcept ValueError as e:\n    print("non è un numero:", e)\nfinally:\n    print("fatto")'),
  ],
  javascript: [
    C('variabili', 'variabili', 'const nome = "Lia";\nlet punti = 0;\npunti += 10;\nconsole.log(typeof punti); // "number"'),
    C('if / else e switch', 'condizioni', 'const ora = 14;\nif (ora < 12) console.log("mattina");\nelse if (ora < 18) console.log("pomeriggio");\nelse console.log("sera");'),
    C('cicli', 'cicli', 'for (let i = 0; i < 3; i++) console.log(i);\nfor (const lettera of "ciao") console.log(lettera);\nlet n = 3;\nwhile (n > 0) n--;'),
    C('funzioni e arrow function', 'funzioni', 'function saluta(nome = "amico") {\n  return `Ciao ${nome}`;\n}\nconst triplo = (x) => x * 3;'),
    C('array', 'liste', 'const numeri = [4, 8, 15];\nnumeri.push(16);\nconst pari = numeri.filter((n) => n % 2 === 0);\nconst doppi = numeri.map((n) => n * 2);'),
    C('oggetti e Map', 'mappe', 'const libro = { titolo: "Dune", pagine: 600 };\nconsole.log(libro.titolo, Object.keys(libro));\nconst voti = new Map([["Lia", 8]]);\nvoti.set("Bo", 7);'),
    C('classi', 'classi', 'class Contatore {\n  #valore = 0;\n  incrementa() { this.#valore++; return this; }\n  get valore() { return this.#valore; }\n}'),
    C('stringhe', 'stringhe', 'const s = "Pixel Art";\nconsole.log(s.toUpperCase(), s.slice(0, 5), s.includes("Art"));\nconsole.log(`lunghezza: ${s.length}`);'),
    C('try / catch', 'errori', 'try {\n  JSON.parse("{rotto");\n} catch (e) {\n  console.log("JSON non valido:", e.message);\n}'),
  ],
  typescript: [
    C('tipi base', 'variabili', 'let titolo: string = "Mappa";\nlet livello: number = 3;\nlet attivo: boolean = true;\nlet id: string | number = 42;'),
    C('condizioni e narrowing', 'condizioni', 'function lunghezza(x: string | string[]): number {\n  if (typeof x === "string") return x.length;\n  return x.length;\n}'),
    C('cicli tipizzati', 'cicli', 'const prezzi: number[] = [3, 5];\nlet totale = 0;\nfor (const p of prezzi) totale += p;'),
    C('funzioni tipizzate', 'funzioni', 'function somma(a: number, b = 0): number {\n  return a + b;\n}\nconst formatta = (n: number): string => n.toFixed(2);'),
    C('array e tuple', 'liste', 'const nomi: string[] = ["Lia", "Bo"];\nconst punto: [number, number] = [3, 4];\nconst sola: readonly number[] = [1, 2];'),
    C('Record e Map', 'mappe', 'const stock: Record<string, number> = { mele: 3 };\nconst cache = new Map<string, boolean>();\ncache.set("ok", true);'),
    C('interfacce e classi', 'classi', 'interface Forma { area(): number }\nclass Quadrato implements Forma {\n  constructor(private lato: number) {}\n  area() { return this.lato ** 2; }\n}'),
    C('template string', 'stringhe', 'const nome: string = "Lia";\nconst msg = `Ciao ${nome.toUpperCase()}!`;'),
    C('tipi opzionali', 'errori', 'function trova(id: number): string | undefined {\n  return id === 1 ? "uno" : undefined;\n}\nconst r = trova(2) ?? "nessuno";'),
  ],
  htmlcss: [
    C('struttura di una pagina', 'variabili', '<header>\n  <h1>Il mio sito</h1>\n  <nav><a href="#chi">Chi sono</a></nav>\n</header>\n<main>\n  <p>Benvenuto!</p>\n</main>'),
    C('liste', 'liste', '<ul>\n  <li>Pane</li>\n  <li>Latte</li>\n</ul>\n<ol>\n  <li>Primo</li>\n</ol>'),
    C('tabelle', 'mappe', '<table>\n  <tr><th>Nome</th><th>Età</th></tr>\n  <tr><td>Lia</td><td>12</td></tr>\n</table>'),
    C('form', 'funzioni', '<form>\n  <label for="email">Email</label>\n  <input id="email" type="email" required>\n  <button>Invia</button>\n</form>'),
    C('selettori CSS', 'classi', '.card { padding: 8px; }\n#titolo { color: teal; }\nnav a:hover { text-decoration: underline; }\nul > li:first-child { font-weight: bold; }'),
    C('flexbox', 'cicli', '.barra {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n  gap: 12px;\n}'),
    C('grid', 'condizioni', '.galleria {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n  gap: 10px;\n}'),
    C('testo e colori', 'stringhe', 'p {\n  font-family: Georgia, serif;\n  font-size: 1.1rem;\n  color: #333;\n  line-height: 1.5;\n}'),
    C('media query', 'errori', '@media (max-width: 600px) {\n  .galleria { grid-template-columns: 1fr; }\n}'),
  ],
  sql: [
    C('SELECT e WHERE', 'variabili', "SELECT nome, prezzo\nFROM prodotti\nWHERE prezzo < 10 AND categoria = 'frutta';"),
    C('ORDER BY e LIMIT', 'liste', 'SELECT titolo, anno\nFROM film\nORDER BY anno DESC\nLIMIT 3;'),
    C('GROUP BY e HAVING', 'mappe', 'SELECT reparto, COUNT(*) AS persone, AVG(stipendio)\nFROM dipendenti\nGROUP BY reparto\nHAVING COUNT(*) > 2;'),
    C('JOIN', 'classi', 'SELECT o.id, c.nome\nFROM ordini o\nJOIN clienti c ON c.id = o.cliente_id;'),
    C('CASE', 'condizioni', "SELECT nome,\n  CASE WHEN voto >= 6 THEN 'promosso' ELSE 'rimandato' END AS esito\nFROM studenti;"),
    C('INSERT, UPDATE, DELETE', 'funzioni', "INSERT INTO animali (nome, specie) VALUES ('Fufi', 'gatto');\nUPDATE animali SET specie = 'tigre' WHERE nome = 'Fufi';\nDELETE FROM animali WHERE id = 9;"),
    C('CREATE TABLE', 'cicli', 'CREATE TABLE libri (\n  id INTEGER PRIMARY KEY,\n  titolo TEXT NOT NULL,\n  pagine INTEGER CHECK (pagine > 0)\n);'),
    C('funzioni sulle stringhe', 'stringhe', "SELECT UPPER(nome), LENGTH(nome), nome || ' !' \nFROM utenti\nWHERE nome LIKE 'A%';"),
    C('valori NULL', 'errori', "SELECT nome, COALESCE(telefono, 'n.d.')\nFROM contatti\nWHERE email IS NULL;"),
  ],
  c: [
    C('variabili e tipi', 'variabili', 'int anni = 12;\ndouble media = 7.5;\nchar iniziale = \'L\';\nconst int MAX = 100;'),
    C('if e switch', 'condizioni', 'if (x > 0) printf("positivo\\n");\nelse printf("non positivo\\n");\nswitch (scelta) {\n    case 1: printf("uno\\n"); break;\n    default: printf("altro\\n");\n}'),
    C('cicli', 'cicli', 'for (int i = 0; i < 5; i++) printf("%d ", i);\nint n = 3;\nwhile (n-- > 0) printf("*");'),
    C('funzioni', 'funzioni', 'double media(int a, int b) {\n    return (a + b) / 2.0;\n}\nvoid azzera(int *p) { *p = 0; }'),
    C('array', 'liste', 'int voti[4] = {6, 7, 8, 9};\nint n = sizeof(voti) / sizeof(voti[0]);\nfor (int i = 0; i < n; i++) printf("%d\\n", voti[i]);'),
    C('struct', 'classi', 'typedef struct {\n    char nome[20];\n    int eta;\n} Persona;\nPersona p = {"Lia", 12};\nprintf("%s\\n", p.nome);'),
    C('stringhe', 'stringhe', '#include <string.h>\nchar s[32] = "ciao";\nstrcat(s, " mondo");\nprintf("%s ha %zu caratteri\\n", s, strlen(s));'),
    C('memoria dinamica', 'mappe', 'int *v = malloc(10 * sizeof(int));\nif (v == NULL) return 1;\nv[0] = 42;\nfree(v);'),
    C('codici di errore', 'errori', 'int apri(const char *nome) {\n    if (nome == NULL) return -1;   // errore\n    return 0;                      // ok\n}'),
  ],
  cpp: [
    C('variabili e auto', 'variabili', 'int vite = 3;\ndouble velocita = 2.5;\nauto nome = std::string("Lia");\nconst int LIMITE = 10;'),
    C('if e switch', 'condizioni', 'if (punti >= 100) std::cout << "livello su\\n";\nelse std::cout << "continua\\n";'),
    C('cicli', 'cicli', 'for (int i = 0; i < 3; i++) std::cout << i;\nstd::vector<int> v{1, 2, 3};\nfor (int x : v) std::cout << x;'),
    C('funzioni e riferimenti', 'funzioni', 'int quadrato(int x) { return x * x; }\nvoid incrementa(int& x) { x++; }\nauto somma = [](int a, int b) { return a + b; };'),
    C('vector', 'liste', 'std::vector<std::string> nomi{"Lia", "Bo"};\nnomi.push_back("Eva");\nstd::sort(nomi.begin(), nomi.end());'),
    C('map e set', 'mappe', 'std::map<std::string, int> eta{{"Lia", 12}};\neta["Bo"] = 10;\nfor (const auto& [nome, anni] : eta) std::cout << nome << anni;'),
    C('classi', 'classi', 'class Conto {\npublic:\n    explicit Conto(int saldo) : saldo(saldo) {}\n    int get() const { return saldo; }\nprivate:\n    int saldo;\n};'),
    C('std::string', 'stringhe', 'std::string s = "pixel";\ns += " art";\nstd::cout << s.size() << s.substr(0, 5) << s.find("art");'),
    C('optional', 'errori', 'std::optional<int> trova(int x) {\n    if (x > 0) return x;\n    return std::nullopt;\n}\nint v = trova(-1).value_or(0);'),
  ],
  csharp: [
    C('variabili', 'variabili', 'int livello = 2;\ndouble prezzo = 9.99;\nvar nome = "Lia";\nconst int Max = 5;'),
    C('if e switch', 'condizioni', 'string giudizio = voto switch {\n    >= 9 => "ottimo",\n    >= 6 => "sufficiente",\n    _ => "insufficiente"\n};'),
    C('cicli', 'cicli', 'for (int i = 0; i < 3; i++) Console.WriteLine(i);\nforeach (var c in "ciao") Console.Write(c);'),
    C('metodi', 'funzioni', 'static int Somma(int a, int b = 0) => a + b;\nstatic bool ProvaDividi(int a, int b, out int q) { q = b == 0 ? 0 : a / b; return b != 0; }'),
    C('List e LINQ', 'liste', 'var numeri = new List<int> { 5, 2, 8 };\nnumeri.Add(1);\nvar grandi = numeri.Where(n => n > 3).OrderBy(n => n).ToList();'),
    C('Dictionary', 'mappe', 'var stock = new Dictionary<string, int> { ["mele"] = 3 };\nif (stock.TryGetValue("pere", out var q)) Console.WriteLine(q);'),
    C('classi e proprietà', 'classi', 'class Gatto {\n    public string Nome { get; }\n    public Gatto(string nome) => Nome = nome;\n    public override string ToString() => $"Gatto {Nome}";\n}'),
    C('stringhe', 'stringhe', 'string s = "Pixel";\nConsole.WriteLine($"{s.ToUpper()} ha {s.Length} lettere");\nvar parti = "a,b".Split(\',\');'),
    C('eccezioni', 'errori', 'try {\n    int n = int.Parse("x");\n} catch (FormatException e) {\n    Console.WriteLine(e.Message);\n}'),
  ],
  java: [
    C('variabili', 'variabili', 'int livello = 2;\ndouble prezzo = 9.99;\nString nome = "Lia";\nfinal int MAX = 5;\nvar elenco = new ArrayList<String>();'),
    C('if e switch', 'condizioni', 'String fascia = switch (eta / 10) {\n    case 0 -> "bambino";\n    case 1 -> "ragazzo";\n    default -> "adulto";\n};'),
    C('cicli', 'cicli', 'for (int i = 0; i < 3; i++) System.out.println(i);\nfor (String s : List.of("a", "b")) System.out.println(s);'),
    C('metodi', 'funzioni', 'static int quadrato(int x) {\n    return x * x;\n}\nFunction<Integer, Integer> doppio = x -> x * 2;'),
    C('ArrayList', 'liste', 'List<String> frutti = new ArrayList<>();\nfrutti.add("mela");\nfrutti.add("kiwi");\nCollections.sort(frutti);\nSystem.out.println(frutti.get(0));'),
    C('HashMap', 'mappe', 'Map<String, Integer> voti = new HashMap<>();\nvoti.put("Lia", 8);\nint v = voti.getOrDefault("Bo", 0);'),
    C('classi', 'classi', 'class Cane {\n    private final String nome;\n    Cane(String nome) { this.nome = nome; }\n    String verso() { return nome + " fa bau"; }\n}'),
    C('stringhe', 'stringhe', 'String s = "Pixel";\nSystem.out.println(s.toUpperCase() + " " + s.length());\nStringBuilder sb = new StringBuilder("ab").reverse();'),
    C('eccezioni', 'errori', 'try {\n    int n = Integer.parseInt("x");\n} catch (NumberFormatException e) {\n    System.out.println("non valido");\n}'),
  ],
  go: [
    C('variabili', 'variabili', 'var vite int = 3\nnome := "Lia"\nconst Max = 10\nfmt.Println(nome, vite, Max)'),
    C('if e switch', 'condizioni', 'if n := len(nome); n > 3 {\n\tfmt.Println("lungo")\n}\nswitch giorno {\ncase "sab", "dom":\n\tfmt.Println("weekend")\ndefault:\n\tfmt.Println("feriale")\n}'),
    C('cicli', 'cicli', 'for i := 0; i < 3; i++ {\n\tfmt.Println(i)\n}\nfor i, v := range []string{"a", "b"} {\n\tfmt.Println(i, v)\n}'),
    C('funzioni', 'funzioni', 'func dividi(a, b int) (int, error) {\n\tif b == 0 {\n\t\treturn 0, errors.New("divisione per zero")\n\t}\n\treturn a / b, nil\n}'),
    C('slice', 'liste', 'numeri := []int{4, 8}\nnumeri = append(numeri, 15)\nfmt.Println(numeri[1:], len(numeri))'),
    C('map', 'mappe', 'eta := map[string]int{"Lia": 12}\neta["Bo"] = 10\nif v, ok := eta["Eva"]; ok {\n\tfmt.Println(v)\n}'),
    C('struct e metodi', 'classi', 'type Rettangolo struct{ L, H float64 }\n\nfunc (r Rettangolo) Area() float64 { return r.L * r.H }'),
    C('stringhe', 'stringhe', 's := "pixel art"\nfmt.Println(strings.ToUpper(s), strings.Contains(s, "art"))\nmsg := fmt.Sprintf("%s ha %d byte", s, len(s))'),
    C('errori', 'errori', 'n, err := strconv.Atoi("x")\nif err != nil {\n\tfmt.Println("errore:", err)\n\treturn\n}\nfmt.Println(n)'),
  ],
  rust: [
    C('variabili', 'variabili', 'let vite = 3;\nlet mut punti = 0;\npunti += 10;\nconst MAX: u32 = 100;'),
    C('if e match', 'condizioni', 'let fascia = match eta {\n    0..=12 => "bambino",\n    13..=19 => "ragazzo",\n    _ => "adulto",\n};'),
    C('cicli', 'cicli', 'for i in 0..3 {\n    println!("{}", i);\n}\nlet mut n = 3;\nwhile n > 0 { n -= 1; }'),
    C('funzioni', 'funzioni', 'fn area(base: f64, altezza: f64) -> f64 {\n    base * altezza / 2.0\n}\nlet doppio = |x: i32| x * 2;'),
    C('Vec', 'liste', 'let mut v = vec![4, 8];\nv.push(15);\nlet pari: Vec<i32> = v.iter().filter(|x| *x % 2 == 0).cloned().collect();'),
    C('HashMap', 'mappe', 'use std::collections::HashMap;\nlet mut eta = HashMap::new();\neta.insert("Lia", 12);\n*eta.entry("Bo").or_insert(0) += 1;'),
    C('struct e impl', 'classi', 'struct Punto { x: i32, y: i32 }\nimpl Punto {\n    fn somma(&self) -> i32 { self.x + self.y }\n}'),
    C('String', 'stringhe', 'let mut s = String::from("pixel");\ns.push_str(" art");\nprintln!("{} ha {} byte", s.to_uppercase(), s.len());'),
    C('Option e Result', 'errori', 'let n: Result<i32, _> = "42".parse::<i32>();\nmatch n {\n    Ok(v) => println!("{}", v),\n    Err(e) => println!("errore: {}", e),\n}'),
  ],
  php: [
    C('variabili', 'variabili', '$nome = "Lia";\n$eta = 12;\n$prezzo = 9.5;\nvar_dump($eta);'),
    C('if e match', 'condizioni', '$esito = match (true) {\n    $voto >= 6 => "promosso",\n    default => "rimandato",\n};'),
    C('cicli', 'cicli', 'for ($i = 0; $i < 3; $i++) echo $i;\nforeach (["a", "b"] as $i => $v) echo "$i:$v ";'),
    C('funzioni', 'funzioni', 'function saluta(string $nome = "amico"): string {\n    return "Ciao $nome";\n}\n$triplo = fn($x) => $x * 3;'),
    C('array', 'liste', '$frutti = ["mela", "kiwi"];\n$frutti[] = "pera";\necho count($frutti);\n$lunghi = array_filter($frutti, fn($f) => strlen($f) > 4);'),
    C('array associativi', 'mappe', '$capitali = ["Italia" => "Roma"];\n$capitali["Spagna"] = "Madrid";\nforeach ($capitali as $paese => $citta) echo "$paese: $citta\\n";'),
    C('classi', 'classi', 'class Gatto {\n    public function __construct(private string $nome) {}\n    public function verso(): string { return "{$this->nome}: miao"; }\n}'),
    C('stringhe', 'stringhe', '$s = "pixel art";\necho strtoupper($s), strlen($s), str_contains($s, "art");\necho sprintf("%05.1f", 3.14159);'),
    C('eccezioni', 'errori', 'try {\n    throw new InvalidArgumentException("valore errato");\n} catch (InvalidArgumentException $e) {\n    echo $e->getMessage();\n}'),
  ],
  ruby: [
    C('variabili', 'variabili', 'nome = "Lia"\neta = 12\nMAX = 100\nputs eta.class # Integer'),
    C('if e case', 'condizioni', 'fascia = case eta\n         when 0..12 then "bambino"\n         when 13..19 then "ragazzo"\n         else "adulto"\n         end'),
    C('cicli e iteratori', 'cicli', '3.times { |i| puts i }\n[10, 20].each_with_index { |v, i| puts "#{i}: #{v}" }\n(1..3).each { |n| print n }'),
    C('metodi e blocchi', 'funzioni', 'def saluta(nome = "amico")\n  "Ciao #{nome}"\nend\ndoppio = ->(x) { x * 2 }'),
    C('array', 'liste', 'frutti = %w[mela kiwi]\nfrutti << "pera"\nputs frutti.map(&:upcase).inspect\nputs frutti.select { |f| f.size > 4 }.inspect'),
    C('hash', 'mappe', 'eta = { "Lia" => 12, bo: 10 }\neta[:eva] = 9\neta.each { |k, v| puts "#{k} ha #{v} anni" }'),
    C('classi', 'classi', 'class Gatto\n  attr_reader :nome\n  def initialize(nome)\n    @nome = nome\n  end\n  def to_s = "Gatto #{nome}"\nend'),
    C('stringhe', 'stringhe', 's = "pixel art"\nputs s.upcase, s.length, s.include?("art")\nputs "#{s.capitalize}!"'),
    C('eccezioni', 'errori', 'begin\n  Integer("x")\nrescue ArgumentError => e\n  puts "errore: #{e.message}"\nensure\n  puts "fatto"\nend'),
  ],
  swift: [
    C('variabili', 'variabili', 'let nome = "Lia"\nvar punti = 0\npunti += 10\nlet prezzo: Double = 9.5'),
    C('if e switch', 'condizioni', 'switch voto {\ncase 9...10: print("ottimo")\ncase 6..<9: print("bene")\ndefault: print("insufficiente")\n}'),
    C('cicli', 'cicli', 'for i in 0..<3 { print(i) }\nfor (i, v) in ["a", "b"].enumerated() { print(i, v) }\nvar n = 3\nwhile n > 0 { n -= 1 }'),
    C('funzioni e closure', 'funzioni', 'func area(base: Double, altezza: Double = 1) -> Double {\n    base * altezza / 2\n}\nlet doppio = { (x: Int) in x * 2 }'),
    C('array', 'liste', 'var numeri = [4, 8]\nnumeri.append(15)\nlet pari = numeri.filter { $0 % 2 == 0 }\nprint(numeri.count, pari)'),
    C('dizionari', 'mappe', 'var eta = ["Lia": 12]\neta["Bo"] = 10\nfor (nome, anni) in eta { print(nome, anni) }\nlet x = eta["Eva", default: 0]'),
    C('struct e classi', 'classi', 'struct Punto {\n    var x: Int, y: Int\n    func somma() -> Int { x + y }\n}\nlet p = Punto(x: 1, y: 2)'),
    C('stringhe', 'stringhe', 'let s = "pixel art"\nprint(s.uppercased(), s.count, s.contains("art"))\nprint("Ciao \\(s)!")'),
    C('optional', 'errori', 'let numero = Int("x")       // Int? = nil\nif let n = numero {\n    print(n)\n} else {\n    print("non valido")\n}\nlet v = numero ?? 0'),
  ],
  kotlin: [
    C('variabili', 'variabili', 'val nome = "Lia"\nvar punti = 0\npunti += 10\nval prezzo: Double = 9.5'),
    C('if e when', 'condizioni', 'val fascia = when (eta) {\n    in 0..12 -> "bambino"\n    in 13..19 -> "ragazzo"\n    else -> "adulto"\n}'),
    C('cicli', 'cicli', 'for (i in 0 until 3) println(i)\nfor ((i, v) in listOf("a", "b").withIndex()) println("$i $v")\nrepeat(2) { println("ciao") }'),
    C('funzioni e lambda', 'funzioni', 'fun area(base: Double, altezza: Double = 1.0) = base * altezza / 2\nval doppio = { x: Int -> x * 2 }'),
    C('liste', 'liste', 'val numeri = mutableListOf(4, 8)\nnumeri.add(15)\nval pari = numeri.filter { it % 2 == 0 }\nprintln(numeri.size)'),
    C('mappe', 'mappe', 'val eta = mutableMapOf("Lia" to 12)\neta["Bo"] = 10\nfor ((nome, anni) in eta) println("$nome $anni")\nval x = eta.getOrDefault("Eva", 0)'),
    C('classi e data class', 'classi', 'data class Punto(val x: Int, val y: Int) {\n    fun somma() = x + y\n}\nval p = Punto(1, 2).copy(y = 5)'),
    C('stringhe', 'stringhe', 'val s = "pixel art"\nprintln("${s.uppercase()} ha ${s.length} lettere")\nprintln(s.split(" "))'),
    C('null safety', 'errori', 'val n: Int? = "x".toIntOrNull()\nprintln(n ?: 0)\nprintln(n?.plus(1))'),
  ],
  bash: [
    C('variabili', 'variabili', 'nome="Lia"\neta=12\necho "Ciao $nome, hai $eta anni"\nfile_count=$(ls | wc -l)'),
    C('if e test', 'condizioni', 'if [ "$eta" -ge 18 ]; then\n  echo "maggiorenne"\nelif [ -f config.txt ]; then\n  echo "c\'è il file"\nelse\n  echo "altro"\nfi'),
    C('cicli', 'cicli', 'for f in *.txt; do\n  echo "file: $f"\ndone\nn=3\nwhile [ $n -gt 0 ]; do n=$((n - 1)); done'),
    C('funzioni', 'funzioni', 'saluta() {\n  local nome="${1:-amico}"\n  echo "Ciao $nome"\n}\nsaluta Lia'),
    C('array', 'liste', 'frutti=(mela kiwi)\nfrutti+=(pera)\necho "${frutti[0]} ${#frutti[@]}"\nfor f in "${frutti[@]}"; do echo "$f"; done'),
    C('array associativi', 'mappe', 'declare -A eta\neta[Lia]=12\neta[Bo]=10\nfor k in "${!eta[@]}"; do echo "$k ${eta[$k]}"; done'),
    C('pipe e filtri', 'classi', 'cat dati.txt | grep "errore" | sort | uniq -c\ncut -d, -f2 voti.csv | sort -n | tail -1'),
    C('stringhe', 'stringhe', 's="pixel art"\necho "${#s} ${s^^} ${s:0:5}"\necho "${s/art/code}"'),
    C('codici di uscita', 'errori', 'if ! cp a.txt b.txt; then\n  echo "copia fallita" >&2\n  exit 1\nfi\necho "ultimo codice: $?"'),
  ],
};

/** Sceglie la scheda più pertinente: conta le parole chiave dell'argomento nel testo della lezione. */
export function pickSyntaxCard(language, text) {
  const cards = CARDS[language];
  if (!cards) return null;
  const t = String(text || '').toLowerCase();
  let best = cards[0];
  let bestScore = -1;
  for (const card of cards) {
    const score = (TOPICS[card.topic] || []).reduce((s, k) => s + t.split(k).length - 1, 0);
    if (score > bestScore) {
      best = card;
      bestScore = score;
    }
  }
  return best;
}

export const SYNTAX_LANGUAGES = Object.keys(CARDS);
