---
title: Problems
---

Use the constants of the back of the book. Give each answer with the number of significant figures of the data. In these problems the charges move slowly next to the speed of light, so the momentum is $m\mathbf{v}$.

## The magnetic field and the Lorentz force

::: exercise exr:mag-directions {level=1 kind=computation}
@fig:mag-exr-directions shows four charges, each with its velocity $\mathbf{v}$, in a uniform field $\mathbf{B}$. For each, find the direction of the magnetic force, or say that it is zero. (a) A proton moves toward the top of the page in a field into the page. (b) An electron moves to the right in a field out of the page. (c) A proton moves to the left in a field that points to the right. (d) An electron moves into the page in a field that points toward the top of the page.
:::

::: figure fig:mag-exr-directions {fig=e1-07-exr-directions width=0.95}
The four charges of @exr:mag-directions. A cross in a circle is a vector into the page, and a dot in a circle is a vector out of the page.
:::

::: exercise exr:mag-force-vector {level=2 kind=computation}
A proton has the velocity $\mathbf{v} = (\qty{2.0e5}{m/s}, \qty{3.0e5}{m/s}, 0)$ in the field $\mathbf{B} = (0, \qty{0.40}{T}, \qty{0.30}{T})$. (a) Find the force $\mathbf{F}$ on it, in components. (b) Find the size of $\mathbf{F}$. (c) Show that $\mathbf{F}$ is at a right angle to $\mathbf{v}$ and to $\mathbf{B}$. (d) Find the angle between $\mathbf{v}$ and $\mathbf{B}$, and check that $F = evB\sin\theta$ gives the same size.
:::

::: exercise exr:mag-crt {level=2 kind=context}
In an old television tube, electrons start at rest and move through a potential difference of $\qty{25}{kV}$. Then they fly $\qty{0.30}{m}$ to the screen. The part of the field of the Earth at a right angle to their path is $\qty{30}{\mu T}$. (a) Find the speed of the electrons. (b) Find the radius of the circle that the field of the Earth gives them. (c) By how much does the spot on the screen move? Use $y \approx L^2/(2r)$ for a short arc of length $L$ on a circle of radius $r$. (d) Why did the makers put a shield of iron round the tube, and why did the picture shift when the set was turned to face another direction?
:::

## Charges in a magnetic field

::: exercise exr:mag-fine-beam {level=2 kind=derivation}
In a fine-beam tube, electrons start at rest, move through the potential difference $V$, and then move on a circle of radius $r$ in a uniform field $B$ at a right angle to their velocity. A trace of gas makes the circle glow. (a) Show that $e/m_\mathrm{e} = 2V/(B^2r^2)$. (b) A student uses $V = \qty{200}{V}$ and $B = \qty{0.80}{mT}$ and measures the diameter of the circle as $\qty{12.0}{cm}$. Find $e/m_\mathrm{e}$ from these data. (c) By what percentage does the result differ from the value of the constants? Which measurement is most likely to be the cause?
:::

::: exercise exr:mag-alpha-proton {level=2 kind=computation}
An alpha particle (charge $2e$, mass $4.00$ times the mass of a proton) and a proton move in the same uniform field, at a right angle to it. (a) Find the ratio of their cyclotron frequencies. (b) They have the same kinetic energy. Find the ratio of the radii of their circles. (c) They have the same speed instead. Find the ratio of the radii.
:::

::: exercise exr:mag-helix-pitch {level=2 kind=computation}
An electron moves with the speed $\qty{3.0e6}{m/s}$ at the angle $60^\circ$ to a uniform field of $\qty{0.50}{mT}$. Find (a) the radius of its helix and (b) the time for one turn. (c) A second electron leaves the same point at the same time, with the same speed, at $30^\circ$ to the field. Show that after one turn both electrons are back on the field line through the start point. Find the pitch of each helix and the distance between the two electrons at that time.
:::

