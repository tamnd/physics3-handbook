---
title: Charges in a magnetic field
---

Swing a stone on a string in a level circle. The string pulls at a right angle to the motion, so it turns the velocity and does not change the speed. A magnetic field does the same to a moving charge, with no string (@der:mag-no-work). In a uniform field this turning is the same at each point of the path, and the path is a circle or a spiral. This section finds the size of the circle and the time to go round it. Then it uses them in three machines: the velocity selector, the mass spectrometer and the cyclotron. The field of the Earth is a trap of the same kind, and it makes the aurora.

## Circles

A charge $q$ of mass $m$ moves with the speed $v$ at a right angle to a uniform field $\mathbf{B}$. The force $q\mathbf{v}\times\mathbf{B}$ has the constant size $|q|vB$, and it is always at a right angle to the velocity. The force has no part along $\mathbf{B}$, so the velocity stays in the plane at a right angle to $\mathbf{B}$, and the force too. A force of constant size that is always at a right angle to the velocity, in a plane, is the force of uniform circular motion (M1, Chapter 2). The charge moves on a circle (@fig:mag-circle). The magnetic force gives the centripetal force:
$$ |q|vB = \frac{mv^2}{r} . $$
Solve for the radius:
$$ r = \frac{mv}{|q|B} = \frac{p}{|q|B} , $$ {#eq:mag-radius}
where $p = mv$ is the size of the momentum. A fast or heavy particle moves on a large circle. A strong field makes the circle small.

::: figure fig:mag-circle {fig=e1-07-circle width=0.75 interactive=charge-motion}
A positive charge in a uniform field into the page moves on a circle of radius $r = mv/(qB)$, against the turn of a clock. The force $q\mathbf{v}\times\mathbf{B}$ points to the centre at each point, and the velocity is tangent to the circle. A negative charge would go round the other way.
:::

The time for one turn is the length of the circle over the speed, $T = 2\pi r/v$. With @eq:mag-radius the speed cancels:
$$ T = \frac{2\pi m}{|q|B} . $$ {#eq:mag-period}
You may expect a fast charge to come round sooner. But it moves on a larger circle, and its path is longer in the same proportion. So all charges with the same $q/m$ take the same time to go round, at every speed small compared with the speed of light (@fig:mag-radius-speed). This is the result that makes the cyclotron work.

::: definition def:mag-cyclotron-frequency (Cyclotron frequency)
The **cyclotron frequency** of a charge $q$ of mass $m$ in a uniform field $B$ is the number of turns per second, $f_\mathrm{c} = 1/T$. In angular form,
$$ \omega_\mathrm{c} = 2\pi f_\mathrm{c} = \frac{|q|B}{m} . $$ {#eq:mag-cyclotron}
It does not depend on the speed or on the radius, as long as the speed is small compared with the speed of light.
:::

::: figure fig:mag-radius-speed {fig=e1-07-radius-speed width=0.75}
Three protons leave the point P in the same direction, with the speeds $v$, $2v$ and $3v$, in a uniform field into the page. The radii are in the ratio 1 to 2 to 3. The dots mark where each proton is after equal times: all three turn through the same angle in the same time, so they all come back to P together after one period.
:::

These results answer the questions of @fig:mag-predict. The speed of the proton does not change. Its path bends toward the top of the page, as the right-hand rule gives for $\mathbf{v}$ to the right and $\mathbf{B}$ into the page. The proton with twice the speed moves on a circle of twice the radius, so its path is less curved. Both take the same time for half a circle, $\pi m/(eB)$.

::: derivation der:mag-circle (The circle solves the equation of motion)
Take $\mathbf{B} = B\hat{\mathbf{z}}$ and a velocity in the $xy$ plane. Newton's second law $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = q\mathbf{v}\times\mathbf{B}$ has the components
$$ \frac{\mathrm{d}v_x}{\mathrm{d}t} = \omega v_y , \qquad \frac{\mathrm{d}v_y}{\mathrm{d}t} = -\omega v_x , \qquad \frac{\mathrm{d}v_z}{\mathrm{d}t} = 0 , $$ {#eq:mag-motion-components}
with $\omega = qB/m$. Try $v_x = v\cos\omega t$ and $v_y = -v\sin\omega t$. Then $\mathrm{d}v_x/\mathrm{d}t = -\omega v\sin\omega t = \omega v_y$ and $\mathrm{d}v_y/\mathrm{d}t = -\omega v\cos\omega t = -\omega v_x$, so both equations hold. This is the solution with $\mathbf{v} = (v, 0, 0)$ at $t = 0$, and a system of linear equations of this kind has only one solution for a given start (math3:N4, Chapter 2). Integrate once more, with the start at $(0, r, 0)$:
$$ x = r\sin\omega t , \qquad y = r\cos\omega t , \qquad r = \frac{v}{\omega} = \frac{mv}{qB} . $$
The charge moves on a circle of radius $mv/(qB)$ with the angular speed $\omega$. For $q > 0$ it turns from $+y$ toward $+x$, clockwise when you look down from the tip of $\mathbf{B}$. For $q < 0$, $\omega$ is negative and the turn is the other way.
:::

::: example ex:mag-proton-orbit (A proton in the field of the Earth)
A proton of kinetic energy $K = \qty{1.0}{MeV}$ moves at a right angle to the field of the Earth, $B = \qty{30}{\mu T}$. Find the radius of its circle and the time for one turn.

The proton is slow compared with light ($K$ is about one thousandth of its rest energy), so
$$ v = \sqrt{\frac{2K}{m_\mathrm{p}}} = \qty{1.38e7}{m/s} . $$
Then
$$ r = \frac{m_\mathrm{p}v}{eB} = \qty{4.8}{km} , \qquad T = \frac{2\pi m_\mathrm{p}}{eB} = \qty{2.19}{ms} . $$
The circle is about ten kilometres across, small compared with the radius of the Earth, $\const[2]{R_E}$. So the field of the Earth holds a proton of this energy close to the field line on which it starts. The proton goes round about 460 times each second.
:::

::: example ex:mag-electron-cyclotron (The cyclotron frequency of an electron)
Find the cyclotron frequency of an electron in a field $B = \qty{1.0}{T}$. What field gives the frequency $f = \qty{2.45}{GHz}$ of a microwave oven?

By @eq:mag-cyclotron,
$$ f_\mathrm{c} = \frac{eB}{2\pi m_\mathrm{e}} = \qty{28.0}{GHz} . $$
This is a microwave frequency. The frequency is in proportion to $B$, so the field for $f$ is
$$ B = \frac{2\pi m_\mathrm{e}f}{e} = \qty{87.5}{mT} . $$
A gas of electrons in this field takes in energy from a microwave of $\qty{2.45}{GHz}$ when the two frequencies agree. Some sources of ions for accelerators use this resonance to make a hot plasma.
:::

## Helices

When the velocity is not at a right angle to $\mathbf{B}$, split it into the part $v_\parallel$ along the field and the part $v_\perp$ at a right angle to it. The force $q\mathbf{v}\times\mathbf{B}$ does not depend on $v_\parallel$, because the cross product of $\mathbf{B}$ with itself is zero. So $v_\parallel$ stays constant, as the third equation of @eq:mag-motion-components says, and the part $v_\perp$ turns on a circle of radius $mv_\perp/(|q|B)$, with the period of @eq:mag-period. Together the two make a helix, a spiral round a field line (@fig:mag-helix). In one period the charge moves along the field by the pitch
$$ d = v_\parallel T = \frac{2\pi m v_\parallel}{|q|B} . $$ {#eq:mag-pitch}

::: figure fig:mag-helix {fig=e1-07-helix width=0.8}
A charge whose velocity makes an angle with a uniform field $\mathbf{B}$ moves on a helix round a field line. The part $v_\perp$ of the velocity turns on a circle of radius $r$, and the part $v_\parallel$ carries the charge along the field by the pitch $d$ in each turn.
:::

So a charged particle in a magnetic field can move freely along the field lines, but not across them. It is tied to its field line, and it follows the line where it goes. In the corona of the Sun this is why hot gas makes loops and threads along the field. Near the Earth it is how the field guides particles to the poles.

::: example ex:mag-aurora-helix (An electron of the aurora)
An electron of kinetic energy $K = \qty{5.0}{keV}$ moves at the angle $\alpha = 45^\circ$ to the field $B = \qty{50}{\mu T}$ high above the polar regions. Find the radius and the pitch of its helix.

The kinetic energy is about one percent of the rest energy $m_\mathrm{e}c^2 = \qty{511}{keV}$, so the formulas without relativity hold to better than one percent. The speed is $v = \sqrt{2K/m_\mathrm{e}} = \qty{4.194e7}{m/s}$, and the two parts of the velocity are equal: $v_\perp = v\sin\alpha = \qty{2.97e7}{m/s}$ and $v_\parallel = v\cos\alpha = \qty{2.97e7}{m/s}$. Then
$$ r = \frac{m_\mathrm{e}v_\perp}{eB} = \qty{3.37}{m} , \qquad d = \frac{2\pi m_\mathrm{e}v_\parallel}{eB} = \qty{21.2}{m} . $$
The electron turns on a circle a few metres across, and it goes round about 1.4 million times each second. Its circle is tiny compared with the hundreds of kilometres that it moves along the field line. So the electron follows its field line down into the air, and the rays of an aurora lie along the field lines.
:::

## The magnetic bottle and the aurora

The field of the Earth is not uniform: its lines come together near the poles, where the field is stronger. A charge that spirals into a region where the lines come together meets a field that is slightly tilted toward the axis of its helix. The force $q\mathbf{v}\times\mathbf{B}$ then has a small part that points back, toward the weaker field. It slows the motion along the line. If the field grows enough, the charge stops moving along the line and turns back, like a ball that rolls up a slope. The place where the field is strong acts as a mirror. Between two such mirrors a charge bounces to and fro, and it is caught in a [magnetic bottle]{.idx}.

The field of the Earth is a bottle of this kind, with a mirror near each pole. Charged particles from the Sun and from cosmic rays are caught in it. They spiral along the field lines and bounce from hemisphere to hemisphere in a time of the order of a second (@fig:mag-dipole-trap). The first American satellite, Explorer 1, found these trapped particles in 1958, and the two regions where they are dense are the [Van Allen belts]{.idx}. Particles that reach their mirror point low enough, about $\qty{100}{km}$ above the ground, hit atoms of the air and lose their energy. The oxygen and the nitrogen of the air then send out light: green and red from oxygen, blue and violet from nitrogen. This is the [aurora]{.idx}. It is seen in a ring round each magnetic pole, where the field lines come down into the air. Volume E8 computes the mirror force and the bounce in detail.

::: figure fig:mag-dipole-trap {fig=e1-07-dipole-trap width=0.9}
A proton caught in the field of a dipole like the Earth, computed and drawn in the plane of a field line (not to scale). The field lines are in the accent colour. The proton spirals along a line, comes to a mirror point where the lines come close together, and goes back. Particles that mirror low enough enter the air and make the aurora near the poles.
:::

## Crossed fields: the velocity selector

Now add a uniform electric field at a right angle to $\mathbf{B}$. A positive charge moves at a right angle to both, as in @fig:mag-velocity-selector, with $\mathbf{E}$ toward the bottom of the page and $\mathbf{B}$ into the page. The electric force $q\mathbf{E}$ points to the bottom, and the magnetic force $q\mathbf{v}\times\mathbf{B}$ points to the top. By the Lorentz force @eq:mag-lorentz, the two cancel when $qE = qvB$, that is, when
$$ v = \frac{E}{B} . $$ {#eq:mag-selector}
A charge with this speed goes straight through. A faster charge feels a larger magnetic force and bends toward the top, and a slower one bends toward the bottom. A slit at the far end lets through only the charges with the speed $E/B$. The speed does not depend on the charge or the mass, so the same fields select the same speed for all particles.

::: definition def:mag-velocity-selector (Velocity selector)
A **velocity selector** is a region of uniform electric and magnetic fields at right angles to each other and to a beam of charges. Only the charges with the speed $v = E/B$ pass through it in a straight line.
:::

::: figure fig:mag-velocity-selector {fig=e1-07-velocity-selector width=0.85}
A velocity selector. Between two plates the field $\mathbf{E}$ points to the bottom of the page, and the field $\mathbf{B}$ points into the page. On a positive charge the forces $q\mathbf{E}$ and $q\mathbf{v}\times\mathbf{B}$ point opposite ways. They cancel for $v = E/B$, and the charge goes straight to the slit. Faster charges bend up, slower charges bend down.
:::

This is the second field that [Thomson]{.idx key="Thomson, J. J."} used to find the speed of his cathode rays, which gave @eq:efl-thomson. A charge in crossed fields with a speed other than $E/B$ does not go straight. Start a positive charge at rest. The electric field speeds it up, the magnetic field turns it, and it comes to rest again a little way along. Its path is a cycloid, the curve of a point on the edge of a rolling wheel. On average it moves at the speed $E/B$ along $\mathbf{E}\times\mathbf{B}$, at a right angle to both fields (@fig:mag-crossed-fields). A negative charge drifts the same way. This drift moves the plasma in the field of the Earth and in fusion machines. @exr:mag-boris computes it.

::: figure fig:mag-crossed-fields {fig=e1-07-crossed-fields width=0.9}
Paths in crossed fields, computed: $\mathbf{E}$ toward the top of the page, $\mathbf{B}$ out of the page. A positive charge and a negative charge start at rest at the black dots. Each moves on a cycloid. Both drift to the right, along $\mathbf{E}\times\mathbf{B}$, with the mean speed $E/B$. Here the negative charge has a smaller mass, so its arches are smaller.
:::

The start speed changes the shape of the path but not the drift. The program `sims/E1/cyclotron` follows a proton in $E = \qty{1e5}{V/m}$ and $B = \qty{1}{T}$, so that $E/B = \qty{1e5}{m/s}$, with four start speeds $v_0$ along $\mathbf{E}\times\mathbf{B}$ (@fig:mag-crossed-starts). Write the velocity as $\mathbf{u} + \mathbf{w}$, where $\mathbf{u}$ is the drift velocity, of size $E/B$ along $\mathbf{E}\times\mathbf{B}$. Then $q\mathbf{E} + q\mathbf{u}\times\mathbf{B} = 0$, as in the velocity selector, and the force is $q\mathbf{w}\times\mathbf{B}$. So $\mathbf{w}$ turns at the constant speed $|v_0 - E/B|$, and the proton goes round a circle whose centre moves at $E/B$. The height of each path is the diameter of that circle, $2m|v_0 - E/B|/(qB)$. From rest the path is a cycloid of height $2mE/(qB^2) = \qty{2.088}{mm}$. With $v_0 = E/(2B)$ the arches are half as high, $\qty{1.044}{mm}$. With $v_0 = E/B$ the two forces cancel at the start and stay cancelled, and the path is a straight line: this is the velocity selector. With $v_0 = -E/B$ the path makes loops of height $\qty{4.176}{mm}$. The circle takes the same period $T$ for every start, so all four paths meet again after each period, at $x = (E/B)T = \qty{6.559}{mm}$.

::: figure fig:mag-crossed-starts {fig=e1-07-crossed-starts width=0.9}
A proton in crossed fields, computed by `sims/E1/cyclotron`: $E = \qty{1e5}{V/m}$ toward the top of the page and $B = \qty{1}{T}$ out of the page. It starts at the origin with the speed $v_0$ along $x$. Each path drifts to the right at $E/B = \qty{1e5}{m/s}$, and the dots mark where all four meet after each period $T = \qty{65.59}{ns}$.
:::

::: simulation sim:mag-cyclotron (A charge in uniform fields by the Boris push) {sim=cyclotron}
The program `sims/E1/cyclotron` moves a charge in uniform fields $\mathbf{E}$ and $\mathbf{B}$ by the Boris push, the standard method of plasma codes. Each step gives half of the electric kick, turns the velocity about $\mathbf{B}$, gives the other half of the kick, and then moves the charge. The turn does not change the speed, so with no electric field the speed stays constant to round-off for any step. For a proton at $\qty{1e6}{m/s}$ across $B = \qty{1}{T}$ the speed changes by less than $3 \times 10^{-15}$ of itself, and the program measures the radius $r = mv/(qB) = \qty{10.44}{mm}$ of @eq:mag-radius and the period $T = \qty{65.59}{ns}$ of @eq:mag-period, so $f_\mathrm{c} = \qty{15.25}{MHz}$. With $\qty{2e5}{m/s}$ along $\mathbf{B}$ the path is a helix of pitch $d = \qty{13.12}{mm}$ (@eq:mag-pitch). An electron in $\qty{1}{T}$ has $f_\mathrm{c} = \qty{27.99}{GHz}$. The time step $\Delta t$ makes the circle too large by the factor $\sqrt{1 + (\omega_\mathrm{c}\,\Delta t/2)^2}$: with 1000 steps in each turn the radius is $5 \times 10^{-6}$ of itself too large and the period $3 \times 10^{-6}$ too long. In crossed fields the drift $E/B$ has no error. Change the field with the flag `-b`, the electric field with `-e`, the speed with `-v`, and the particle with `-electron`. @exr:mag-boris asks you to write a program of this kind.
:::

## The mass spectrometer

A [mass spectrometer]{.idx} measures the mass of atoms and molecules. In the form of @fig:mag-mass-spectrometer, ions with one charge $e$ pass a velocity selector, so they all have the speed $v = E/B$. Then they enter a region with only the field $B$. Each ion moves on half a circle and hits a detector at the distance $2r$ from the entry slit. By @eq:mag-radius, $2r = 2mv/(eB)$ is in proportion to the mass. Ions of different masses land at different places.

::: figure fig:mag-mass-spectrometer {fig=e1-07-mass-spectrometer width=0.9}
A mass spectrometer, drawn to scale for @ex:mag-isotope. Ions of neon pass a velocity selector (E and B crossed) and enter a region of uniform field $\mathbf{B}$ into the page. They move on half circles. The ions of neon-20 land at $2r = \qty{8.29}{cm}$, the ions of neon-22 at $\qty{9.12}{cm}$.
:::

::: example ex:mag-isotope (The isotopes of neon)
In a mass spectrometer the velocity selector has $E = \qty{5.0e4}{V/m}$ and $B = \qty{0.50}{T}$, and the same field $B$ fills the region after it. Ions of [neon]{.idx sub="isotopes of"} with one charge $e$ make two lines on the detector. The first is at $s_1 = \qty{8.29}{cm}$ from the slit, the second at $s_2 = \qty{9.12}{cm}$. Find the two masses.

The ions leave the selector with the speed $v = E/B = \qty{1.0e5}{m/s}$. The distance $s = 2r = 2mv/(eB)$ gives $m = eBs/(2v)$:
$$ m_1 = \frac{eBs_1}{2v} = \qty{3.32e-26}{kg} , \qquad m_2 = \frac{eBs_2}{2v} = \qty{3.65e-26}{kg} . $$
In atomic mass units, $m_1/m_\mathrm{u} = \qty{20.0}{}$ and $m_2/m_\mathrm{u} = \qty{22.0}{}$. These are neon-20 and neon-22: the same element with two masses, two isotopes. The lines are $\qty{8.3}{mm}$ apart.
:::

In 1913 Thomson, with an earlier form of the instrument, found that neon has atoms of two masses, near 20 and 22 atomic mass units. These were the first isotopes found for an element that is not radioactive. Modern spectrometers find the mass of a molecule to a few parts in a million. They find drugs in blood, date rocks, and measure the ratio of the isotopes of hydrogen and oxygen in ice from Antarctica, which gives the temperature of the past.

## The cyclotron

Physicists of the 1920s wanted protons of some million electronvolts to break up nuclei. A potential difference of a million volts is hard to make and to hold. In 1932 [Ernest Lawrence]{.idx key="Lawrence, Ernest O."} and [Stanley Livingston]{.idx key="Livingston, M. Stanley"} used the period @eq:mag-period instead [@lawrence1932]. Their [cyclotron]{.idx} has two hollow metal electrodes in the shape of the letter D, between the poles of a large magnet (@fig:mag-cyclotron). A proton moves on a half circle inside one D, where there is no electric field. When it crosses the gap between the D's, an alternating voltage pushes it across and adds the energy $e\Delta V$. Then it moves on a larger half circle in the other D. The half circles all take the same time, so a voltage that alternates at the cyclotron frequency is always in step with the proton. Each turn adds $2e\Delta V$. The radius grows with the speed until the proton reaches the edge, at the radius $R$, and leaves. There, by @eq:mag-radius, its speed is $eBR/m$ and its kinetic energy is
$$ K = \frac{e^2B^2R^2}{2m} . $$ {#eq:mag-cyclotron-energy}

::: figure fig:mag-cyclotron {fig=e1-07-cyclotron width=0.85}
A cyclotron seen from above (not to scale). The field $\mathbf{B}$ of a large magnet points into the page. A proton starts near the centre at S. It gains energy each time it crosses the gap between the two D's, where the alternating voltage $\Delta V$ acts, and moves on larger and larger half circles until it leaves at the edge.
:::

For protons with $B = \qty{1.5}{T}$ and $R = \qty{0.50}{m}$, $f_\mathrm{c} = eB/(2\pi m_\mathrm{p}) = \qty{22.9}{MHz}$, a radio frequency, and @eq:mag-cyclotron-energy gives $K = e^2B^2R^2/(2m_\mathrm{p}) = \qty{26.9}{MeV}$. With $\Delta V = \qty{50}{kV}$ on the gap, the proton needs about 270 turns. Its final speed, $eBR/m_\mathrm{p} = \qty{7.18e7}{m/s}$, is a quarter of the speed of light. There the cyclotron reaches its limit. At such speeds the period starts to grow with the energy (Volume R1), and the proton falls out of step with the voltage. Later machines change the frequency or the field during the acceleration to stay in step. Cyclotrons today make radioactive isotopes for medicine and beams of protons that treat cancer.

::: check chk:mag-motion
1. An electron and a proton move with the same speed at a right angle to the same field. Which has the larger circle, and by what factor? Which goes round in the shorter time?
2. A charge moves on a circle in a uniform field. You double the field. What happens to the radius and to the period?
3. In a velocity selector, the field $E$ is doubled. What must you do to $B$ to select the same speed?
4. Why does a cyclotron not need a voltage of millions of volts to give protons millions of electronvolts?
:::
