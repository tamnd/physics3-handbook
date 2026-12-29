"""F5, Chapter 10: shared numbers of the figures, from the code of examples/F5/fft.

dft, transform, hann, amplitudes and note repeat DFT, Transform, Hann, Amplitudes and Note of fft.go and
guitar_test.go, operation for operation, so the numbers agree with the Go output to the digits it prints. fft is FFT,
the transform of real samples. db is 20 log10 of a ratio, with a floor for zeros.
"""

import cmath
import math


def dft(x):
    """The direct sum, as DFT."""
    n = len(x)
    w = [cmath.rect(1, -2 * math.pi * m / n) for m in range(n)]
    return [sum(v * w[j * k % n] for j, v in enumerate(x)) for k in range(n)]


def transform(x, inverse=False):
    """The in-place radix-2 transform of the list x, as Transform; returns x."""
    n = len(x)
    assert n > 0 and n & (n - 1) == 0
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            x[i], x[j] = x[j], x[i]
    sign = 1.0 if inverse else -1.0
    size = 2
    while size <= n:
        half = size // 2
        for k in range(half):
            w = cmath.rect(1, sign * 2 * math.pi * k / size)
            for s in range(0, n, size):
                a, b = x[s + k], w * x[s + k + half]
                x[s + k], x[s + k + half] = a + b, a - b
        size *= 2
    if inverse:
        for i in range(n):
            x[i] /= n
    return x


def fft(x):
    """The transform of real samples, as FFT."""
    return transform([complex(v, 0) for v in x])


def amplitudes(X):
    """The amplitudes from 0 to fs/2, as Amplitudes."""
    n = len(X)
    a = [2 * abs(X[k]) / n for k in range(n // 2 + 1)]
    a[0] /= 2
    a[n // 2] /= 2
    return a


def hann(n):
    """The Hann window, as Hann."""
    return [math.sin(math.pi * j / n) ** 2 for j in range(n)]


def note(t):
    """The model guitar note of 110 Hz, as Note."""
    s = 0.0
    for n in range(1, 21):
        s += (math.sin(n * math.pi / 5) / (n * n) / math.sin(math.pi / 5) * math.exp(-n * t / 1.2)
              * math.sin(2 * math.pi * 110 * n * t))
    return s


def db(v, ref=1.0, floor=-200.0):
    """20 log10(v/ref), or floor for v = 0."""
    return floor if v <= 0 else max(floor, 20 * math.log10(v / ref))