::: exercise exr:mag-carbon {level=2 kind=computation}
A mass spectrometer like the one of @fig:mag-mass-spectrometer has a velocity selector with $E = \qty{4.0e4}{V/m}$ and $B = \qty{0.40}{T}$, and the same field $B = \qty{0.40}{T}$ in the region of the half circles. Ions of carbon-12 ($\qty{12.000}{u}$) and of carbon-14 ($\qty{14.003}{u}$), each with the charge $+e$, go through. (a) What speed does the selector pass? (b) How far from the slit does each kind of ion land? (c) Ions of magnesium-24 ($\qty{23.985}{u}$) that have lost two electrons, with the charge $+2e$, also go through. Where do they land, compared with carbon-12? What quantity does the spectrometer measure?
:::

::: exercise exr:mag-medical-cyclotron {level=2 kind=context}
Hospitals make the isotope fluorine-18 for scans by positron emission tomography with small cyclotrons. One such machine gives protons $\qty{18}{MeV}$ in a field of $\qty{1.9}{T}$. (a) Find the cyclotron frequency. (b) Find the radius of the last half circle. (c) The voltage across each gap reaches $\qty{40}{kV}$, and a proton crosses two gaps in each turn. About how many turns does it make? (d) At $\qty{18}{MeV}$ the proton has a fifth of the speed of light. By the theory of relativity (Volume R1), its period then grows by about 2 %, and the growth is in proportion to the kinetic energy. The voltage keeps one frequency. By how many periods does the proton fall behind the voltage during all its turns? What does the machine have to do so that the protons stay in step with the voltage?
:::

::: exercise exr:mag-boris {level=3 kind=computation}
Write a short program, in Go, Python or any language, that follows a charge in uniform fields $\mathbf{E}$ and $\mathbf{B}$ by the Boris method. In each step of time $\Delta t$: give the velocity half the electric kick, $\mathbf{v}^- = \mathbf{v} + (q/m)\mathbf{E}\,\Delta t/2$; turn $\mathbf{v}^-$ about $\mathbf{B}$ with $\mathbf{t} = (q/m)\mathbf{B}\,\Delta t/2$, $\mathbf{s} = 2\mathbf{t}/(1 + t^2)$, $\mathbf{v}' = \mathbf{v}^- + \mathbf{v}^-\times\mathbf{t}$, $\mathbf{v}^+ = \mathbf{v}^- + \mathbf{v}'\times\mathbf{s}$; give the second half kick, $\mathbf{v} = \mathbf{v}^+ + (q/m)\mathbf{E}\,\Delta t/2$; and move, $\mathbf{x} = \mathbf{x} + \mathbf{v}\,\Delta t$. Use units with $q/m = 1$, $E = 1$ and $B = 1$. (a) With $\mathbf{E} = 0$, start the charge with the speed 1 at a right angle to $\mathbf{B}$. Show that its speed stays 1 to the precision of the computer, even with a large step such as $\Delta t = 0.5$. Find the radius of its circle for $\Delta t = 0.5$ and for $\Delta t = 0.01$, and compare with 1. (b) With $\mathbf{E}$ along $y$ and $\mathbf{B}$ along $z$, start the charge at rest. Plot its path for two periods and compare with @fig:mag-crossed-fields. (c) Measure the mean speed along $x$ and the height of the arches. Compare with $E/B$ and with $2mE/(qB^2)$. (d) Change the sign of $q$ and find the direction of the drift.
:::

## The force on a current

::: exercise exr:mag-rails {level=2 kind=computation}
A metal rod of mass $\qty{50}{g}$ lies across two horizontal rails $\qty{20}{cm}$ apart, at a right angle to them, as in @fig:mag-exr-rails. A battery drives a current of $\qty{5.0}{A}$ through the rails and the rod. A field of $\qty{0.30}{T}$ points straight down, into the page of the figure. (a) Find the size and the direction of the force on the rod. (b) Find its acceleration if the rails have no friction. (c) The coefficient of friction between the rod and the rails is $0.40$. Does the rod move? If it does, find its acceleration.
:::

