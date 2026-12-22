"""T1, Chapter 2: the data that several figures of the chapter share.

Boyle's table of 1662 (New Experiments Physico-Mechanicall, second edition, Part 2, Chapter 5): the length A of the
trapped air in quarter inches, and the whole pressure D on it in inches of mercury, the atmosphere of 29 1/8 inches
plus the column. The products A D lie between 1395.9 and 1415.3, with the mean 1408.1; the least-squares line of D
against 1/A through the origin has the slope 1406.9.
"""

A = [48, 46, 44, 42, 40, 38, 36, 34, 32, 30, 28, 26, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12]
D16 = [29 * 16 + 2, 30 * 16 + 9, 31 * 16 + 15, 33 * 16 + 8, 35 * 16 + 5, 37 * 16, 39 * 16 + 5, 41 * 16 + 10,
       44 * 16 + 3, 47 * 16 + 1, 50 * 16 + 5, 54 * 16 + 5, 58 * 16 + 13, 61 * 16 + 5, 64 * 16 + 1, 67 * 16 + 1,
       70 * 16 + 11, 74 * 16 + 2, 77 * 16 + 14, 82 * 16 + 12, 87 * 16 + 14, 93 * 16 + 1, 100 * 16 + 7,
       107 * 16 + 13, 117 * 16 + 9]
D = [d / 16 for d in D16]
PRODUCTS = [a * d for a, d in zip(A, D)]
SLOPE = sum(d / a for a, d in zip(A, D)) / sum(1 / a ** 2 for a in A)

assert len(A) == len(D) == 25
assert 1395 < min(PRODUCTS) and max(PRODUCTS) < 1416 and round(sum(PRODUCTS) / 25) == 1408
assert round(SLOPE) == 1407
