---
title: Charges in a field
---

Let go of an electron between two charged plates, and it speeds up toward the positive plate. Send it in from the side, and its path bends. So far we computed fields; now we use them to find how a charge moves. Between two large parallel plates with the charges $+\sigma$ and $-\sigma$, the field is $\sigma/\varepsilon_0$ at each point, and it points from the positive plate to the negative one (@sec:efl-continuous). The size and the direction are the same everywhere between the plates, except near the edges.

::: definition def:efl-uniform-field (Uniform field)
A **uniform field** has the same size and the same direction at each point of a region.
:::

## Motion in a uniform field

A charge $q$ of mass $m$ in a uniform field $\mathbf{E}$ feels the constant force $q\mathbf{E}$. By Newton's second law it has the constant acceleration $\mathbf{a} = q\mathbf{E}/m$. This is the motion of a ball in the uniform gravity near the ground (M1, Chapter 2), with $q\mathbf{E}/m$ in place of $\mathbf{g}$. A charge that starts at rest moves in a straight line along $\mathbf{E}$ if $q > 0$, or against it if $q < 0$. A charge that enters the field at right angles to it moves on a parabola (@fig:efl-parabola).

::: figure fig:efl-parabola {fig=e1-02-parabola width=0.8}
A positive charge enters the uniform field between two plates with the speed $v_0$ at right angles to $\mathbf{E}$. The force $q\mathbf{E}$ is constant, and the path is a parabola. The dots show the charge at equal steps of time: they are evenly spaced across, and they drop more and more. After the plates the charge moves in a straight line at the angle $\theta$ to its first direction.
:::

