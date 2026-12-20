---
title: Misconceptions
---

Five wrong ideas about coils and AC circuits are common, also among students who can solve the problems of this chapter. Each one below comes with the evidence against it.

::: misconception mis:lac-coil-resists-current (A coil resists the current)
A coil resists a change of the current, not the current. Its voltage is $L\,\mathrm{d}I/\mathrm{d}t$ (@eq:lac-inductor-voltage), which is zero for a steady current, so an ideal coil passes a steady current as a plain wire does (@sec:lac-lr). Only the resistance of its wire limits a steady current. For an alternating current the reactance $\omega L$ grows with the frequency, so the coil limits a fast swing much more than a slow one (@sec:lac-ac).
:::

::: misconception mis:lac-voltages-add (The voltages of an AC series circuit add as numbers)
In @ex:lac-driven at $\qty{2.00}{kHz}$, the resistor, the coil and the capacitor have the amplitudes $\qty{0.212}{V}$, $\qty{2.66}{V}$ and $\qty{1.69}{V}$. They add to $\qty{4.56}{V}$, but the source has $\qty{1.0}{V}$. The three voltages peak at different moments, so their amplitudes do not add. Their phasors add as arrows, and the sum of the arrows has the length of the voltage of the source (@fig:lac-phasors, @sec:lac-ac). Kirchhoff's rule of loops holds at each moment, not for the amplitudes.
:::

::: misconception mis:lac-infinite-current (At resonance the current is infinite)
At resonance the voltages of the coil and the capacitor cancel, and the impedance is $R$, not zero. The current is $V_0/R$ (@sec:lac-ac). It is large when $R$ is small, but every real circuit has the resistance of its wire, and the resistance turns the energy into heat as fast as the source gives it. A large $Q$ gives a large voltage across the capacitor, $QV_0$ (@eq:lac-vc-res), and this voltage, not an infinite current, can break a capacitor at resonance.
:::

::: misconception mis:lac-power-vi (The power of an AC circuit is $V_\mathrm{rms}I_\mathrm{rms}$)
The mean power is $V_\mathrm{rms}I_\mathrm{rms}\cos\varphi$ (@eq:lac-power in @sec:lac-power). The product $V_\mathrm{rms}I_\mathrm{rms}$ is the mean power only when the current is in step with the voltage, as in a resistor. The motor of @ex:lac-motor takes $\qty{8.15}{A}$ at $\qty{230}{V}$, so $V_\mathrm{rms}I_\mathrm{rms} = \qty{1875}{V.A}$, but its mean power is $\qty{1500}{W}$. An ideal coil takes no mean power at all, whatever its current.
:::

::: misconception mis:lac-lc-waste (A coil and a capacitor waste energy)
An ideal coil stores energy in its magnetic field and an ideal capacitor in its electric field, and each gives all of it back in the next quarter of a period (@sec:lac-energy, @fig:lac-power-curves in @sec:lac-power). Their mean power is zero. Only resistance turns electric energy into heat: in a series RLC circuit the whole mean power is $RI_\mathrm{rms}^2$. A real coil does lose some energy, in the resistance of its wire and in the eddy currents of its core, but that loss is a resistance in series, not a property of the inductance.
:::
