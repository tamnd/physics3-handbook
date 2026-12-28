---
title: Why a principle of paths
---

Newton's second law is local in time: the force now sets the acceleration now. Hamilton's principle compares whole paths, with both ends fixed in advance. The two give the same motion, as @sec:act-principle showed. But why should the laws of motion have a form that rates whole paths at all? This section gives two answers. Light follows a rule of the same form, and quantum mechanics explains both.

## Light as the model

E3 found that light goes from one point to another along a path of stationary time (@def:rfr-least-time). For light that crosses from air into water, the time of a broken path depends on where it meets the surface. Its slope is zero where Snell's law holds (@eq:rfr-stationary). The structure is that of Hamilton's principle. Each path gets one number, the ends are fixed, and the true path makes the number stationary (@fig:act-fermat).

::: figure fig:act-fermat {fig=m3-03-fermat width=1}
Two principles of the same form. (a) Light from a point in air to a point in water. Of the broken paths through the surface (grey), the true ray (ink) takes a stationary time. (b) A ball from one hand to another in a fixed time. Of the paths between the same ends (grey), the true one (ink) has a stationary action.
:::

The likeness is not an accident of history. Hamilton worked on the optics of rays before he turned to mechanics, and his papers of 1834 and 1835 carried the method over [@hamilton1834; @hamilton1835]. Light also shows that "least" is the wrong word. A ray that reflects inside a curved mirror can take the path of longest time among its neighbours. Fermat's principle, like Hamilton's, is a principle of a stationary number.

For light the reason is known: light is a wave. Each path carries a wave whose phase grows with the time it takes. Paths near the stationary one all take nearly the same time, so their waves arrive in step and add up. Paths far from it take times that change fast from one path to the next, so their waves arrive out of step and cancel. The ray is the narrow band of paths whose waves agree.

## The sum over paths

Feynman showed in 1948 that quantum mechanics works the same way for a particle [@feynman1948]. Each path from the start to the end gets a small arrow of fixed length. The arrow turns by one full turn each time the action of the path grows by the Planck constant $h = 2\pi\hbar$. The arrows of all paths are added head to tail, and the square of the length of that sum gives the chance of the trip.

Near the stationary path the action changes only at the second order, so the arrows of nearby paths point the same way and add up. Far from it the action changes fast, the arrows point every way, and they cancel. The arrows that survive belong to the paths whose action is within a few $\hbar$ of the stationary value (@fig:act-arrows). The classical path is the place where this band sits.

::: figure fig:act-arrows {fig=m3-03-arrows width=1}
The sum over paths for the sine bends of a throw. (a) The arrow of each bent path turns by the angle $\Delta S/\hbar$, which grows as $\varepsilon^2$. (b) The arrows of the paths from $\varepsilon = -3\,\varepsilon_\hbar$ to $3\,\varepsilon_\hbar$, head to tail. The arrows of the paths near $\varepsilon = 0$ point the same way and make the long straight middle of the chain. Those far out curl up into the two ends and add little.
:::

This is the reason for Hamilton's principle, given here in words. Quantum mechanics itself starts in Q1, and the sum over paths belongs to later volumes. What matters for mechanics is the size of $\hbar$.

## The size of the quantum of action

The reduced Planck constant is $\hbar = \const{hbar}$, in the same unit as the action. How far can a path stray from the classical one before its action changes by $\hbar$? For the sine bend of @ex:act-sine-bend, @eq:act-sine-bend gives $\pi^2 m\varepsilon^2/(4T) = \hbar$, so

$$ \varepsilon_\hbar = \sqrt{\frac{4\hbar T}{\pi^2 m}} . $$ {#eq:act-eps-hbar}

Paths bent by much more than $\varepsilon_\hbar$ cancel. Paths bent by less add up, and they make the spread of the motion about the classical path.

::: example ex:act-hbar (A ball and an electron)
*Problem.* Find $\varepsilon_\hbar$ for the ball of @ex:act-throw, with $m = \qty{0.15}{kg}$ and $T = \qty{1.0}{s}$. Find it also for an electron, of mass $m_\mathrm{e} = \const{m_e}$, over \qty{1.0}{ns}. Compare each with the size of the thing that moves.

*Solution.* For the ball, @eq:act-eps-hbar gives $\varepsilon_\hbar = \qty{1.7e-17}{m}$, a hundredth of the size of a proton. The action of its true path, \qty{0.599}{J.s}, is $5.7 \times 10^{33}$ times $\hbar$. For the electron, $\varepsilon_\hbar = \qty{2.2e-7}{m}$, two thousand times the size of an atom, \qty{1e-10}{m}.

*Check.* $\varepsilon_\hbar$ goes as $1/\sqrt{m}$, and the electron is $1.6 \times 10^{29}$ times lighter than the ball. So its spread is $4 \times 10^{14}$ times larger, before the change of $T$. The time is $10^9$ times shorter, which takes back a factor $3 \times 10^4$. Together they give $1.3 \times 10^{10}$, and $\qty{1.7e-17}{m} \times 1.3 \times 10^{10} = \qty{2.2e-7}{m}$, as found.
:::

So a ball has a sharp path, and the sum over paths gives back Hamilton's principle with no visible spread. An electron in an atom has an action of a few $\hbar$, and no single path. Mechanics is the limit in which the action is huge on the scale of $\hbar$. This is why the action, an odd quantity at first sight, matters so much: it is the number that the quantum world counts in.

::: check chk:act-why
1. Find $\varepsilon_\hbar$ for a grain of dust of \qty{1.0}{\micro g} over \qty{1.0}{s}.
2. Through how many full turns does the arrow of the true throw of @ex:act-throw turn?
3. Why do the arrows of paths far from the stationary path cancel, while those near it add up?
4. A ray reflects inside a curved mirror along a path of longest time among its neighbours. What does this say about the word "least" in a principle of paths?
:::
