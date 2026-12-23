---
title: What the experiments show
---

Light takes electrons out of a metal, and Chapter 1 left an odd fact about them (@sec:cri-light-electrons). In 1902 Lenard found that light of more power frees more electrons, but their largest energy stays the same. Why does the power of the light not change the energy of each electron? Before we look for an answer, we need the facts in exact form. So this section describes the measurement with a modern phototube and collects the five results that any theory of the effect must explain. We give them for potassium in the light of a mercury lamp. The experiments of 1900 to 1916 used this metal and this source often.

## The phototube

Light that falls on a metal can free electrons from its surface. This is the **photoelectric effect**, and the electrons that leave are photoelectrons. To measure it, we use a phototube, @fig:pho-phototube. Its glass bulb holds a vacuum, so the electrons do not hit molecules of air and the surface of the metal stays clean. The cathode is a large plate of the metal, or a thin layer of it on the inside of the bulb. The anode is a small wire or ring that collects the electrons. A source of variable voltage sets the potential $V$ of the anode with respect to the cathode. A sensitive meter reads the current $I$ in the circuit. This current is small, of the order of nanoamperes to microamperes.

::: figure fig:pho-phototube {fig=q1-04-phototube width=1 interactive=phototube alt="A scheme of a glass vacuum tube with a metal plate on the left, the cathode, and a metal plate on the right, the anode. Wavy lines of light come down from the upper left through the glass and fall on the cathode. Three electrons leave the cathode and fly to the anode. Below the tube a wire joins the cathode through a current meter, labelled I, and a source of variable voltage, labelled V, to the anode."}
A phototube in its circuit, a scheme not to scale. Light falls on the cathode and frees electrons, which fly to the anode. A source of variable voltage sets the potential $V$ of the anode with respect to the cathode, and a meter reads the current $I$.
:::

When $V$ is positive, the anode attracts the electrons, and all the electrons that leave the cathode reach it. When $V$ is negative, the anode pushes the electrons back. An electron that leaves the cathode with the kinetic energy $K$ loses energy to the field on its way. It reaches the anode only if $K$ is more than $e|V|$, where $e$ is the elementary charge. As $V$ becomes more negative, fewer electrons arrive, and at one voltage the current stops.

The voltage at which the current stops, taken as a positive number $V_0$, is the **stopping potential**. At $V = -V_0$ even the fastest electrons turn back, so the largest kinetic energy of the electrons is

