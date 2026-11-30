#!/bin/sh
# Ricompila l'interprete Go per il browser e aggiorna vendor/yaegi.wasm.gz
set -e
cd "$(dirname "$0")"
GOOS=js GOARCH=wasm go build -ldflags="-s -w" -o yaegi.wasm .
gzip -9 -c yaegi.wasm > ../../vendor/yaegi.wasm.gz
cp "$(go env GOROOT)/lib/wasm/wasm_exec.js" ../../vendor/wasm_exec.js 2>/dev/null || cp "$(go env GOROOT)/misc/wasm/wasm_exec.js" ../../vendor/wasm_exec.js
rm yaegi.wasm
echo "ok: vendor/yaegi.wasm.gz"
