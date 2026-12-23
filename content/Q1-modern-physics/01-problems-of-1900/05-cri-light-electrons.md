---
title: Light that frees electrons
---

Shine ultraviolet light on a clean zinc plate that carries a negative charge, and the plate loses its charge in seconds. Shine bright red light on it, a thousand times more power, and nothing happens. Light takes electrons out of metals, and the way it does so disagrees with the wave theory of light on three counts. Chapter 4 studies the effect in detail and measures it with an LED. This section gives the facts known by 1902 and the predictions of the wave theory.

## Hertz, Hallwachs and Lenard

In 1887 Heinrich Hertz was doing the experiments that showed electromagnetic waves. He saw that a spark jumped a gap more easily when ultraviolet light from another spark fell on the gap [@hertz1887]. A year later Wilhelm Hallwachs showed that ultraviolet light discharges a zinc plate with a negative charge but not one with a positive charge [@hallwachs1888]. So light takes negative charge out of the metal. By 1900 Thomson and Philipp Lenard had measured the ratio of charge to mass of these carriers in electric and magnetic fields. It was the ratio of the electron (@sec:cri-new-rays).

In 1902 Lenard measured the energy of these electrons [@lenard1902]. @fig:cri-lenard shows the idea of his apparatus. Light from a carbon arc passes through a quartz window, which lets ultraviolet light through, and falls on a metal plate in a vacuum. The electrons that leave the plate fly to a collector. A voltage $V$ between the plate and the collector slows them down. When $V$ is large enough, even the fastest electrons turn back, and the current stops. That voltage gives the largest kinetic energy of the electrons, $K_\mathrm{max} = eV$.

::: figure fig:cri-lenard {fig=q1-01-lenard width=0.8 alt="A sketch of a glass vacuum tube. Light enters from the left through a quartz window and falls on a metal plate. Electrons leave the plate and fly to a collector on the right. A battery with a variable voltage V and a current meter are connected between the plate and the collector, with the collector negative, so that the voltage slows the electrons."}
The idea of Lenard's apparatus of 1902, a sketch, not his drawing. Ultraviolet light frees electrons from the plate. A voltage $V$ that makes the collector negative slows the electrons; the current stops when $eV$ equals the largest kinetic energy of the electrons.
:::

Lenard varied the brightness of the light over a wide range. He found three results.

1. The current, the number of electrons per second, is proportional to the power of the light.
2. The largest kinetic energy of the electrons does not depend on the power of the light. Lenard suspected that it depends on the colour of the light; Chapter 4 shows that it grows with the frequency.
3. The energies were of a few electronvolts, the scale of the energy that binds an electron in a metal.

@fig:cri-iv-sketch shows these results as a sketch of the current against the voltage.

::: figure fig:cri-iv-sketch {fig=q1-01-iv-sketch width=0.8 alt="A sketch of the current against the voltage that slows the electrons. Two curves for bright and dim light of the same colour: both are flat at large negative voltage, where every electron reaches the collector, with the bright curve higher, and both fall to zero at the same voltage. A third curve for light of a shorter wavelength falls to zero at a larger voltage."}
The results of an experiment like Lenard's as a sketch, not his data. Bright and dim light of one colour stop at the same voltage; only the current differs. Light of a shorter wavelength needs a larger voltage to stop the electrons. Chapter 4 measures these curves.
:::

## What the wave theory predicts

In the wave theory, light is a field that spreads its energy over the whole wave front. The electric field of the wave shakes the electrons in the metal, and an electron leaves when it has taken enough energy from the field. This picture makes three predictions.

1. Brighter light has a stronger field, so it shakes the electrons harder and gives them more energy. The largest energy should grow with the power of the light.
2. Any light, of any colour, can shake an electron free if it is bright enough or if it shines long enough.
3. In dim light an electron needs time to collect enough energy, so the current should start some time after the light is switched on.

All three predictions disagree with the measurements. The largest energy does not depend on the power (Lenard). Bright red light frees no electrons from zinc, however long it shines. And the current starts without a delay that anyone could measure. The third disagreement is the sharpest, and an estimate shows its size.

::: estimate est:cri-delay (How long would an electron wait?)
Take an electron in a metal to collect the energy of the light that falls on the area of one atom, about $\qty{1e-20}{m^2}$. To leave, it needs about $\qty{2}{eV} = \qty{3.2e-19}{J}$. How long does it wait in light of $\qty{1}{W/m^2}$, about the power per unit area of the light in a lit room?

The power on the atom is $\qty{1}{W/m^2} \times \qty{1e-20}{m^2} = \qty{1e-20}{W}$, so the time is

$$
t = \frac{\qty{3.2e-19}{J}}{\qty{1e-20}{W}} = \qty{32}{s}.
$$

In light a thousand times dimmer it is $\qty{3.2e4}{s}$, about 9 hours.
:::

In 1928 Ernest Lawrence and Jesse Beams switched the light on and off in a few nanoseconds [@lawrence1928]. They found that the electrons leave less than $\qty{3e-9}{s}$ after the light reaches the metal. With dim light the current is small, but it starts at once. The energy of the light does not arrive spread over the wave front; an electron takes a whole portion at once. Chapter 4 shows that the portion has the energy $h\nu$ and names the effect the photoelectric effect.

::: check chk:cri-light-electrons
1. What does the voltage at which the current stops measure?
2. What does the wave theory predict when the power of the light doubles, for the current and for the largest energy of the electrons? What did Lenard find?
3. In the estimate of @est:cri-delay, how long would the electron wait in light of $\qty{0.1}{W/m^2}$?
:::
