---
title: Is it a square?
---

Everything so far rests on Born's rule: add the amplitudes, then square. How do we know that it is a square, and not the power 2.01? Nobody derived the rule from something simpler when it was found. This section turns the question into a measurement that needs no theory of the slits.

## A footnote

In the summer of 1926 Max Born computed how electrons scatter from an atom. The Schrödinger equation gave him a wave behind the atom, and he had to say what the wave means. He wrote that its amplitude gives the probability of each direction. Before the paper was printed he added a footnote: a closer look shows that the probability is proportional to the square of the amplitude [@born1926]. The rule that carries all of quantum mechanics entered it as a correction in proof.

The rule has passed every test since, because each successful prediction uses it. But such a test checks many things at once: the rule, the equation, and the shape of the apparatus. A sharper test would check the square by itself.

## Three ways, but only pairs

Open three slits $A$, $B$ and $C$. The amplitudes add, and the square of the sum of three numbers has the same kind of terms as before:
$$ |\Psi_A + \Psi_B + \Psi_C|^2 = |\Psi_A|^2 + |\Psi_B|^2 + |\Psi_C|^2 + I_{AB} + I_{BC} + I_{AC} . $$ {#eq:wfn-three}
Here $I_{AB} = \Psi_A^*\Psi_B + \Psi_A\Psi_B^*$ is the third term of @eq:wfn-cross-term for the pair $A$ and $B$, and the others are the same for their pairs. Look for a term that holds all three amplitudes. There is none. A square multiplies two factors, so each term can join two ways at most.

Every term on the right can be measured with one or two slits open. With $P_{AB}$ for the count with $A$ and $B$ open, @eq:wfn-cross-term says $I_{AB} = P_{AB} - P_A - P_B$. Put the three pairs into @eq:wfn-three. Each single count then appears once with a plus and twice with a minus. So
$$ P_{ABC} = P_{AB} + P_{BC} + P_{AC} - P_A - P_B - P_C . $$ {#eq:wfn-three-sum}
The pattern of three slits holds no news. Whoever has measured the single slits and the pairs can compute it. That is the answer to the fourth prediction, and it is what a test can attack. Define the difference of the two sides,
$$ \varepsilon = P_{ABC} - P_{AB} - P_{BC} - P_{AC} + P_A + P_B + P_C . $$ {#eq:wfn-epsilon}
Born's rule says $\varepsilon = 0$, at every place on the screen, for every width of the slits, and for every wavelength. You need to know none of them.

@fig:wfn-shutters checks it at the centre, where all the arrows point the same way. One slit gives the count 1, a pair gives 4 and all three give 9. So $\varepsilon = 9 - 3 \times 4 + 3 \times 1 = 0$.

::: figure fig:wfn-shutters {fig=q2-01-shutters width=1}
The eight ways to open three slits, with the count that Born's rule gives at the centre for each. One slit gives 1, two give $2^2 = 4$, three give $3^2 = 9$. The sign says how the count enters $\varepsilon$. The sum is $9 - 12 + 3 = 0$.
:::

Now suppose that nature used a power $s$ a little different from 2. At the centre a pair would give $2^s$ and three slits $3^s$. The sum would no longer cancel: $\varepsilon = 3^s - 3 \times 2^s + 3$. To give the size a scale, divide by the sum $\delta_2$ of the three pair terms $|I_{AB}| + |I_{BC}| + |I_{AC}|$. The ratio is called
$$ \kappa = \frac{\varepsilon}{\delta_2} . $$ {#eq:wfn-kappa}
At the centre $\delta_2 = 3(2^s - 2)$, which is 6 for the square. For $s = 2.02$ you get $\varepsilon = 0.032$ and $\kappa = 0.005$. So near $s = 2$ the ratio is about a quarter of $s - 2$. A measurement of $\kappa$ to one part in a hundred tells the power to about 0.04.

## The measurement

In 2010 Urbasi Sinha, Christophe Couteau, Thomas Jennewein, Raymond Laflamme and Gregor Weihs did this with light [@sinha2010]. Born's rule holds for photons as it does for electrons. They cut three slits into a steel foil. In front of it slid a second mask with wider openings, which left open one, two, three or none of the slits. The detector stayed at the central bright place.

They measured all eight cases of @fig:wfn-shutters. The case with all the slits closed gives the count $P_0$ that the detector shows in the dark. It is part of the other seven counts, and it has to go. In @eq:wfn-epsilon three counts have a minus and four have a plus, so one $P_0$ is left over, and you subtract it once.

The order of the eight cases was drawn at random in each round. If the lamp grows slowly brighter, a fixed order would always favour the cases that come last. In a random order the drift hits each case equally often, and it averages out. @tbl:wfn-kappa gives the results, and @fig:wfn-kappa draws them.

| Source | Detector | $\kappa$ | Distance from 0 |
|---|---|---|---|
| Laser | power meter | $0.0073 \pm 0.0018$ | 4.1 standard deviations |
| Weak laser | photon counter | $0.0034 \pm 0.0038$ | 0.9 |
| Single photons | photon counter | $0.0064 \pm 0.0119$ | 0.5 |

: The three results of 2010, at the central bright place [@sinha2010]. {#tbl:wfn-kappa}

::: figure fig:wfn-kappa {fig=q2-01-kappa width=0.8}
The three measured values of $\kappa$ from 2010 [@sinha2010], with their standard deviations. The grey band is $|\kappa| < 0.01$, the bound that the authors give after they count the errors of the apparatus.
:::

## Four standard deviations from zero

Look at the first row of @tbl:wfn-kappa. The result is four times its standard deviation away from zero. By the rules for counts that hardly ever happens by chance. Did the laser break Born's rule?

The standard deviation covers only what changes from one round to the next. An error that is the same in every round stays hidden in it. The authors searched for such errors and found two that are large enough.

The first is the power meter. It should show twice as much for twice as much light, but it is only good to $\qty{0.5}{\%}$. The test compares 9 with $3 \times 4 - 3$. A meter that is a little off at the bright end changes the 9 more than it changes the 4 and the 1. Then $\varepsilon$ is no longer zero, with either sign. The authors find that this can give $|\kappa| = 0.003$.

The second is the sliding mask. In the case $BC$ the opening for slit $B$ had been cut $\qty{8}{\micro m}$ off its place. This changed the light through the slit by up to 3 percent, and it can give $|\kappa| = 0.01$.

So the first row is no news about nature. It says how good this apparatus is. The authors conclude that any term with three ways is smaller than one hundredth of the pair terms. In the picture with the power, $s$ is 2 to within about 0.04. When you read a result, ask first how many standard deviations it is from the expected value. Then ask what the standard deviation leaves out.

::: remark rem:wfn-openings (Do the amplitudes of the slits add exactly?)
The rule "add, then square" has two parts, and the test needs both. We took $\Psi_1$ from a run with slit 2 closed. But a closed slit is a piece of wall, and an open one is a hole. The wave at the edge of slit 1 feels the difference a little. So the wave of two open slits is not exactly the sum of the two single waves. The Schrödinger equation is still linear, and Born's rule still holds. What fails slightly is the choice of $\Psi_1$ and $\Psi_2$.

In 2015 Aninda Sinha, Aravind Vijay and Urbasi Sinha computed the size of this effect [@sinha2015]. For slits $\qty{30}{\micro m}$ wide in light of $\qty{810}{nm}$ they find $|\kappa|$ of about $6 \times 10^{-7}$. (They divide $\varepsilon$ by the count at the centre and not by $\delta_2$, which changes the number by less than a factor 2.) That is about ten thousand times smaller than the errors of 2010. We neglect it in this volume.
:::

::: check chk:wfn-three-slits
1. Four slits are open. How many pair terms does the square of the sum have? Does any term join three ways?
2. At a dark place of the pair $A$ and $B$, a friend measures $P_A = P_B = P_C = 1$, $P_{AB} = 0$ and $P_{BC} = P_{AC} = 2$. What does Born's rule give for $P_{ABC}$?
3. Why did the authors measure the case with all three slits closed?
:::
