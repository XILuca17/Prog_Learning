//go:build js && wasm

// Interprete Go (yaegi) esposto a JavaScript per PixelCode.
// Compilazione: GOOS=js GOARCH=wasm go build -ldflags="-s -w" -o yaegi.wasm .
package main

import (
	"bytes"
	"reflect"
	"syscall/js"

	"github.com/traefik/yaegi/interp"
	"github.com/traefik/yaegi/stdlib"
)

func run(this js.Value, args []js.Value) any {
	src := args[0].String()
	var out, errb bytes.Buffer
	i := interp.New(interp.Options{Stdout: &out, Stderr: &errb, GoPath: "/nonexistent"})
	i.Use(stdlib.Symbols)
	i.Use(interp.Exports{
		"pixel/pixel": {
			"Output": reflect.ValueOf(func() string { return out.String() }),
		},
	})
	_, err := i.Eval(src)
	res := js.Global().Get("Object").New()
	if err != nil {
		res.Set("error", err.Error())
	}
	res.Set("stdout", out.String())
	res.Set("stderr", errb.String())
	return res
}

func main() {
	js.Global().Set("goRun", js.FuncOf(run))
	select {}
}
