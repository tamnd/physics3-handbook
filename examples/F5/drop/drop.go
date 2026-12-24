// region drop
package main

import (
	"fmt"
	"math"
)

func main() {
	h := 20.0    // the height of the drop, m
	g := 9.80665 // the standard acceleration of free fall, m/s²
	t := math.Sqrt(2 * h / g)
	v := math.Sqrt(2 * g * h)
	fmt.Printf("time %.3f s, speed %.2f m/s\n", t, v)
}

// endregion
