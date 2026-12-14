"""Controllo di coerenza con HermiT e, a richiesta, esecuzione delle competency questions.

Uso:
    python3 -I scripts/check.py                    # modello + casi
    python3 -I scripts/check.py --solo-modello     # senza i casi
    python3 -I scripts/check.py --test FILE.ttl    # aggiunge un file di prova
    python3 -I scripts/check.py --query            # esegue queries/*.rq sul grafo inferito

LKIF-Core va scaricato a parte (https://github.com/RinkeHoekstra/lkif-core) e
indicato con la variabile d'ambiente LKIF_DIR.
"""
import argparse, glob, os, sys, tempfile
import rdflib
from rdflib.namespace import OWL
from owlready2 import World, sync_reasoner, OwlReadyInconsistentOntologyError, onto_path

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
LKIF = os.environ.get("LKIF_DIR", os.path.join(ROOT, "..", "lkif-core"))


def carica_ttl(world, path):
    """Converte in RDF/XML togliendo gli owl:imports (le dipendenze sono caricate a parte)."""
    g = rdflib.Graph().parse(path)
    g.remove((None, OWL.imports, None))
    tmp = tempfile.NamedTemporaryFile(suffix=".owl", delete=False)
    g.serialize(tmp.name, format="xml")
    world.get_ontology("file://" + tmp.name).load()


def costruisci(extra=(), casi=True):
    onto_path.append(LKIF)
    w = World()
    for f in ["norm.owl", "time-modification.owl", "lkif-core.owl"]:
        w.get_ontology("file://" + os.path.join(LKIF, f)).load()
    files = [os.path.join(ROOT, "ontology", "lrml-mm-subset.ttl"),
             os.path.join(ROOT, "ontology", "t3-align.ttl")]
    if casi:
        files.append(os.path.join(ROOT, "data", "casi.ttl"))
    files += list(extra)
    for f in files:
        carica_ttl(w, f)
    return w, files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo-modello", action="store_true")
    ap.add_argument("--test", action="append", default=[])
    ap.add_argument("--query", action="store_true")
    a = ap.parse_args()
    w, files = costruisci(a.test, casi=not a.solo_modello)
    nomi = ", ".join(os.path.basename(f) for f in files)
    try:
        sync_reasoner(w, infer_property_values=True, debug=0)
    except OwlReadyInconsistentOntologyError:
        print("INCOERENTE:", nomi)
        sys.exit(1)
    unsat = [str(c) for c in w.inconsistent_classes()]
    print("COERENTE:", nomi)
    print("Classi insoddisfacibili:", ", ".join(unsat) if unsat else "nessuna")
    if a.query:
        g = w.as_rdflib_graph()
        for q in sorted(glob.glob(os.path.join(ROOT, "queries", "*.rq"))):
            testo = open(q, encoding="utf-8").read()
            titolo = testo.splitlines()[0].lstrip("# ").strip()
            print("\n" + "=" * 78 + "\n" + titolo + "\n" + "-" * 78)
            for riga in g.query(testo):
                print(" | ".join("" if v is None else str(v) for v in riga))


if __name__ == "__main__":
    main()