::: derivation der:efl-parabola (The path of a charge in a uniform field)
Take $x$ along the first velocity $v_0$ and $y$ along $\mathbf{E}$, and start the clock as the charge enters the field at the origin. The equations of motion are $m\ddot{x} = 0$ and $m\ddot{y} = qE$, with $x = y = 0$, $\dot{x} = v_0$ and $\dot{y} = 0$ at $t = 0$. Their solution is $x = v_0 t$ and $y = qEt^2/(2m)$ (math3:N1, Chapter 17). Put $t = x/v_0$ into $y$:
$$ y = \frac{qE}{2mv_0^2}\,x^2 . $$ {#eq:efl-parabola}
After plates of length $l$, at the time $t = l/v_0$, the charge has the sideways speed $v_y = qEl/(mv_0)$. Its velocity makes the angle $\theta$ with the $x$ axis, with
$$ \tan\theta = \frac{v_y}{v_0} = \frac{qEl}{mv_0^2} . $$ {#eq:efl-deflection}
:::

::: lean der:efl-parabola
Lean checks this derivation for $m \ne 0$ and $v_0 \ne 0$. It shows that $x = v_0t$ has the derivative $v_0$, that $y = qEt^2/(2m)$ has the derivative $qEt/m$, and that this velocity has the derivative $qE/m$, so $m\ddot{y} = qE$. It shows that $t = x/v_0$ gives @eq:efl-parabola, and that $v_y = qE(l/v_0)/m$ gives @eq:efl-deflection. Lean shows that this motion solves the equations of motion, but not that it is the only solution.
:::

The deflection grows with $q/m$ and falls as $1/v_0^2$: a fast or heavy particle bends less. With the kinetic energy $K = \tfrac12 mv_0^2$, @eq:efl-deflection becomes $\tan\theta = qEl/(2K)$: at a given kinetic energy, the mass drops out. Past the plates the path is straight, and its line, extended back, meets the $x$ axis at $x = l/2$, the middle of the plates. Gravity plays no part: for an electron in a field of $10^4\ \mathrm{N/C}$, the force $eE$ is about $2 \times 10^{14}$ times its weight.

## The cathode-ray tube

The screen of an old [oscilloscope]{.idx} drew its curves with this motion. An electron gun at one end of a glass tube gives electrons a speed of a few times $10^7\ \mathrm{m/s}$. The beam passes between two [deflection plates]{.idx} and hits a screen that glows where the electrons land. A second pair of plates at right angles moves the spot the other way.

::: example ex:efl-crt (The deflection of an electron between plates)
Electrons leave the gun with $v_0 = \qty{3.0e7}{m/s}$. They pass between plates \qty{2.0}{cm} long, with the field $E = \qty{2.0e4}{N/C}$ between them, and then travel \qty{20}{cm} to the screen. How far from the axis do they hit the screen?

<!-- phb:allow U003 the numbers of the quotient carry the units that the text gives: l in metres and v_0 in m/s -->
The acceleration is $a = eE/m_e = \qty{1.76e11}{C/kg} \times \qty{2.0e4}{N/C} = \qty{3.5e15}{m/s^2}$. The electrons spend $t = l/v_0 = 0.020/(3.0 \times 10^7)\ \mathrm{s} = \qty{6.7e-10}{s}$ between the plates. They leave the plates $\tfrac12 at^2 = \qty{0.78}{mm}$ off the axis, with
$$ \tan\theta = \frac{eEl}{m_e v_0^2} = \frac{1.76 \times 10^{11} \times 2.0 \times 10^4 \times 0.020}{(3.0 \times 10^7)^2} = 0.078 . $$
On the next \qty{20}{cm} they move $\qty{0.20}{m} \times 0.078 = \qty{15.6}{mm}$ more, so they hit the screen $\qty{16.4}{mm}$ off the axis (@fig:efl-crt). Nearly all of this distance comes from the straight flight after the plates, so a long tube makes a small angle easy to see.
:::

::: figure fig:efl-crt {fig=e1-02-crt width=1 interactive=crt-beam}
The plates and the beam of @ex:efl-crt, to scale. The beam bends toward the positive plate inside the plates, then goes straight to the screen \qty{20}{cm} away, where it lands \qty{16.4}{mm} above the axis. Extended back, the straight beam meets the axis at the middle of the plates.
:::

## The ink-jet printer

A continuous [ink-jet printer]{.idx}, of the kind that prints dates on bottles and cans, uses the same physics with heavier particles. A nozzle breaks a jet of ink into tens of thousands of drops each second. A ring electrode puts a charge on each drop, more or less as the printer wants, and the drops pass through a fixed field between two plates. Each drop bends by an amount in proportion to its charge, as @eq:efl-deflection says, and lands at the place on the paper that the printer chose. The drops that should not print get no charge: they fly straight into a gutter, and the printer uses their ink again. @exr:efl-inkjet puts numbers on a drop.

## Thomson measures e/m

In 1897 nobody knew what [cathode rays]{.idx} were. Some physicists thought they were a wave in the ether, others that they were charged particles. [J. J. Thomson]{.idx key="Thomson, J. J."} bent the rays with a field between two plates inside the tube, as in @fig:efl-thomson [@thomson1897]. Earlier attempts had found no bending, because the gas left in the tube became a conductor and screened the field. Thomson pumped the tube to a better vacuum, and the rays bent toward the positive plate, as negative charges do.

::: figure fig:efl-thomson {fig=e1-02-thomson-setup width=0.8}
Thomson's tube (after his Fig. 2, not to scale). Rays from the cathode C pass slits in the anode A and the plug B, then go between the plates D and E. With only the electric field, they bend toward the positive plate (dashed). Coils outside the tube add a magnetic field $\mathbf{B}$ over the same length, set so that the rays go straight again.
:::

The deflection @eq:efl-deflection gives $\theta \approx (e/m)El/v^2$ for a small angle, but Thomson did not know $v$. So he added a magnetic field over the same length, and adjusted it until the spot came back to the middle. Chapter 7 shows that a magnetic field $B$ at right angles to the rays pushes on them with the force $evB$. When the two forces balance, $eE = evB$ and $v = E/B$. Put this $v$ into the deflection:
$$ \frac{m}{e} = \frac{B^2 l}{E\theta} . $$ {#eq:efl-thomson}
Thomson found speeds of about $\qty{3e7}{m/s}$ and $m/e \approx \qty{1.3e-11}{kg/C}$, with the same value for air, hydrogen and carbon dioxide in the tube. The modern value is $\qty{5.69e-12}{kg/C}$. His result is 2.3 times too large, but it has the right size. The hydrogen ion in electrolysis has $m/e = \qty{1.04e-8}{kg/C}$, about a thousand times more. Thomson concluded that the rays are particles much lighter than an atom, or with a much larger charge, and that they are the same in all gases. These particles are the electrons. @exr:efl-thomson uses his table.

::: check chk:efl-motion
1. A proton and an electron start at rest in the same uniform field. Compare the sizes and the directions of their accelerations.
2. In @ex:efl-crt the field doubles. By what factor does the spot on the screen move?
3. In @ex:efl-crt the electrons have twice the kinetic energy. By what factor does the spot move?
4. Why does Thomson's method need a second field to find $m/e$?
:::