::: figure fig:mag-exr-rails {fig=e1-07-exr-rails width=0.75}
The rails of @exr:mag-rails seen from above. The current flows from the battery along the upper rail, through the rod toward the bottom of the page, and back along the lower rail. The field points into the page.
:::

::: exercise exr:mag-float-wire {level=2 kind=estimation}
Can the field of the Earth hold up a copper wire? Take a horizontal wire of diameter $\qty{1.0}{mm}$ at a right angle to a horizontal field of $\qty{50}{\mu T}$. Copper has the density $\qty{8960}{kg/m^3}$. (a) Find the weight of one metre of the wire. (b) Find the current for which the magnetic force on one metre is equal to this weight. (c) Is this possible? A copper wire of this size gets hot at some tens of amperes.
:::

::: exercise exr:mag-half-circle {level=3 kind=derivation}
A wire is bent into a half circle of radius $R$ in the plane $(x, y)$, from $(R, 0)$ round through $(0, R)$ to $(-R, 0)$. It carries the current $I$ in this sense, in a uniform field $\mathbf{B} = B\hat{\mathbf{z}}$. (a) Write $\mathrm{d}\boldsymbol{\ell}$ at the angle $\phi$ in components and find $\mathrm{d}\mathbf{F} = I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B}$. (b) Integrate from $\phi = 0$ to $\phi = \pi$ and show that the force is $2IRB$ in the direction $+\hat{\mathbf{y}}$. (c) Compare with @eq:mag-curved-wire. (d) A straight wire from $(-R, 0)$ back to $(R, 0)$ closes the loop. Find the force on it and the net force on the loop.
:::

::: exercise exr:mag-voice-coil {level=2 kind=context}
You design a voice coil for a speaker of a car. The cone needs a peak force of $\qty{5.0}{N}$. The gap of the magnet has $B = \qty{1.2}{T}$ and the coil has the radius $\qty{1.9}{cm}$. The amplifier gives at most $\qty{2.0}{A}$. (a) What length of wire must be in the field? (b) How many turns does the coil need? (c) More turns give a larger force for the same current. Name one reason not to use many more turns.
:::

## The torque on a loop

::: exercise exr:mag-any-loop {level=3 kind=derivation}
@eq:mag-torque was derived for a rectangle. Show that it holds for a flat loop of any shape. Cut the loop into thin strips side by side, as in @fig:mag-exr-any-loop, and let the current $I$ go round each strip in the same sense as round the loop. (a) Show that on each side that two strips share, the two currents are opposite, so that the strips together carry the same current as the loop. (b) Each strip is nearly a rectangle. Write the torque on one strip of area $\mathrm{d}A$, and add the torques. (c) Show that the force on the loop is zero by the same cutting.
:::

::: figure fig:mag-exr-any-loop {fig=e1-07-exr-any-loop width=0.6}
A flat loop of any shape cut into thin strips. Each strip carries the current $I$ round it in the same sense as the loop. On a side that two strips share, the two currents are opposite and cancel. On the edge of the loop only one strip has a side, so the strips together carry the current of the loop.
:::

::: exercise exr:mag-galvanometer {level=2 kind=computation}
A moving coil meter has a coil of 120 turns, $\qty{1.2}{cm}$ by $\qty{1.8}{cm}$, in a radial field of $\qty{0.20}{T}$. Its spring has the torsion constant $k_\mathrm{t} = \qty{5.0e-7}{N m/rad}$. (a) Through what angle does the coil turn for a current of $\qty{50}{\mu A}$? (b) What current turns it through $90^\circ$, the full scale? (c) Suppose the field were uniform, along the plane of the coil when $\varphi = 0$. Then the torque is $NIAB\cos\varphi$. Find the angle for the current of (b), and explain why the scale would not be linear.
:::

