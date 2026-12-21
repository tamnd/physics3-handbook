//go:build !(js && wasm)

package main

import (
	"fmt"
	"os"
)

func main() {
	fmt.Fprintln(os.Stderr, "F3: this is the WebAssembly bundle of F3; build it with GOOS=js GOARCH=wasm (docs/plan/52-webassembly.md)")
	os.Exit(2)
}
