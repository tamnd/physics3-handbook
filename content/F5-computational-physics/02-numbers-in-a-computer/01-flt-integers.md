---
title: Integers
---

A computer stores every number as a row of bits, each 0 or 1. A whole number is the easy case. The rules are exact, and the only thing that can go wrong is that the number does not fit.

## Binary

A whole number in binary is a sum of powers of 2, in the way a decimal number is a sum of powers of 10. So $13 = 8 + 4 + 1 = 1101_2$, and a row of $n$ bits holds the $2^n$ numbers from 0 to $2^n - 1$. Go names its integer types by their size. A `uint8` has 8 bits and holds 0 to 255. An `int64` has 64 bits and holds the signed numbers from $-2^{63}$ to $2^{63} - 1$, about $\pm 9.22 \times 10^{18}$. The type `int` is 64 bits on the machines this book uses.

The signed types use *two's complement*. A pattern whose first bit is 0 means the number it spells. A pattern whose first bit is 1 means that number minus $2^n$. Four bits hold $-8$ to 7. The pattern 0111 is 7, and 1000 is $8 - 16 = -8$. Panel (a) of @fig:flt-wrap puts the sixteen patterns round a wheel. With this rule the machine adds signed and unsigned numbers by the same circuit, and it drops any carry out of the last bit.

## Overflow and wrap

Dropping the carry has a cost. Add 1 to the largest `int16`, 32767:

```go file=examples/F5/floats/floats_test.go region=wrap
func Example_wrap() {
    var n int16 = math.MaxInt16 // 32767
    n++                         // no error: the count wraps
    fmt.Println(n)
    // Output:
    // -32768
}
```

The pattern 0111 1111 1111 1111 becomes 1000 0000 0000 0000, which means $-32768$. Go gives no error and no warning. The spec of the language says that signed integers wrap round, so the count jumps from the top of the range to the bottom (@fig:flt-wrap, b). The test tool runs the function `Example_wrap` and checks that it prints the line after `Output:`. Each listing of this chapter that prints is such a test. A constant is treated more strictly: `var n int16 = 32768` does not compile, because the compiler sees that the constant overflows.

::: figure fig:flt-wrap {fig=f5-02-wrap width=1}
(a) The sixteen patterns of a signed integer of 4 bits round a wheel, in two's complement. Adding 1 moves one place clockwise. From 7, the pattern 0111, it moves to 1000, which means $-8$. (b) A counter of type `int16` that starts at 0 and adds 1 at each step. It climbs to 32767, wraps to $-32768$ at the count 32768, and climbs again. It wraps again at 98304.
:::

A wrap is rare in a model of physics but common in its clocks. A count of seconds since 1970 in a signed integer of 32 bits passes $2^{31} - 1$ after 68.05 years, on 19 January 2038. Go keeps durations in an `int64` of nanoseconds, which lasts 292 years. A count is safe when the largest value it can reach is far below the end of its range, and that is a thing to check, not to assume.

## Ariane 501

On 4 June 1996 the first Ariane 5 rocket left Kourou in French Guiana. About 37 seconds after lift-off it veered off its path, and two seconds later it broke up [@lions1996]. The board of inquiry traced the fault to the software of the two inertial reference systems. One routine converted a 64-bit floating-point number, the horizontal bias, to a 16-bit signed integer. The value was far larger than 32767. The conversion was not protected, so the processor raised an operand error and the system shut down. The backup system had shut down 72 ms earlier for the same reason. With no valid data on its attitude, the main computer read a pattern of diagnostic bits as flight data and swung the nozzles to their limits. The rocket turned across its path until the loads of the air broke it up.

The routine came from Ariane 4, where the horizontal speed stayed small enough to fit. Ariane 5 flew a faster path, and the range was not checked again for it. The routine had no use after lift-off at all; it ran for about 40 seconds of flight only because Ariane 4 had needed that. Go treats such a conversion more quietly than the rocket did. Its spec says that converting a `float64` outside the range of the integer type gives a result that depends on the machine, with no error. So a program has to check the range itself:

```go file=examples/F5/floats/floats.go region=toint16
// ErrRange reports a value that does not fit the target type.
var ErrRange = errors.New("floats: value out of range")

// ToInt16 converts x to an int16, dropping the fraction, and refuses
// a value that int16 cannot hold.
func ToInt16(x float64) (int16, error) {
    if math.IsNaN(x) || x <= math.MinInt16-1 || x >= math.MaxInt16+1 {
        return 0, ErrRange
    }
    return int16(x), nil
}
```

The conversion `int16(x)` drops the fraction, so 32767.9 gives 32767 and $-32768.5$ gives $-32768$. The limits are therefore $-32769$ and 32768, not included. `NaN`, the value of an undefined result met in @sec:flt-floats, fails every comparison, so it needs its own test. The test `TestToInt16` checks five cases, two inside and three outside. A check like this costs a few comparisons. The designers of Ariane had left some such conversions unprotected to keep the load of the processor low, judging from Ariane 4 that those values could not get so large.

::: check chk:flt-integers
1. Write 200 in binary. Which unsigned integer types can hold it, and what does an `int8` read from its 8-bit pattern?
2. A program counts the samples of a sensor at 1000 Hz in an `int32`. After how long does the count wrap?
3. Why does `ToInt16` refuse 32768 and accept 32767.9?
:::
