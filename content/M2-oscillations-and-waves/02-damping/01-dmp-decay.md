---
title: Why a swing stops
---

Listen to a swing that nobody pushes any more. The hooks creak, and the seat pushes the air aside. A guitar string bends the wood of the guitar, and the wood pushes the air. A car body pumps oil through the small holes of its shock absorbers. Each of these forces opposes the motion, so it takes energy out of the oscillation. The oscillator of Chapter 1 felt none of them. The only force on it was the force of the spring, and its energy $\tfrac12 kA^2$ stayed the same forever. No real oscillator does that. The loss of the energy of an oscillation to such forces is called **damping**.

## The record of a decay

Now watch the swing, and note the amplitude of each swing, the largest angle that it reaches on one side. @fig:dmp-swing-peaks shows what such a record looks like when each swing keeps the same fraction of the amplitude of the swing before. Here the fraction is 0.933, so the amplitude halves in 10 swings, halves again in the next 10, and is one eighth after 30.

::: figure fig:dmp-swing-peaks {fig=m2-02-swing-peaks width=1}
The amplitude of a swing that keeps the same fraction, 0.933, of its amplitude in each swing, computed from that rule. (a) The amplitude $A_n$ of swing $n$, as a fraction of the first: it halves every 10 swings. (b) The same points on a logarithmic scale lie on a straight line.
:::

A quantity that falls by the same fraction in each equal step of time falls [exponentially]{.idx key="exponential decay"}, as the charge of a capacitor or the number of nuclei of a radioactive sample does. On a [logarithmic scale]{.idx} an exponential is a straight line, @fig:dmp-swing-peaks(b). So the first test of a record of a decay is to plot the logarithm of the amplitude against time. A straight line says that the oscillator loses a fixed fraction of its amplitude in each swing. A curve that bends says that it does not, and @sec:dmp-friction-laws looks at the forces that make it bend.

## Which force takes the energy?

M1, Chapter 4, gave two laws for the drag of a fluid on a body (@mod:drag). [Linear drag]{.idx key="drag!linear"}, $F = bv$, holds for a small body that moves slowly through a viscous fluid. [Quadratic drag]{.idx key="drag!quadratic"}, $F = \tfrac12 C_\mathrm{D}\rho A v^2$, holds for a large body that moves fast. The [Reynolds number]{.idx} $\mathrm{Re} = \rho v d/\eta$ tells which one applies. A child on a swing moves at about $\qty{2}{m/s}$ at the bottom, and with $d \approx \qty{0.4}{m}$ in air $\mathrm{Re} \approx 5 \times 10^4$. That is far into the range of quadratic drag. A ball of 1 cm swinging at $\qty{10}{cm/s}$ has $\mathrm{Re} \approx 70$, between the two laws. Even for the ball, @fig:stokes-vs-quadratic shows that quadratic drag is already the larger of the two above $\qty{7.7}{cm/s}$.

So the drag of air on a swinging body is seldom linear in the speed. Still, in this chapter we take a drag force proportional to the velocity,
$$ F = -bv , $$ {#eq:dmp-linear-drag}
for three reasons. First, several real losses do follow it. A body that moves slowly in oil or honey feels linear drag. A [copper plate that moves past a magnet]{.idx key="eddy-current brake"} feels a braking force proportional to its speed at low speed, from the currents that the motion drives in it. A resistor in a circuit takes energy at a rate set by the square of the current, as linear drag does with the square of the speed. E1, Chapter 11, uses this chapter for that reason. The shock absorber of a car is built to give a force that grows about linearly with the speed of its piston [@slaski2011]. Second, a force that is linear in $v$ keeps the equation of motion linear, and we can solve it exactly. Third, many weak losses of other kinds, such as the internal friction of a string, act on average like a linear drag over each cycle, as @sec:dmp-energy-q shows.

You can test this model yourself. Linear damping makes the amplitude fall by the same fraction in each swing, as in @fig:dmp-swing-peaks. Friction at a pivot and quadratic drag do not, and @lab:dmp-pendulum-decay uses this difference to tell them apart in a real pendulum.

::: check chk:dmp-decay
1. A swing keeps 0.90 of its amplitude in each swing. What fraction of the first amplitude is left after 5 swings?
2. A pendulum bob of diameter $\qty{2}{cm}$ moves at $\qty{0.3}{m/s}$ through air, with $\rho = \qty{1.2}{kg/m^3}$ and $\eta = \qty{1.8e-5}{Pa s}$. Find its Reynolds number. Which law of drag is closer?
3. A plot of $\ln A$ against the number of the swing bends down more and more steeply. Does the oscillator lose a larger or a smaller fraction of its amplitude in each swing as it slows?
:::
