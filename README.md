# T3-align

Allineamento della Tavola 3 della tesi di dottorato di Marta Tamborini
(*Mediazione algoritmica, eguaglianza e linguaggio. Rendere verificabile la tutela
antidiscriminatoria nella progettazione dell'IA*, Università degli Studi di Milano, cap. V, Sez. II)
a due risorse codificate:

- **LKIF-Core** (ESTRELLA, v1.1; CC BY 4.0) per il livello concettuale:
  fonte, espressione, norma, qualificazione, ente pubblico, modificazione;
- **LegalRuleML Core Specification 1.0** (OASIS Standard, 30 agosto 2021) per il livello
  delle regole: statement prescrittivi e costitutivi, specificazioni deontiche con
  destinatario primario e parte correlata, eccezioni con prevalenza (*Override*), riparazione.

Il modulo non è un'ontologia del diritto antidiscriminatorio. Rende verificabile la
rappresentazione proposta nella tesi: i predicati della Tavola 3 restano come etichette,
mentre classi e relazioni sono ancorate ai concetti dei due modelli e sottoposte agli
assiomi che ne derivano.

## Contenuto

| Percorso | Contenuto |
|---|---|
| `ontology/t3-align.ttl` | Classi e relazioni della Tavola 3, ancoraggi, disgiunzioni, asserzioni qualificate |
| `ontology/lrml-mm-subset.ttl` | Classi e proprietà del metamodello LegalRuleML usate, ridichiarate in OWL 2 con gli IRI ufficiali |
| `data/casi.ttl` | Fonti, tipizzazione deontica dei nuclei di tutela, casi *Coleman*, *Test-Achats*, *Parris* |
| `queries/*.rq` | Sette *competency questions* in SPARQL |
| `tests/neg_*.ttl` | Test negativi: ciascuno deve rendere il modello incoerente |
| `scripts/check.py` | Carica i moduli, esegue HermiT, interroga il grafo inferito |
| `risultati/` | Esito delle interrogazioni e dei test sulla versione rilasciata |

## Perché il metamodello LegalRuleML è ridichiarato

Il metamodello ufficiale è pubblicato in RDFS (classi `rdfs:Class`, senza intestazione
`owl:Ontology`) e non è importabile come ontologia OWL. Il file `lrml-mm-subset.ttl`
riprende soltanto le entità usate, con gli IRI dei file ufficiali
(`http://docs.oasis-open.org/legalruleml/ns/v1.0/metamodel#`) e un rinvio
`rdfs:isDefinedBy` al file di provenienza. Le disgiunzioni dichiarate nel metamodello
sono conservate.

## Esecuzione

Requisiti: Python 3.10+, Java 8+, `pip install owlready2 rdflib`.

```bash
git clone https://github.com/RinkeHoekstra/lkif-core ../lkif-core
export LKIF_DIR=../lkif-core
python3 -I scripts/check.py            # coerenza del modello con i casi
python3 -I scripts/check.py --query    # competency questions sul grafo inferito
bash scripts/run_tests.sh              # test negativi
```

## Scelte interpretative dichiarate

Le scelte sono commentate accanto alle istanze in `data/casi.ttl` e discusse nella tesi
(cap. V, § 4.2). Le principali:

- il fattore protetto è il criterio in base al quale la norma distingue e non coincide con la persona: una persona può possederlo (`t3:possiedeCaratteristica`), ma la distinzione può fondarsi su un fattore che la persona lesa non possiede (caso *Coleman*);
- il test giuridico e l'ambito materiale restano concetti propri del dominio;
- *interpreta* non è allineata a `tm:Interpretation`, che in LKIF-Core designa la
  modificazione del significato da parte dell'autore o di un attore sovraordinato;
  *dichiara_invalida* è collegata a `tm:Annulment`;
- l'eguaglianza sostanziale è resa come obbligo in capo alla Repubblica;
- la protezione contro le ritorsioni è un'immunità in LKIF-Core e un divieto in LegalRuleML,
  che non conosce l'immunità;
- la giustificazione oggettiva della discriminazione indiretta è un'eccezione che prevale
  sul divieto (*Override*), in coerenza con il riparto dell'onere della prova.

## Licenza e citazione

CC BY 4.0. Per la citazione v. `CITATION.cff`.
