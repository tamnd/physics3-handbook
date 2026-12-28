---
title: From a probability to a count
---

The wave of @sec:wfn-two-slits covers the whole screen at once. No electron does. Each one lands at one spot and makes one dot. This section says what the wave tells you about that dot, and about the next thousand dots.

## One electron, one dot

For the second part of their experiment Bach and his colleagues turned the beam down until about one electron a second reached the detector [@bach2013]. An electron of $\qty{600}{eV}$ flies at $\qty{1.45e7}{m/s}$. It needs $\qty{69}{ns}$ for the metre from the source to the detector. So nearly all the time there was no electron in the apparatus, and hardly ever were there two.

@fig:wfn-dots shows how such a record grows. It is a simulation with the wave of @eq:wfn-two-slit. After 7 electrons you see seven dots, spread without order. After 209 the stripes begin to show, because the dark places of this simulation are fully dark. After 1004 nobody can miss them. The measured pictures grow in the same way, but their dark places are not as dark.

::: figure fig:wfn-dots {fig=q2-01-dots width=1}
Simulated records of 7, 209 and 1004 electrons behind two slits, one dot for each electron. The place of each dot is drawn at random with the probability of @eq:wfn-two-slit, over the five central stripes. Up and down the dots are spread evenly. The numbers are those of three pictures in the experiment of 2013.
:::

Two facts are in these pictures. The first is that each electron arrives whole. There is never half a dot at two places. The second is that the stripes build up from electrons that never met each other. So the stripes do not come from a push between electrons. The rule of @sec:wfn-two-slits holds for each electron by itself.

What does the rule say about one electron? It does not say where it will land. All the electrons were prepared in the same way, with the same wave, and they landed at different places. The wave gives the probability of each place, and nothing in the theory gives more.

## A probability for each length

Now make "the probability of a place" exact. Take a particle that can be anywhere on a line, and ask for the probability to find it at $x = \qty{0.3}{nm}$, to infinitely many decimals. There are infinitely many such places, and they share a total probability of 1. So the answer is zero, for this place and for each other one. The useful question asks for an interval.

