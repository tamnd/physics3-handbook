//go:build !(js && wasm)

package main

import (
	"fmt"
	"os"
)

func main() {
	fmt.Fprintln(os.Stderr, "A1: this is the WebAssembly bundle of A1; build it with GOOS=js GOARCH=wasm (docs/plan/52-webassembly.md)")
	os.Exit(2)
}
