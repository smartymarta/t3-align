#!/usr/bin/env bash
# Esegue i test negativi: ciascun file in tests/ deve rendere il modello INCOERENTE.
cd "$(dirname "$0")/.."
esito=0
for t in tests/neg_*.ttl; do
  out=$(python3 -I scripts/check.py --solo-modello --test "$t" 2>&1)
  if echo "$out" | grep -q "^INCOERENTE"; then
    echo "OK       $t (incoerenza rilevata)"
  elif echo "$out" | grep -q "^COERENTE"; then
    echo "FALLITO  $t (il modello resta coerente)"; esito=1
  else
    echo "ERRORE   $t"; echo "$out" | tail -5; esito=1
  fi
done
exit $esito