For a short interval from $x$ to $x + \mathrm{d}x$ the probability is proportional to its length. Born's rule in its full form says
$$ \mathrm{d}P = |\Psi(x,t)|^2\,\mathrm{d}x . $$ {#eq:wfn-density}
The quantity $|\Psi(x,t)|^2$ is the **probability density**: the probability for each unit of length at the place $x$. For a longer interval, cut it into short pieces and add them up (math3:N2). The probability to find the particle between $x_1$ and $x_2$ is an area,
$$ P(x_1 \text{ to } x_2) = \int_{x_1}^{x_2} |\Psi(x,t)|^2\,\mathrm{d}x , $$ {#eq:wfn-interval}
as @fig:wfn-strip shows.

::: figure fig:wfn-strip {fig=q2-01-strip width=0.8}
A probability density in one dimension. The narrow strip at $x$ has the width $\mathrm{d}x$ and the area $|\Psi|^2\,\mathrm{d}x$, which is the probability to find the particle in it. The shaded area from $x_1$ to $x_2$ is the probability for that interval. The area under the whole curve is 1.
:::

The unit follows from the formula. A probability is a pure number, so $|\Psi|^2$ has the unit $\unit{m^-1}$, or $\unit{nm^-1}$ for an atom. The wave function itself then has the unit $\unit{m^{-1/2}}$. That looks odd, but it is a reminder: $\Psi$ is not a thing that you can weigh or touch, and only the area under its square is a probability.

A density can be larger than 1. If a particle sits evenly in a box $\qty{0.1}{nm}$ wide, its density there is $\qty{10}{nm^-1}$, and the area is still 1. In three dimensions $|\Psi|^2$ is a probability for each unit of volume. On our screen the place is an angle, so there the density is a probability for each milliradian. The rule is the same.

::: example ex:wfn-strip (The probability of one strip)
The counters look only at the five central stripes, from $\qty{-0.460}{mrad}$ to $\qty{0.460}{mrad}$. The density at the centre is then $\qty{3.00}{mrad^-1}$. Cut each stripe into ten strips. What part of the electrons lands in the strip at the centre, and what part in the strip at the first dark place?

A strip is a tenth of $\qty{0.184}{mrad}$ wide. The product of the density and the width is $p = 3.00 \times 0.0184 = 0.0552$. The density falls a little towards the edges of the strip. The integral @eq:wfn-interval, done on a computer, takes this into account and gives 0.0547. For the strip at the first dark place the same integral gives 0.00043. If the two slits added like sand, that strip would get 0.0265.
:::

## How many to expect

One electron lands in the strip or it does not. For $N$ electrons, theory can say more: how many to expect, and how far from it the count can stray.

::: derivation der:wfn-scatter (The mean and the scatter of a count)
Give each electron a number $q$: 1 if it lands in the strip, and 0 if it does not. The probability of the 1 is $p$. The mean of $q$ over many electrons is $1 \times p + 0 \times (1 - p) = p$. Since $1^2 = 1$ and $0^2 = 0$, the mean of $q^2$ is $p$ as well. The variance is the mean of the square minus the square of the mean, so for one electron it is $p - p^2 = p(1 - p)$.

The count $n$ is the sum of the numbers $q$ of all $N$ electrons. Means add, so the mean of $n$ is $Np$. The electrons are independent of each other, and then the variances add too (@eq:dcy-binomial). The variance of $n$ is $Np(1 - p)$, and the standard deviation is its root:
$$ \langle n \rangle = Np , \qquad \Delta n = \sqrt{Np(1 - p)} . $$ {#eq:wfn-scatter}
:::

When $p$ is small, $1 - p$ is close to 1, and $\Delta n = \sqrt{\langle n \rangle}$. That is the square-root rule for counts from Q1 (@sec:dcy-poisson). Expect 100, and most repeats give a number between 90 and 110. Expect 10000, and most give a number between 9900 and 10100. The scatter grows, but as a part of the count it shrinks, from 10 percent to 1 percent.

@tbl:wfn-strip-counts applies the rule to the two strips of @ex:wfn-strip. The last row explains the pictures. With 7 electrons no strip expects even one count, so no pattern can show. With 209 the bright strip expects about 11 and the dark one none, so the stripes begin to show. With 6235 electrons there is no doubt left.

| Electrons $N$ | Strip at the centre | Strip at the first dark place | What you see |
|---|---|---|---|
| 7 | $0.4 \pm 0.6$ | $0.003 \pm 0.055$ | seven dots |
| 209 | $11.4 \pm 3.3$ | $0.09 \pm 0.30$ | stripes begin to show |
| 1004 | $55 \pm 7$ | $0.4 \pm 0.7$ | stripes |
| 6235 | $341 \pm 18$ | $2.7 \pm 1.6$ | clear stripes |

: The expected count and its standard deviation, @eq:wfn-scatter, in two strips of the screen. Each strip is a tenth of a stripe wide. {#tbl:wfn-strip-counts}

@fig:wfn-histogram compares such a record of 6235 simulated electrons with the expected counts. In this record 40 of the 50 bars lie within one standard deviation of the curve, and ten lie outside. On average you would expect about 34 inside, two thirds. The bars outside are no fault of the theory. A record in which every bar sat on the curve would be suspect.

::: figure fig:wfn-histogram {fig=q2-01-histogram width=1 interactive=wfn-counts}
The counts of 6235 simulated electrons in 50 strips across the five central stripes (bars). The curve is the expected count $Np$, and the band around it has the half-width $\Delta n$ of @eq:wfn-scatter.
:::

## How many electrons show a dark place?

An experiment costs time, so before you start you want to know how many electrons you need. Say that you want to decide between the two ideas of @sec:wfn-two-slits. If the counts of the slits add, the strip at the first dark place gets the part $p_0 = 0.0265$ of the electrons. If the amplitudes add, it gets $p_1 = 0.0004$.

After $N$ electrons the two ideas differ by $(p_0 - p_1)N$ counts. The scatter of the larger count is about $\sqrt{p_0N}$. We ask that the difference be five times the scatter. Then chance has almost no part in the result:
$$ (p_0 - p_1)N = 5\sqrt{p_0N} , \qquad N = \frac{25\,p_0}{(p_0 - p_1)^2} . $$ {#eq:wfn-needed}
The numbers give $N = 25 \times 0.0265/0.0261^2 = 973$, about a thousand electrons. At one electron a second this takes a quarter of an hour.

This estimate judges by one strip only. Between the five stripes there are four dark places. If the counts added, the four strips there would together get the part 0.0902 of the electrons. With the amplitudes they get 0.0015. The same formula then gives about 290 electrons. Your eye uses all the dark places at once. That is why it finds the stripes in the second picture of @fig:wfn-dots, long before 1000 electrons.

The estimate leaves out what a real apparatus adds. The slits are never exactly alike, the beam has a small spread of directions, and the detector blurs each dot. The dark places are then not fully dark, and you need more electrons. The experiment fits this. Its authors saw no order in the picture of 209 electrons, and saw the pattern in the picture of 1004 [@bach2013]. @exr:wfn-how-many puts the blur into the estimate.

::: check chk:wfn-density
1. The density of a particle is $\qty{0.4}{nm^-1}$ everywhere between 0 and $\qty{2.5}{nm}$, and zero elsewhere. What is the probability to find it between $\qty{1.0}{nm}$ and $\qty{1.5}{nm}$? What is the unit of its $\Psi$?
2. You expect 400 counts in a strip and get 375. Is something wrong?
3. A friend says: "$|\Psi|^2$ is a probability, so it can never be larger than 1." What is the mistake?
:::
