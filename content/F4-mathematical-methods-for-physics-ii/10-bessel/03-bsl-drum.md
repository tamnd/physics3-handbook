---
title: The modes of a drum
---

A string has its frequencies set by its two ends. A drum head has one rim, a circle, and it does the same job. This section finds the frequencies of an ideal drum head, draws its nodal lines, and asks which modes a strike sets ringing. It ends with what real drums change. M2, Chapter 11 took the zeros of a drum from a table; here they come from @sec:bsl-functions.

## The rim picks the frequencies

The angle part is $\cos n\varphi$ or $\sin n\varphi$, and the radial part must be finite at the centre, so it is $J_n(kr)$. The rim $r = a$ is held still, so $J_n(ka) = 0$. Then $ka$ must be a zero of $J_n$, $ka = j_{n,k}$. With $k = \omega/c$ the modes of the head are
$$ u_{n,k} = J_n\!\left(\frac{j_{n,k}\,r}{a}\right)\bigl(A\cos n\varphi + B\sin n\varphi\bigr)\cos\omega_{n,k}t , \qquad \omega_{n,k} = \frac{j_{n,k}\,c}{a} . $$ {#eq:bsl-drum-modes}
Each of them is a **membrane mode**: the whole head swings at one frequency, with the shape fixed and only its height changing in time. The frequency is $f_{n,k} = j_{n,k}c/(2\pi a)$. A larger head or a slacker one is lower, as a longer or slacker string is. The ratios of the frequencies do not depend on $a$ or $c$. They are the ratios of the zeros, $1$, $1.593$, $2.136$, $2.295$ and so on, the strange numbers of @fig:bsl-opening.

For $n \ge 1$ each frequency holds two modes, with $\cos n\varphi$ and with $\sin n\varphi$. The second is the first turned by half the angle between two neighbouring nodal diameters. On a perfect head the two have the same frequency. On a real head a small unevenness splits the pair into two close frequencies, and the tone beats.

::: example ex:bsl-drum-frequencies (The frequencies of a drum head)
The head of @ex:bsl-head-tension has $S = \qty{2.0e3}{N/m}$, $\sigma = \qty{0.26}{kg/m^2}$ and radius $a = \qty{15}{cm}$. Find the frequencies of its first six modes.

*Estimate.* A string as long as the diameter, with waves at the same speed, has $f = c/(4a) = \qty{146}{Hz}$. The head is held all round, which stiffens it, so its lowest frequency should be higher.

*Solution.* The wave speed is $c = \sqrt{S/\sigma} = \qty{87.7}{m/s}$, so $c/(2\pi a) = \qty{93.06}{Hz}$. Multiply by the zeros of @tbl:bsl-zeros:

| mode $(n, k)$ | (0,1) | (1,1) | (2,1) | (0,2) | (3,1) | (1,2) |
| --- | --- | --- | --- | --- | --- | --- |
| $j_{n,k}$ | 2.4048 | 3.8317 | 5.1356 | 5.5201 | 6.3802 | 7.0156 |
| $f$ (Hz) | 224 | 357 | 478 | 514 | 594 | 653 |

: The first six modes of the drum head of @ex:bsl-drum-frequencies. {#tbl:bsl-drum}

*Check.* The lowest is \qty{224}{Hz}, above the \qty{146}{Hz} of the string, as the estimate said. The ratio $f_{1,1}/f_{0,1} = 357/224 = 1.59$ matches $3.8317/2.4048 = 1.593$.
:::

## Nodal lines

A mode is still along its nodal lines, where $u_{n,k} = 0$ at every moment. The factor $\cos n\varphi$ is zero on $n$ diameters, which cut the head into $2n$ equal slices. The factor $J_n(j_{n,k}r/a)$ is zero where $j_{n,k}r/a$ is one of the earlier zeros $j_{n,1}, \dots, j_{n,k-1}$. That gives $k - 1$ circles inside the rim. So mode $(n, k)$ has $n$ nodal diameters and $k - 1$ nodal circles (@fig:bsl-drum-mode). Mode $(0, 2)$ has one circle, at $r = (2.4048/5.5201)\,a = 0.436\,a$. On the head of @ex:bsl-drum-frequencies that is \qty{6.5}{cm} from the centre. Next to each nodal line the head moves in opposite directions on its two sides.

::: figure fig:bsl-drum-mode {fig=f4-10-drum-mode width=1 interactive=bsl-drum}
The membrane mode $(1, 2)$ of a drum head. (a) The head seen at a slant at the top of its swing, with the rim held flat. One half is up and the other down, and each half changes sign again at the nodal circle. (b) The shape along the diameter $\varphi = 0$, $J_1(7.0156\,r/a)$, with its zero at $r = 0.546\,a$ (dot). In the moving figure, choose $n$ from $0$ to $3$ and $k$ from $1$ to $3$, and move the time through one period. The readouts give the frequency over the lowest, the frequency on the head of @ex:bsl-drum-frequencies, and the number of nodal diameters and circles.
:::

Sand on a vibrating plate gathers on its nodal lines, where the plate does not throw it. The same works on a drum head driven by a loudspeaker. Each frequency of @tbl:bsl-drum then draws its own pattern of diameters and circles.

## Where to strike

A stick hits the head at one point $\mathbf{r}_0$ for a moment. Right after the hit the head is still flat, but the struck point moves. Write this starting speed as a sum of modes, as Chapter 8 wrote a starting shape. By @eq:bsl-orthogonality the share of mode $\psi$ is $\psi(\mathbf{r}_0)$ divided by $\int\psi^2\,\mathrm{d}A$. A mode starts in proportion to its own height at the struck point. The energy it takes is
$$ E_{n,k} \propto \frac{\psi_{n,k}(\mathbf{r}_0)^2}{\int\psi_{n,k}^2\,\mathrm{d}A} , \qquad \psi_{n,k} = J_n\!\left(\frac{j_{n,k}\,r}{a}\right)\cos n\varphi . $$ {#eq:bsl-strike}
The rule that follows is short. A strike on a nodal line of a mode does not set that mode ringing at all.

At the centre every $J_n$ with $n \ge 1$ is zero, so a strike there feeds only the modes with $n = 0$. Of the six modes of @fig:bsl-opening only $(0, 1)$ and $(0, 2)$ ring, and the sound is a dull thump. Halfway out every mode of the six rings, but $(0, 2)$ only weakly, since its nodal circle at $0.436\,a$ passes close by (@fig:bsl-strike). The modes with $n \ge 1$ are turned so that the struck point sits on a crest of $\cos n\varphi$. Their partners with $\sin n\varphi$ have a nodal diameter through it and stay silent.

::: figure fig:bsl-strike {fig=f4-10-strike width=1}
The energy that a sharp strike gives to the six modes of @fig:bsl-opening, by @eq:bsl-strike, over the energy of mode $(0, 1)$. (a) A strike at the centre: only $(0, 1)$ and $(0, 2)$ ring, with $(0, 2)$ at $2.33$. (b) A strike halfway to the rim: $(1, 1)$ $2.50$, $(2, 1)$ $2.16$, $(0, 2)$ $0.15$, $(3, 1)$ $1.57$ and $(1, 2)$ $0.24$. The insets show where the stick hits.
:::

The ideal strike gives the higher modes as much energy as the lowest, or more. A real stick has a felt head a few centimetres wide, and it touches the head for a few milliseconds. Both smooth the strike, so it feeds the modes with short wavelengths and high frequencies less than @eq:bsl-strike says.

## Real drums

The ratios $1.593$, $2.136$ and $2.295$ are far from $2$, $3$ and $4$, so an ideal head has no clear pitch. Kettle drums, the timpani, do have one. Their head sits over a closed bowl, and it pushes air on both sides as it moves. That air adds to the mass of the head, and it adds most for the lowest modes, whose long waves drag along the thickest layer of air. The modes $(1, 1)$, $(2, 1)$ and $(3, 1)$ of a free head stand in the ratios $1 : 1.340 : 1.665$. Loaded by the air, they move to close to $2 : 3 : 4$, and the ear hears a pitch [@fletcher1998]. Mode $(0, 1)$ pushes the air like a piston and sends out its energy as sound quickly, so it dies within a fraction of a second. Players strike the head about a quarter of the way in from the rim. By @eq:bsl-strike, mode $(0, 1)$ gets a small share there, and the modes $(1, 1)$, $(2, 1)$ and $(3, 1)$, which carry the pitch, get four to eight times as much.

::: check chk:bsl-drum
1. By how much must the tension $S$ of the head of @ex:bsl-drum-frequencies change to raise its lowest frequency from \qty{224}{Hz} to \qty{262}{Hz}?
2. How many nodal diameters and circles has mode $(2, 3)$? At what radii are its circles?
3. A drum head is struck on the nodal circle of mode $(0, 2)$. Which of the six modes of @fig:bsl-opening stay silent?
:::
