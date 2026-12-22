---
title: Bounds and the geometric mean
---

The third step asks for a number that you do not know. Most people find it hard to give one number for such a factor, but easy to give two. "How many homes in a hundred have a piano?" has no ready answer. "Is it more than one home in a hundred? Is it more than one home in two?" has. The first answer is yes, and the second is no. So the factor lies between the two bounds, and the next question is which number between them to take.

## Bounds that you can defend

A bound is good when you can give a reason for it. The fraction of homes with a piano is more than one in 30, because you know a few people with a piano and your friends are not a strange sample. It is less than one in 10, because in most groups of ten homes that you know, nobody plays. Each bound comes from a picture, not from a feeling.

Make the range honest. A range that is too narrow is a guess that is too sure of itself, and the estimate will miss more often than it says. A range that is too wide hides what you know. In this chapter a range is one that you would bet two to one on: the true value is twice as likely to lie inside it as outside it. @sec:fer-errors-cancel uses this choice to put a number on the uncertainty of the answer.

When you have no idea at all, ask questions in powers of ten. Is the number of hairs on a head more than 1000? Yes: a small patch of skin of one square centimetre has more than ten hairs. Is it more than a million? No: you could not fit them. Each question cuts the range, and after a few the range is a factor of ten or less.

## The middle of two bounds

Take the bounds 10 and 1000. The middle as numbers is the arithmetic mean, $(10 + 1000)/2 = 505$. But 505 is 50 times the lower bound and only half of the upper bound. If the true value is near the lower bound, a guess of 505 is wrong by a factor of 50. If it is near the upper bound, the guess is wrong by a factor of 2. That is not the middle in the sense that counts for a product.

For a factor in a product, what counts is the ratio of the guess to the true value, not the difference. A guess that is two times too large and a guess that is two times too small are equally bad. The middle in this sense is the number that is the same factor from each bound. For 10 and 1000 it is 100: ten times the lower bound, and one tenth of the upper bound.

The **geometric-mean estimate** of a positive quantity with the lower bound $a$ and the upper bound $b$ is
$$ x = \sqrt{a b} . $$ {#eq:fer-geomean}
It is the same factor $\sqrt{b/a}$ from each bound: $x/a = b/x = \sqrt{b/a}$. The rule needs $a > 0$ and $b > 0$. It is for a quantity that can only be positive, such as a count, a length or a time, and whose bounds differ by a factor rather than by a sum.

On a log scale the geometric mean is the middle. Take the logarithm of @eq:fer-geomean:
$$ \ln x = \tfrac12 (\ln a + \ln b) . $$ {#eq:fer-geomean-log}
So $\ln x$ is the arithmetic mean of $\ln a$ and $\ln b$, and on an axis with equal lengths for equal ratios, $x$ lies halfway between $a$ and $b$. @fig:fer-bounds-axes shows the two means of 10 and 1000 on a linear axis and on a log axis.

::: figure fig:fer-bounds-axes {fig=f1-01-bounds-axes width=0.8 interactive=fer-geomean}
The bounds 10 and 1000 and their two means. (a) On a linear axis the arithmetic mean, 505, is in the middle, and the geometric mean, 100, is near the lower bound. (b) On a log axis, where each factor of ten has the same length, the geometric mean is in the middle, and the arithmetic mean is near the upper bound.
:::

The geometric mean always lies between the bounds, and it is never more than the arithmetic mean: $\sqrt{ab} \le (a + b)/2$, with equality only when $a = b$. The proof is one line: $(a + b)/2 - \sqrt{ab} = (\sqrt b - \sqrt a)^2/2 \ge 0$. When the bounds are close, the two means are close too. For bounds a factor of 2 apart, they differ by 6 %, which no Fermi estimate can see. For bounds a factor of 100 apart, the arithmetic mean is 5 times the geometric mean.

In @ex:fer-tuners the fraction of homes with a piano had the bounds $1/30$ and $1/10$. The arithmetic mean is $0.0667$ and the geometric mean is $0.0577$. They differ by 16 %, so the choice did not matter much there. It matters for the factors whose bounds are far apart, and it matters most when you start with a range of powers of ten.

## Without a calculator

The geometric mean of two powers of ten is the power of ten halfway between them: $\sqrt{10^{2} \times 10^{6}} = 10^{4}$. When the exponents add to an odd number, write one bound with a factor of 10 first. For $10^{1}$ and $10^{4}$, the product is $10^{5} = 10 \times 10^{4}$, and its square root is $\sqrt{10} \times 10^{2} \approx 3 \times 10^{2}$. For numbers with a coefficient, take the root of the coefficients and of the powers apart: $\sqrt{(2 \times 10^{3}) \times (8 \times 10^{5})} = \sqrt{16} \times 10^{4} = 4 \times 10^{4}$.

::: example ex:fer-hairs (The hairs on a head)
Estimate the number of hairs on the head of an adult with a full head of hair.

*Break.* The number is the area of the scalp times the number of hairs on each square centimetre: $N = A D$.

*Guess.* The scalp is about half of the skin of the head above the ears. Its area is between $\qty{400}{cm^2}$ and $\qty{600}{cm^2}$, so
$$ A = \sqrt{\qty{400}{cm^2} \times \qty{600}{cm^2}} = \qty{490}{cm^2} . $$
Part the hair and look at the skin with a mirror. The hairs are less than 1 mm apart and more than 0.5 mm apart, so a square centimetre holds 100 to 400 hairs:
$$ D = \sqrt{\qty{100}{cm^{-2}} \times \qty{400}{cm^{-2}}} = \qty{200}{cm^{-2}} . $$
*Multiply.*
$$ N = A D = 9.8 \times 10^{4} . $$
*Check the units.* Square centimetres times hairs per square centimetre gives hairs. The value that is often given for an adult is about $10^{5}$ hairs, more for fair hair and less for red hair. The estimate agrees within a few percent, which is luck: its factor of uncertainty is about 2.
:::

A spacing of hairs from 0.5 mm to 1 mm is a range of a factor of 2. It gives a range of a factor of 4 in $D$, because $D$ is one over the square of the spacing. A guess of a length that enters a factor as a square doubles its range on the log scale. That is the effect that tree B of @ex:fer-city-water showed for the diameter of a pipe.

::: check chk:fer-bounds
1. Find the geometric mean of 3 and 300, and of $2 \times 10^{2}$ and $5 \times 10^{4}$, without a calculator.
2. A student guesses that a factor lies between 0.1 and 10, and takes 5 as the value. By what factor can the value be wrong, at the worst? What value would you take?
3. Why can you not use @eq:fer-geomean for a temperature in degrees Celsius between $\qty{-10}{°C}$ and $\qty{30}{°C}$?
:::