$$
K_\mathrm{max} = eV_0.
$$ {#eq:pho-kmax}

So the stopping potential is a measure of an energy. An electron with the energy $K_\mathrm{max} = \qty{1}{eV}$ stops at $V_0 = \qty{1}{V}$. In this section $V$ is the voltage that the source applies. But two different metals in contact also have a small voltage between them, the contact potential, and it adds to $V$. Section 4 shows how Millikan measured it and took it into account.

::: example ex:pho-reading (What a reading says)
In a phototube the current stops at $V = \qty{-0.76}{V}$, and with $V = \qty{+5}{V}$ the meter reads $\qty{2.0}{\micro A}$. Find the largest speed of the electrons and the number of electrons that leave the cathode each second.

By @eq:pho-kmax, $K_\mathrm{max} = eV_0 = \qty{0.76}{eV} = \qty{1.22e-19}{J}$. The electrons are slow against $c$, so $K = \frac{1}{2}mv^2$ holds with the mass $m_\mathrm{e}$ of the electron, and $v_\mathrm{max} = \sqrt{2K_\mathrm{max}/m_\mathrm{e}} = \qty{5.2e5}{m/s}$. With $V = \qty{+5}{V}$ all the electrons reach the anode, so each second $I/e = \qty{2.0e-6}{A}/\const{e} = 1.25 \times 10^{13}$ electrons leave the cathode. The current tells the number of electrons; the stopping potential tells the energy of the fastest one.
:::

## Current against voltage

@fig:pho-iv-intensity shows the current against the voltage for light of one colour, the violet line of mercury at $\qty{404.7}{nm}$, at two powers. The curves come from a simple model of the tube, @der:pho-retarding, with the stopping potential of potassium in this light. They have the shape of measured curves, but they are not measurements.

::: figure fig:pho-iv-intensity {fig=q1-04-iv-intensity width=1 alt="Two panels. Left panel: the current I in microamperes, from 0 to 2.2, against the anode voltage V from minus 1.5 to 3 volts. Two curves start at zero at V equal to minus V0, minus 0.76 volts, rise smoothly and become flat at V equal to 0: the upper curve, labelled 2P, at 2.0 microamperes, and the lower, labelled P, at 1.0 microampere. Right panel: the saturation current against the power of the light from 0 to 120 microwatts; two points, 1.0 microampere at 50 microwatts and 2.0 at 100, lie on a straight line from the origin."}
The current of a phototube with a potassium cathode in violet light of $\qty{404.7}{nm}$, from a model, not a measurement. (a) The current against the voltage of the anode for two powers of the light. Both curves reach zero at the same voltage, $-V_0$. (b) The saturation current against the power of the light: a straight line through zero.
:::

Two facts show in the plot. First, at large positive $V$ the current no longer grows: every electron that leaves the cathode reaches the anode. This largest current is the saturation current $I_\mathrm{s}$. It is proportional to the power of the light, panel (b): twice the power frees twice as many electrons each second. Second, the two curves reach zero at the same voltage. The stopping potential, and so the largest energy of the electrons, does not depend on the power of the light. Lenard saw both facts in 1902 over a wide range of the power of his arc lamp [@lenard1902].

Look at the curves near the stopping potential: the current does not drop to zero at a sharp step. This is because the electrons leave the metal with a range of energies and in a range of directions. Only the motion from the cathode towards the anode works against the field. So only the part of the energy in this motion counts. A model shows the shape.

::: derivation der:pho-retarding (The shape of the current near the stopping potential)
Take a flat cathode and a flat anode, parallel and close. Let the electrons leave the cathode with kinetic energies spread evenly from 0 to $K_\mathrm{max}$. Let their directions follow Lambert's law. In it, the number of electrons per unit solid angle is proportional to $\cos\theta$, where $\theta$ is the angle from the normal. Only the motion along the normal works against the field. An electron with the energy $K$ at the angle $\theta$ has the energy $K\cos^2\theta$ in this motion. With $u = \cos^2\theta$, Lambert's law makes $u$ evenly spread from 0 to 1. Let $E = e|V|$. Then an electron with the energy $K$ reaches the anode against the voltage $-|V|$ with the probability $1 - E/K$, if $K > E$. The mean of this probability over $K$ from $E$ to $K_\mathrm{max}$, with the weight $1/K_\mathrm{max}$, is

$$
\frac{I}{I_\mathrm{s}} = 1 - x + x\ln x, \qquad x = \frac{e|V|}{K_\mathrm{max}},
$$ {#eq:pho-retarding}

for $-V_0 \le V \le 0$. For $V \ge 0$, $I = I_\mathrm{s}$.
:::

At $x = 1$, @eq:pho-retarding gives $I = 0$, and its slope $\ln x$ is also zero there: the curve meets the axis without a corner. So near $-V_0$ the current stays small over a range of voltages. A meter with some noise reads it as zero a little before $-V_0$. This makes the stopping potential the hardest number of the experiment to read well. The model holds only for its assumptions. In a real tube the anode is smaller than the cathode, and the field is not uniform. The energies are not spread evenly either. So the shape changes, but the curve still meets the axis smoothly.

## The colour of the light

@fig:pho-iv-colours shows the same tube in three lines of mercury: ultraviolet $\qty{365.0}{nm}$, violet $\qty{404.7}{nm}$ and blue $\qty{435.8}{nm}$. Now the stopping potential changes: the shorter the wavelength, the larger $V_0$. In the green line, $\qty{546.1}{nm}$, a potassium cathode gives no current at any voltage and at any power. Each metal has a lowest frequency of light, the **threshold frequency** $\nu_0$, below which it sends out no electrons. For potassium $\nu_0$ is in the green; for zinc and copper it is in the ultraviolet, which is why Hallwachs needed ultraviolet light (@sec:cri-light-electrons).

::: figure fig:pho-iv-colours {fig=q1-04-iv-colours width=1 alt="A plot of the current I in microamperes, from 0 to 2.2, against the anode voltage V from minus 1.5 to 2 volts, with three curves. Each starts at zero at a negative voltage, rises smoothly and becomes flat at V equal to 0. The curve for 365.0 nm starts at minus 1.10 volts and is flat at 1.2 microamperes; the curve for 404.7 nm starts at minus 0.76 volts and is flat at 2.0; the curve for 435.8 nm starts at minus 0.54 volts and is flat at 1.5."}
The current of the same model phototube with a potassium cathode in three lines of mercury. Light of a shorter wavelength needs a larger voltage to stop the electrons. The saturation currents depend on the power of each line and are drawn different on purpose.
:::

The stopping potential against the frequency $\nu = c/\lambda$ of the light is a straight line, @fig:pho-v0-nu. Millikan showed this in 1916 with great care, and Section 4 fits his points. The line meets the axis at $\nu_0$. Below $\nu_0$ there are no electrons and so no stopping potential. The slope of the line is the same for every metal; only $\nu_0$ changes.

::: figure fig:pho-v0-nu {fig=q1-04-v0-nu width=0.8 alt="A plot of the stopping potential V0 in volts, from 0 to 3, against the frequency nu of the light from 0 to 12 times 10 to the 14 hertz. The potential is zero from 0 up to the threshold nu0 at 5.56 times 10 to the 14 hertz, where the words no electrons are written above the axis. From nu0 a straight line rises to 2.66 volts at 12 times 10 to the 14 hertz; it is labelled slope h over e."}
The stopping potential against the frequency of the light, as Einstein's equation of Section 3 gives it for potassium, with the work function of @fig:pho-work-functions. Below the threshold frequency $\nu_0$ no electrons leave the metal. Section 4 shows the measured points of Millikan.
:::

## Five results

The measurements of 1900 to 1916 give five results for a clean metal in a vacuum.

1. The saturation current is proportional to the power of the light, at a fixed frequency.
2. The stopping potential does not depend on the power of the light.
3. The stopping potential grows linearly with the frequency of the light, with a slope that is the same for all metals.
4. Below a threshold frequency $\nu_0$, which depends on the metal, no electrons leave, at any power.
5. The electrons leave as soon as the light arrives. No delay has been measured, also in dim light, where the current is small.

A wave theory of light predicts the first result. It does not predict the other four, as the next section shows (@sec:pho-waves-fail).

::: check chk:pho-observations
1. The current of a phototube stops at $V = \qty{-1.5}{V}$. What is the largest kinetic energy of the electrons, in eV and in J?
2. The power of the light falls to a third. What happens to the saturation current and to the stopping potential?
3. Why is the stopping potential harder to read than the saturation current?
:::