::: exercise exr:mag-bohr-magneton {level=1 kind=computation}
(a) Compute the Bohr magneton $e\hbar/(2m_\mathrm{e})$ from the constants, and check its unit. (b) Find the energy, in joules and in electronvolts, to turn a moment of one Bohr magneton from along to against a field of $\qty{1.0}{T}$. (c) Compare it with the thermal energy $k_\mathrm{B}T$ at $\qty{300}{K}$. What does this tell you about how well a field of $\qty{1}{T}$ lines up the moments of atoms at room temperature?
:::

::: exercise exr:mag-spinning-ring {level=2 kind=derivation}
A thin ring of radius $R$ and mass $M$ carries the charge $Q$ spread evenly round it. It spins about its axis with the angular velocity $\omega$. (a) Find the current, and show that the magnetic moment is $m = Q\omega R^2/2$. (b) Show that the ratio of the moment to the angular momentum is $Q/(2M)$. (c) Compare with @eq:mag-orbit-moment. Why does the radius not enter?
:::

::: exercise exr:mag-compass-period {level=3 kind=derivation}
A compass needle has the magnetic moment $m$ and the moment of inertia $J$ about its pivot (we write $J$ because $I$ is the current). It turns in a horizontal plane in the horizontal field $H$ of the Earth. (a) Show that for a small angle $\theta$ from the north, the torque is $-mH\theta$, and that the needle oscillates with the period $T = 2\pi\sqrt{J/(mH)}$. (b) A steel needle $\qty{3.0}{cm}$ long has the mass $\qty{0.070}{g}$ and the moment $\qty{8.0e-3}{A m^2}$. Find its period in Hanoi, where $H = \qty{38.8}{\mu T}$. (c) Find its period in London, where $H = \qty{19.6}{\mu T}$. (d) Gauss compared $H$ at different places with one needle. Show that the ratio of the two values of $H$ needs only the two periods.
:::

::: exercise exr:mag-car-motor {level=2 kind=estimation}
The motor of an electric car gives a torque of $\qty{300}{N m}$. Its rotor has a radius of about $\qty{8}{cm}$, and the field in the gap is about $\qty{1}{T}$. (a) Estimate the force at the rim of the rotor. (b) The current in each wire is about $\qty{300}{A}$. Estimate the total length of wire with a current in the field. (c) Estimate the power at 6000 turns per minute with this torque.
:::

## The Hall effect

::: exercise exr:mag-hall-semiconductor {level=2 kind=computation}
A strip of a semiconductor is $\qty{2.0}{mm}$ wide and $\qty{0.50}{mm}$ thick and carries $\qty{5.0}{mA}$ in a field of $\qty{0.40}{T}$ at a right angle to it. The Hall voltage is $\qty{12}{mV}$, with the sign of positive carriers. (a) Is the semiconductor n-type or p-type? (b) Find the number of carriers per cubic metre, if each carries the charge $e$. (c) Find their drift speed. (d) Compare the number of carriers with that of copper, $\qty{8.5e28}{m^-3}$, and the drift speed with that of @ex:mag-hall-copper.
:::

::: exercise exr:mag-hall-data {level=2 kind=data}
A student measures the Hall voltage of a strip of germanium, $\qty{1.0}{mm}$ thick, with a current of $\qty{10.0}{mA}$, in six fields. The voltmeter is connected so that positive carriers would give a positive voltage.

| $B$ (T) | 0.00 | 0.10 | 0.20 | 0.30 | 0.40 | 0.50 |
| --- | --- | --- | --- | --- | --- | --- |
| $V_\mathrm{H}$ (mV) | 0.3 | -5.9 | -12.2 | -18.5 | -24.8 | -30.9 |

