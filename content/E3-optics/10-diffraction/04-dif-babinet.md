---
title: Hairs and holes
---

The opening of this chapter put a hair in a laser beam. A hair is not a hole. It stops light, and yet its spots look like the bands of a slit. @sec:dif-slit found those bands for a slit of width $a$, with zeros at $a\sin\theta = m\lambda$. Is it chance that a hair \qty{70}{\micro m} thick has its gaps where a slit \qty{70}{\micro m} wide has its zeros? Jacques Babinet answered in 1837, in a paper on the coloured rings round the Moon [@babinet1837]. This section gives his answer, and uses it to measure a hair.

## Two screens that fit together

Cut a slit of width $a$ in a large card. Now take a strip of card of the same width, and hold it in the beam with no card around it. The strip blocks the light where the slit lets it through, and lets it through everywhere else. Two screens like these fit together into one whole screen with no gap. They are called complementary screens (@fig:dif-babinet (a)).

The sum of @eq:dif-huygens-fresnel runs over the open part of a screen. Call the field at a point $P$ behind the slit $E_1$, and the field behind the strip $E_2$. The open parts of the two screens together make the whole plane. So the two sums together make the sum over the whole plane, which is the field $E_\mathrm{free}$ of the light with no screen at all:
$$ E_1 + E_2 = E_\mathrm{free} . $$ {#eq:dif-babinet}
The pattern of an obstacle and the pattern of a hole of the same shape add up, field by field, to the light with no screen. This rule is **Babinet's principle**. It follows from Fresnel's choice of the field in the opening, and it holds wherever that choice holds.

## The hair as a slit

The light of a laser pointer with no screen is a narrow beam. On a wall \qty{2.0}{m} away it makes a spot a few millimetres across. Everywhere outside this spot $E_\mathrm{free}$ is close to zero. There @eq:dif-babinet gives $E_2 = -E_1$. The two fields point opposite ways, but their squares are equal. So outside the spot of the direct beam, a hair makes the same pattern as a slit of the same width (@fig:dif-babinet (b)).

The zeros of a hair therefore lie where @eq:dif-slit-zeros puts the zeros of a slit, at $a\sin\theta = m\lambda$ with $m = \pm 1, \pm 2, \ldots$ On a wall at the distance $L$ the angles are small, and the zero of order $m$ lies at the height
$$ y_m = \frac{m\lambda L}{a} $$ {#eq:dif-hair-zeros}
from the centre. The gaps lie the same distance $\lambda L/a$ apart, all the way out. For the hair of @fig:dif-opening this is $\qty{650e-9}{m} \times \qty{2.0}{m}/\qty{70e-6}{m} = \qty{18.6}{mm}$.

::: figure fig:dif-babinet {fig=e3-10-babinet width=1}
Babinet's principle, computed for a beam of red light \qty{650}{nm}, \qty{1.5}{mm} wide. (a) A slit \qty{70}{\micro m} wide and a hair \qty{70}{\micro m} thick are complementary screens: put together, they block the whole beam. (b) The irradiance on a wall \qty{2.0}{m} away, relative to the centre of the open beam, against the height $y$, on a logarithmic scale. The slit (solid) and the hair (dashed) give the same bands and the same zeros. They differ only in the middle, where the hair lets the direct beam through.
:::

## The direct beam

In the middle the two patterns differ. The slit lets through only the light that falls on it. The hair lets through almost the whole beam. A hair \qty{70}{\micro m} thick blocks $0.070/1.5 = 4.7$ percent of a beam \qty{1.5}{mm} wide. The rest goes straight on and makes a bright spot that hides the central band of the hair. So the first gap that you can see beside the spot is the zero of order 1. The spot is too bright to look at for long, and it dazzles the eye near it. A small piece of black tape on a glass plate in front of the wall stops the direct beam and leaves the bands on either side. This piece of tape is called a beam stop.

The light that the hair sends into the bands is the light it blocks. The slit passes the same 4.7 percent, and spreads it into the same bands. So the bands of a hair are faint, and a dark room helps to see them. They also need a beam much wider than the hair, so that the light at the hair is the same across its width.

::: example ex:dif-hair-zeros (The width of a hair from its zeros)
A hair is taped across the beam of a red laser pointer of \qty{650}{nm}. On a wall \qty{2.00}{m} away, the fifth gap on the left and the fifth gap on the right are \qty{178}{mm} apart. Find the width of the hair.

*Estimate.* The gaps are about $178/10 = \qty{17.8}{mm}$ apart. That is a little less than the \qty{18.6}{mm} of a hair \qty{70}{\micro m} thick, so this hair is a little thicker, near \qty{73}{\micro m}.

*Solution.* The two gaps of order 5 lie at $y_5$ and $-y_5$, so their distance is $2y_5$. By @eq:dif-hair-zeros, $2y_5 = 10\lambda L/a$. Solve for the width:
$$ a = \frac{10\lambda L}{2y_5} = \frac{10 \times 650 \times 10^{-9}\,\mathrm{m} \times 2.00\,\mathrm{m}}{0.178\,\mathrm{m}} = \qty{73.0}{\micro m} . $$

*Check.* The answer is close to the estimate, and it is a common width for a hair of the head. The distance between gaps on the two sides does not need the centre, which the direct beam hides. The angle of the fifth gap is $0.089/2.00 = 0.045$ rad, so $\sin\theta$ and $\tan\theta$ differ by only 0.1 percent.
:::

The same rule measures any thin thing that a beam can pass: a wire, a fibre, a thread of a spider's web. The thinner the object, the wider its pattern. The lab of @sec:dif-hair-lab uses ten gaps on each side, and finds the width with its uncertainty.

::: check chk:dif-babinet
1. A disc and a round hole of the same diameter are complementary screens. Where on a far wall do their patterns differ?
2. A thin wire in a red beam of \qty{650}{nm} gives gaps \qty{6.5}{mm} apart on a wall \qty{2.0}{m} away. Find its thickness.
3. Why is it better to measure the distance between the gaps of order $m$ on both sides than the height of one gap above the centre?
:::
