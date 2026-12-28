---
title: A state is a vector
---

You and a friend share a source of single photons. You have mounted your films along the horizontal and the vertical direction. Your friend likes the diagonals and has turned everything by $45°$. You both study the same photon, and you both write down two amplitudes. The two lists do not agree. This section finds the thing that both of you describe.

## One photon, two lists

Call a photon that passes your horizontal film for sure $\lvert\mathrm{H}\rangle$, and one that passes the vertical film for sure $\lvert\mathrm{V}\rangle$. Such a sign is called a *ket*. Paul Dirac invented it [@dirac1939]. Between the bar and the angle bracket you write anything that names the state: a letter, a number, an arrow. For a state without a special name we write $\lvert\psi\rangle$, "ket psi". The ket is the **state vector** of the photon.

A photon with the direction $\alpha$ passes your horizontal film with the amplitude $\cos\alpha$ and your vertical one with $\sin\alpha$. So we build it from the two kets as you build an arrow from its two parts:
$$ \lvert\alpha\rangle = \cos\alpha\,\lvert\mathrm{H}\rangle + \sin\alpha\,\lvert\mathrm{V}\rangle . $$ {#eq:brk-alpha}
For any state of one photon we write
$$ \lvert\psi\rangle = a\,\lvert\mathrm{H}\rangle + b\,\lvert\mathrm{V}\rangle . $$ {#eq:brk-ket}
$a$ and $b$ are the *components* of the state. Each one is an amplitude, and $|a|^2$ and $|b|^2$ are the probabilities of the two answers. So
$$ |a|^2 + |b|^2 = 1 . $$ {#eq:brk-one}
$\lvert\mathrm{H}\rangle$ and $\lvert\mathrm{V}\rangle$ together are a *basis*. Every state is a sum of them, and they exclude each other: a photon in the state $\lvert\mathrm{H}\rangle$ never passes the vertical film.

A ket is no arrow in the room, although for a photon the two look the same. It is a vector in a wider sense. You can multiply it by a number and add another one, and the result is again of the same kind. Nothing more is asked of a vector (math3:A1, Chapter 4). In Chapter 2 you did both with wave functions, and called the result a [[superposition-of-states]].

## Turn the axes

Your friend has the basis $\lvert\beta\rangle$ and $\lvert\beta + 90°\rangle$ with $\beta = 45°$. Which numbers stand in the second list? Draw the arrow of the photon first. Then draw both pairs of axes, @fig:brk-two-bases. The arrow does not move when the axes turn. Only its shadows change.

::: figure fig:brk-two-bases {fig=q2-05-two-bases width=1 interactive=brk-basis}
One state and two lists. The accent arrow is the same in both panels. (a) In your basis its components are 0.6 and 0.8. (b) In the basis of your friend, turned by $45°$, they are 0.99 and 0.14.
:::

::: derivation der:brk-turn (New components from old ones)
By @eq:brk-alpha the kets of the new basis are $\lvert\beta\rangle = \cos\beta\,\lvert\mathrm{H}\rangle + \sin\beta\,\lvert\mathrm{V}\rangle$ and $\lvert\beta + 90°\rangle = -\sin\beta\,\lvert\mathrm{H}\rangle + \cos\beta\,\lvert\mathrm{V}\rangle$. We need them the other way round. Multiply the first by $\cos\beta$, the second by $\sin\beta$, and subtract. Then multiply the first by $\sin\beta$, the second by $\cos\beta$, and add:
$$ \lvert\mathrm{H}\rangle = \cos\beta\,\lvert\beta\rangle - \sin\beta\,\lvert\beta + 90°\rangle , \qquad \lvert\mathrm{V}\rangle = \sin\beta\,\lvert\beta\rangle + \cos\beta\,\lvert\beta + 90°\rangle . $$
Put this into $a\,\lvert\mathrm{H}\rangle + b\,\lvert\mathrm{V}\rangle$ and collect what stands in front of each new ket.
:::

The components in the turned basis are
$$ a' = a\cos\beta + b\sin\beta , \qquad b' = -a\sin\beta + b\cos\beta . $$ {#eq:brk-turn}
For $a = \cos\alpha$ and $b = \sin\alpha$ this gives $a' = \cos(\alpha - \beta)$. The square of this is Malus's law for the angle between the photon and the film of your friend. So @eq:brk-turn knows all films at once. Your two numbers are enough to foretell what happens at any film, and so are the other two.

::: example ex:brk-friend (The list of your friend)
You have $a = 0.6$ and $b = 0.8$. With $\beta = 45°$ both the sine and the cosine are 0.7071. So your friend writes
$$ a' = 0.7071 \times (0.6 + 0.8) = 0.990 , \qquad b' = 0.7071 \times (-0.6 + 0.8) = 0.141 . $$
The squares are 0.98 and 0.02, and their sum is 1. As a check, look at the angles. Your numbers belong to the direction $53.1°$. This is $8.1°$ away from the first axis of your friend, and $\cos 8.1° = 0.990$.
:::

A photon at $45°$ is a superposition for you. For your friend it is one of the two basis states, as simple as a state can be. So it makes no sense to ask if a state "is" a superposition. You must say of what.

## Components with a phase

E1 knows light that no arrow can show. Let the two parts of the field be equally large, and let one of them come a quarter of a period later (@eq:emw-two-components). Then the tip of the field goes round a circle. For a complex amplitude a quarter of a period is a factor $i$ or $-i$. So there are two circular states, and in them the light turns in opposite senses:
$$ \lvert\mathrm{C}_+\rangle = \frac{1}{\sqrt2}\bigl(\lvert\mathrm{H}\rangle + i\,\lvert\mathrm{V}\rangle\bigr) , \qquad \lvert\mathrm{C}_-\rangle = \frac{1}{\sqrt2}\bigl(\lvert\mathrm{H}\rangle - i\,\lvert\mathrm{V}\rangle\bigr) . $$ {#eq:brk-circular}
The components of a ket are complex numbers in general. You can draw each one as the hand of a clock, @fig:brk-clock. The length of the hand is the size of the amplitude, and its direction is the phase.

::: figure fig:brk-clock {fig=q2-05-clock width=1}
Four states of a photon. For each one the left clock shows the component along $\lvert\mathrm{H}\rangle$, and the right clock the one along $\lvert\mathrm{V}\rangle$. The phase is zero when the hand points to the right, and it grows against the sense of a real clock. (a) $45°$, (b) $135°$, (c) $\lvert\mathrm{C}_+\rangle$. (d) Both hands of (c) turned by the same angle of $60°$: this is the same state as (c).
:::

All the hands in the figure have the same length. A horizontal or a vertical film cannot tell these states apart, because each photon passes with the probability $\frac12$. The difference is in the angle between the two hands. A film at $45°$ sees it: it passes all photons of (a), none of (b), and half of (c).

Now turn both hands by the same angle, that is, multiply $a$ and $b$ by the same number $e^{i\gamma}$. By @eq:brk-turn both new components get this factor too, whatever $\beta$ is. All probabilities stay as they were. So the two lists describe one state. Only the angle between the hands counts. You know the simplest case. Turn a photon by $180°$, and $a$ and $b$ both change their sign. But a film cannot say which end of its axis is up.

## A wave function is a list

In @sec:sst-matrix a computer stored a wave function as a list. It cut the axis into cells of the length $h$, and kept one number $\psi_j$ for each cell. The probability to find the particle in the cell $j$ is the density times the length, $|\psi_j|^2h$. So $\psi_j\sqrt h$ is an amplitude, the amplitude for "it is in cell $j$". Write $\lvert j\rangle$ for a particle that is in the cell $j$ for sure. Then
$$ \lvert\psi\rangle = \sum_j \psi_j\sqrt h\;\lvert j\rangle , \qquad \sum_j |\psi_j|^2h = 1 . $$ {#eq:brk-grid}
Compare this with @eq:brk-ket and @eq:brk-one. It is the same thing. A photon has two components, and a particle on a grid has one for each cell. The states $\lvert j\rangle$ exclude each other, as $\lvert\mathrm{H}\rangle$ and $\lvert\mathrm{V}\rangle$ do. The norm of the wave function says that the vector has the length 1.

And the list for the cells is only one of many. @fig:brk-bars shows a particle in a box in the state $(\psi_1 + \psi_2)/\sqrt2$. Asked for its place, it has an amplitude for each cell. Asked for its energy, it has an amplitude for each level, and these are the numbers $c_n$ of @eq:sst-sum. The first list has 16 entries, the second one has two that count. Yet they describe the same state, as your list and that of your friend do. The change from one list to the other is a turn of the axes in a space with many directions.

::: figure fig:brk-bars {fig=q2-05-bars width=1}
One state of a particle in a box, in two bases. (a) The amplitude for each of 16 cells. The curve is the wave function times $\sqrt h$. (b) The amplitude for each level of the box. This list has only two entries that are not zero.
:::

The space of all states of a system has a name in mathematics, Hilbert space (math3:N7, Chapter 2). For the polarization of a photon it has two dimensions, and for the box it has endlessly many. What happens when the cells become narrower and narrower needs some care, and we come back to it. The rules of this section and the next one stay the same.

::: check chk:brk-kets
1. A photon has the components $(1, 0)$ in your basis. Which components does it have for a friend whose films are turned by $30°$?
2. Which of these lists belong to the same state: $(0.6, 0.8)$, $(-0.6, -0.8)$, $(0.6, -0.8)$, $(0.6i, 0.8i)$?
3. A particle on a grid of four cells has four equal amplitudes. How large are they, if they are real and positive?
:::