(a) Plot $V_\mathrm{H}$ against $B$ and fit a straight line. Find its slope. (b) What is the sign of the carriers? Find their number per cubic metre. (c) The line does not go through zero. The two contacts on the edges are never exactly opposite each other, so a small part of the voltage along the strip adds to the Hall voltage. Explain why this part does not depend on $B$, and how a reversal of the field removes it.
:::

::: exercise exr:mag-ss49e {level=1 kind=computation}
A linear Hall sensor gives $\qty{2.50}{V}$ in zero field, and its output grows by $\qty{14}{mV}$ for each millitesla. (a) Near a magnet the output is $\qty{2.71}{V}$. Find the field. (b) An Arduino reads the output in steps of $\qty{4.9}{mV}$. What is the smallest change of field that it can see? Can it measure the field of the Earth? (c) The output cannot go above about $\qty{4.2}{V}$. What is the largest field that the sensor can measure?
:::

## The field of the Earth

::: exercise exr:mag-circle-fit {level=3 kind=derivation}
In the lab, the points $(B_x, B_y)$ lie on a circle with the centre $(a, b)$ and the radius $H$. (a) Show that the equation of the circle can be written $x^2 + y^2 = Px + Qy + C$, with $P = 2a$, $Q = 2b$ and $C = H^2 - a^2 - b^2$. (b) Three points on the circle are $(65.2, -8.1)$, $(7.0, 25.5)$ and $(7.0, -41.7)$, in microtesla. Find $P$, $Q$ and $C$, and then $a$, $b$ and $H$. (c) With hundreds of points that do not lie exactly on a circle, we choose $P$, $Q$ and $C$ to make the sum of the squares of $x^2 + y^2 - Px - Qy - C$ as small as possible. Explain why this is a fit of the same kind as the fit of a straight line, with no need to guess and repeat. (d) Why does this fit give a better $H$ than the extremes of $B_x$ and $B_y$?
:::

::: exercise exr:mag-igrf-dip {level=2 kind=data}
A dipole at the centre of the Earth gives, at the magnetic latitude $\lambda_\mathrm{m}$, the horizontal part $H = B_\mathrm{e}\cos\lambda_\mathrm{m}$ and the downward part $Z = 2B_\mathrm{e}\sin\lambda_\mathrm{m}$, where $B_\mathrm{e}$ is the field at the magnetic equator (Chapter 8 shows this). (a) Show that the dip of the field of a dipole is given by $\tan\delta = 2\tan\lambda_\mathrm{m}$. (b) Use the table `data/E1/igrf-site/extract/sites.csv`. For Hanoi, London and Nairobi, compute the dip of the dipole from the column `lat_m_deg` and compare it with the dip $\delta$ of the model in the column `I_deg`. (c) At which of the 14 cities is the difference largest? What does this tell you about the field of the Earth?
:::

::: exercise exr:mag-declination {level=2 kind=context}
The table `data/E1/igrf-site/extract/sites.csv` gives the declination $D$, the angle from the true north to the direction of a compass, positive to the east. In Sydney $D = 12.80^\circ$. (a) A walker follows her compass toward its north for $\qty{2.0}{km}$. How far east of the true north line does she end? (b) In Sao Paulo $D = -21.86^\circ$. To walk toward the true north there, which way from the compass needle must she walk, and by what angle? (c) Maps print the declination with a year. Why?
:::

## Talk about it

1. The magnetic force does no work, but the motor of a lift raises the lift. Explain to a friend where the energy comes from, and what the magnetic force does.
2. A needle that can turn in a vertical plane, a dip needle, points down at its north end in Hanoi and up at its north end in Sydney. A compass points north in both. Explain both.
3. A phone that shows a map sometimes asks you to move it in a figure eight. What does it learn from this motion, and how is it related to the circle of the lab?
4. Before Hall, nobody could say whether the current in a metal was carried by positive or by negative charges. Why does no measurement of the current itself, or of the heat it makes, tell the sign?
