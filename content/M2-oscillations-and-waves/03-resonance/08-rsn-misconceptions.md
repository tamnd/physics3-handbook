---
title: Misconceptions
---

Five [wrong ideas]{.idx key="misconceptions!about resonance"} about resonance are common, also among students who can solve the problems of this chapter. Each one below comes with the evidence against it.

::: misconception mis:rsn-infinite (At resonance the amplitude becomes infinite)
Only an oscillator with no damping at all would grow without limit. With damping, the drive at $\omega_0$ gives the steady amplitude $Q\,F_0/k$ of @eq:rsn-amplitude-at-resonance (@sec:rsn-response). In the steady state the drag takes away exactly the energy that the drive gives in each cycle. A glass with $Q = 900$, like the model glass of @sec:rsn-glass-lab, swings about 900 times as far as a steady force of the same size would bend it. The amplitude also needs time to grow, about $2Q/\omega_0$ by @eq:rsn-rise-time, so a short drive never reaches even that. A real structure that swings far changes its own damping and stiffness, and often breaks, before any formula for an ideal spring says it should.
:::

::: misconception mis:rsn-in-step (At resonance the motion is in step with the force)
At $\omega_0$ the displacement lags behind the force by a quarter of a period, $\delta = \pi/2$ (@eq:rsn-lag, @sec:rsn-driven). What is in step with the force is the velocity. That is why the drive gives the most power at $\omega_0$: the force pushes forward exactly when the mass moves forward (@sec:rsn-power). The displacement is in step with the force only far below resonance, and opposite to it far above. A push on a swing does the most work when the swing passes the bottom at full speed, in the direction it moves.
:::

::: misconception mis:rsn-peak-exact (The amplitude always peaks exactly at the natural frequency)
The amplitude peaks a little below $\omega_0$, at $\omega_\mathrm{peak} = \omega_0\sqrt{1 - 1/2Q^2}$ by @eq:rsn-peak (@sec:rsn-response). For $Q = 2$ that is $0.935\,\omega_0$, and for $Q < 1/\sqrt2$ the amplitude has no peak at all. The mean power and the amplitude of the velocity peak exactly at $\omega_0$. The free oscillator rings at yet another frequency, $\omega_\mathrm{d}$ of Chapter 2. For a high $Q$ the three frequencies differ by less than the width of the resonance, and the difference does not matter. For a seismometer or a car on its springs, with $Q$ near 1, it does.
:::

::: misconception mis:rsn-tacoma (The Tacoma Narrows bridge fell because the wind pushed at its natural frequency)
The wind on 7 November 1940 was steady, about $\qty{70}{km/h}$, and the vortices it shed from the deck came at about $\qty{1}{Hz}$, five times the frequency of the twist at $\qty{0.20}{Hz}$ [@billah1991]. There was no periodic force at the frequency of the twist. The twist itself made the force: the wind on the twisted deck pushed in step with the velocity of the twist, a negative damping called flutter (@sec:rsn-applications). The bridge chose the frequency, and the steady wind gave the energy. The sway of the Millennium Bridge was of the same kind, with walkers in place of the wind.
:::

::: misconception mis:rsn-sharp-fast (A sharp resonance answers fast)
A sharp resonance is a slow one. The width and the time to respond are tied by @eq:rsn-width-time, $\Delta f\,\tau = 1/2\pi$ (@sec:rsn-transients). The model glass of the lab, with $f_0 = \qty{810}{Hz}$ and $Q = 900$, needs $2Q/\omega_0 = \qty{0.35}{s}$ to build its ring to 63 percent. A tower with $f_0 = \qty{0.15}{Hz}$ and $Q = 50$ needs $2Q/\omega_0 = 100/(2\pi\times\qty{0.15}{Hz}) = \qty{106}{s}$, so a single gust cannot make it sway far. A narrow resonance is selective, but it pays for that with patience.
:::
