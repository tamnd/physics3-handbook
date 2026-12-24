---
title: The Stern-Gerlach experiment
---

In 1921 many physicists did not believe that the orbits of Bohr took only certain directions. The rule worked in the theory of the Zeeman effect, but nobody had seen a quantized direction. Otto Stern found a way to look [@stern1921]. Send a beam of silver atoms through a field gradient and see where the atoms land. This section states the rule he tested and rebuilds his experiment with Walther Gerlach from its numbers. Then it compares the trace with the Bohr magneton.

## Directions that are quantized

The theory of Bohr and Sommerfeld fixed the size of the angular momentum of an orbit, $|\mathbf{L}| = n\hbar$. In a field it also fixed the component of $\mathbf{L}$ along the field. Only those directions were allowed for which $L_z$ is a whole multiple of $\hbar$. Quantum mechanics kept this second rule and changed the first. In a state with the orbital quantum number $l = 0, 1, 2, \ldots$ the angular momentum has the size $\sqrt{l(l+1)}\,\hbar$. Its component along any chosen axis takes the $2l + 1$ values
$$
L_z = m_l\hbar, \qquad m_l = -l, -l+1, \ldots, l.
$$ {#eq:stg-lz}
Here $m_l$ is the **magnetic quantum number**. The vector $\mathbf{L}$ can then lie only on certain cones about the axis, @fig:stg-vector-model. It never lies along the axis, because $|m_l| \le l < \sqrt{l(l+1)}$. By @eq:stg-orbital-moment the component of the orbital moment along the field is
$$
\mu_z = -m_l\,\mu_\mathrm{B}.
$$ {#eq:stg-muz-orbit}
That a component of the angular momentum, and so of the moment, takes only discrete values is called **space quantization**. In a gradient the force $\mu_zG$ then takes only $2l+1$ values, and a beam splits into $2l+1$ separate beams.

::: figure fig:stg-vector-model {fig=q1-10-vector-model width=1 alt="Two panels with a vertical axis labelled z and horizontal dashed lines at whole multiples of hbar. Panel a, l = 1: a circle of radius 1.41 hbar and three arrows from the origin to the circle, ending on the lines m l = 1, 0 and minus 1. Panel b, l = 2: a circle of radius 2.45 hbar and five arrows ending on the lines m l = 2, 1, 0, minus 1 and minus 2. Each arrow tip has a short dashed ellipse around the axis showing the cone on which the arrow can lie."}
The vector model of space quantization. (a) For $l = 1$ the angular momentum has the size $\sqrt{2}\,\hbar$ and three allowed components along $z$, @eq:stg-lz. (b) For $l = 2$ it has the size $\sqrt{6}\,\hbar$ and five. Each vector can lie anywhere on its cone, but never along the axis.
:::

::: law law:stg-space-quantization (Space quantization) {evidence=xp:stg-1922 lean="none: an empirical law tested by measurement; quantum mechanics derives it later in Q1"}
The component of the magnetic moment of an atom along a field takes only a few discrete values. For an orbital moment of quantum number $l$ these are the $2l+1$ values of @eq:stg-muz-orbit.
:::

Before 1922 the theory gave no clear prediction for a silver atom. Bohr expected two beams, because he held that the setting $m = 0$ cannot occur. Sommerfeld probably expected three [@schmidtbocking2016]. Classical physics expected one wide band, @fig:stg-classical-band. The three answers differ so much that a rough experiment could decide between them.

## The apparatus

The **Stern-Gerlach experiment** sends a beam of atoms through a field gradient and records where they land. In the first version the atoms leave an electrically heated oven at $\qty{1323}{K}$ through a hole of $\qty{1}{mm^2}$ [@gerlach1922; @gerlach1924; @bauer2023]. They pass an aperture of $\qty{0.003}{mm^2}$ after $\qty{2.5}{cm}$, and then a slit $\qty{0.8}{mm}$ long and 0.03 to $\qty{0.04}{mm}$ wide after another $\qty{3.3}{cm}$, @fig:stg-apparatus. The slit makes a flat ribbon of atoms. The ribbon flies for $\qty{3.5}{cm}$ along the knife edge of the magnet and lands on a glass plate placed right after the magnet [@mostafaeipour2024]. Pumps keep the pressure near $10^{-5}$ millimetres of mercury, so the atoms meet no gas on the way. The silver layer was too thin to see, and it had to be developed before it showed.

::: figure fig:stg-apparatus {fig=q1-10-apparatus width=1 alt="Two panels. Panel a: a side view, to scale along the beam, of a horizontal line from an oven at the left through an aperture at 2.5 cm and a slit at 5.8 cm into a long magnet, 3.5 cm long, with a plate at its right end. Dimension lines mark 2.5 cm, 3.3 cm and 3.5 cm. Panel b: the cross section at the entrance of the magnet, to scale: a wedge labelled knife edge above a lower pole with a groove, and a thin horizontal slit, 0.8 mm long, a little below the tip of the wedge. A bar marks 0.5 mm."}
The apparatus of Gerlach and Stern, from the numbers of 1922 [@gerlach1922]. (a) A side view, to scale along the beam but stretched across it. The oven hole, the aperture and the slit make a flat ribbon of silver atoms. (b) The entrance of the magnet in cross section, to scale. The slit lies $\qty{0.22}{mm}$ below the knife edge, the distance that a recent simulation found [@mostafaeipour2024].
:::

::: experiment xp:stg-1922 (The traces of February 1922)
The data set `gerlach-stern1922` holds the numbers of the first paper [@gerlach1922; @bauer2023]. Without a field, after $\qty{4.5}{h}$, the plate showed a straight line $\qty{1.1}{mm}$ long and 0.06 to $\qty{0.10}{mm}$ wide. With the field, after $\qty{8}{h}$, the trace had the same length but split into two bands, @fig:stg-trace. At its middle the gap between the bands was $a = \qty{0.11}{mm}$, and the middles of the bands were $b = \qty{0.20}{mm}$ apart. No atoms landed between the bands. The band pulled towards the edge was a little further out and showed a bulge near its middle. The second paper measured the gradient near the edge at four distances [@gerlach1922b]. Read from a replot [@mostafaeipour2024], it falls from $\qty{2.35}{T/mm}$ at $\qty{0.150}{mm}$ to $\qty{1.12}{T/mm}$ at $\qty{0.400}{mm}$, @fig:stg-pole-pieces (b).
:::

::: figure fig:stg-trace {fig=q1-10-trace width=1 alt="Two panels drawn to one scale. Panel a, without field: a thin straight horizontal band 1.1 mm long, with dimension lines for its length and for its width, 0.10 mm at the middle and 0.06 mm near the ends. Panel b, with field: two bands that meet at both ends and bow apart at the middle. Dimension lines mark the length 1.1 mm, the gap a = 0.11 mm and the distance b = 0.20 mm between the middles of the bands. An arrow labelled towards knife edge points up."}
The two traces of February 1922, drawn to scale from the numbers of the paper [@gerlach1922]. (a) Without a field the slit gives a thin line. (b) With the field the line splits into two bands, which meet at the ends of the trace.
:::

So there are two values of $\mu_z$ and nothing between them. The trace also has the shape of a pair of lips, and the geometry of the magnet explains it. The slit is horizontal and the knife edge is above its middle. So the atoms at the ends of the slit fly further from the edge. There the gradient is weaker and the bands meet. Atoms pulled up towards the edge enter a stronger gradient, which explains why the upper band bows out further.

## The size of the splitting

How large should the gap be? An atom of speed $v$ spends the time $D/v$ in a magnet of length $D$. The force $\mu_zG$ gives it the sideways displacement $\tfrac12(\mu_zG/m_\mathrm{Ag})(D/v)^2 = \mu_zGD^2/(4K)$, with the kinetic energy $K = \tfrac12 m_\mathrm{Ag}v^2$. The two beams with $\mu_z = \pm\mu$ end up apart by
$$
\Delta = \frac{\mu G D^2}{2K}.
$$ {#eq:stg-splitting}
The rule holds while the atom stays in a region of nearly constant gradient, and with the plate at the end of the magnet. The gradient changes across the beam, so the rule gives an estimate.

The kinetic energy needs care. In the oven the mean kinetic energy is $\tfrac32k_\mathrm{B}T$. But fast atoms reach the hole more often than slow ones, in proportion to their speed. So the beam holds more fast atoms than the oven. If the atoms leave through a small hole without collisions on the way out, the mean kinetic energy in the beam is $2k_\mathrm{B}T$. @fig:stg-speed (a) shows how much the splitting depends on the speed.

::: example ex:stg-splitting-1922 (The splitting expected in 1922)
Take $\mu = \mu_\mathrm{B}$, the gradient $G = \qty{1.81}{T/mm}$ measured at $\qty{0.201}{mm}$ from the edge, $D = \qty{3.5}{cm}$ and $K = 2k_\mathrm{B}T$ at $\qty{1323}{K}$. Find $\Delta$.

The kinetic energy is $K = 2 \times \qty{1.381e-23}{J/K} \times \qty{1323}{K} = \qty{3.653e-20}{J}$. Then @eq:stg-splitting gives
$$
\Delta = \frac{(\qty{9.274e-24}{J/T})(\qty{1810}{T/m})(\qty{0.035}{m})^2}{2 \times \qty{3.653e-20}{J}} = \qty{0.281}{mm}.
$$
This is close to the $b = \qty{0.20}{mm}$ of the plate. The agreement is good for so simple a model, and @fig:stg-speed (b) shows that it depends on the distance of the beam from the edge.
:::

::: figure fig:stg-speed {fig=q1-10-speed width=1 alt="Two panels. Panel a: a falling curve of the splitting in mm, from 0 to 0.8, against the speed of the atom from 400 to 1200 metres per second, for a gradient of 1.81 T per mm and a moment of one Bohr magneton. A dot marks 639 metres per second and 0.281 mm. Panel b: four points of the expected splitting against the distance from the knife edge, from 0.10 to 0.45 mm, falling from 0.37 mm at 0.15 mm to 0.17 mm at 0.40 mm, and a horizontal dashed line at 0.20 mm labelled b, 1922. The line meets the points between 0.30 and 0.40 mm."}
The splitting for a moment of one Bohr magneton, @eq:stg-splitting. (a) At the gradient $\qty{1.81}{T/mm}$ slow atoms split more, as $1/v^2$. The dot marks the mean kinetic energy $2k_\mathrm{B}T$ of the beam. (b) The splitting for $K = 2k_\mathrm{B}T$ at the four gradients of 1922 [@gerlach1922b], against the distance from the edge. The dashed line is the measured $b$.
:::

The bands on the plate are not thin lines. Each holds atoms of all speeds, and each is blurred by the width of the slit image. The number of atoms with the kinetic energy $K$ in the beam grows as $K e^{-K/(k_\mathrm{B}T)}$. Since each deflection goes as $1/K$, the densest part of each band holds the atoms with $K = 3k_\mathrm{B}T$, as you show in @exr:stg-peak. The densest part lies at two thirds of the deflection for $2k_\mathrm{B}T$. The blur of the slit image pushes the two peaks a little apart. @fig:stg-bands puts these together for $\mu = \mu_\mathrm{B}$ at $\qty{0.201}{mm}$ from the edge. The peaks lie $\qty{0.209}{mm}$ apart, within 5 percent of $b$. A classical beam with the same moment would give one band, highest in its middle.

::: figure fig:stg-bands {fig=q1-10-bands width=0.9 alt="A graph of the number of atoms, in arbitrary units, against the position across the trace from minus 0.4 to 0.4 mm. A solid curve has two peaks at minus 0.104 and plus 0.104 mm and falls nearly to zero at the centre. A dashed curve, labelled classical, has one maximum at the centre, higher than the peaks of the solid curve. Two short vertical lines at minus 0.10 and plus 0.10 mm are labelled b, 1922."}
The trace across the middle of the plate in a model, for $\mu = \mu_\mathrm{B}$ and the gradient $\qty{1.81}{T/mm}$ at $\qty{0.201}{mm}$ from the edge. The speeds of the beam spread each band, and the slit image of width $\qty{0.08}{mm}$ blurs it. The solid curve, for two values of $\mu_z$, has peaks $\qty{0.209}{mm}$ apart. The dashed curve is the classical band. The marks show the measured $b$.
:::

::: example ex:stg-moment-1922 (The moment of silver from the trace)
Find the moment of the silver atom from $b = \qty{0.20}{mm}$. Take the peak of each band at $K = 3k_\mathrm{B}T$, and the beam at $\qty{0.201}{mm}$ from the edge.

The peaks lie apart by $\mu GD^2/(2 \times 3k_\mathrm{B}T)$. Setting this equal to $b$ gives
$$
\mu = \frac{6k_\mathrm{B}T\,b}{GD^2} = \frac{6 \times \qty{1.381e-23}{J/K} \times \qty{1323}{K} \times \qty{2.0e-4}{m}}{(\qty{1810}{T/m})(\qty{0.035}{m})^2} = \qty{9.89e-24}{J/T},
$$
which is $1.07\,\mu_\mathrm{B}$. The model of @fig:stg-bands, which adds the blur of the slit, gives $0.95\,\mu_\mathrm{B}$. The largest unknown is the distance of the beam from the edge. For distances from 0.15 to $\qty{0.30}{mm}$ the model gives 0.73 to $1.26\,\mu_\mathrm{B}$. At $\qty{0.22}{mm}$, the distance that a recent simulation of the experiment found [@mostafaeipour2024], it gives $1.00\,\mu_\mathrm{B}$.
:::

So the trace of 1922 gives a moment of about one Bohr magneton, with an uncertainty of some tens of percent. In their second paper Gerlach and Stern measured the gradient where the beam ran and found one Bohr magneton within about 10 percent [@gerlach1922b; @toennies2011]. They took the result as a direct sight of space quantization and of Bohr's magneton. Gerlach's postcard congratulated Bohr. Bohr's prediction of two beams was right, but, as the next section shows, for the wrong reason.

::: check chk:stg-experiment
1. Why did Stern need a beam in a vacuum, and not a gas in a vessel?
2. The oven runs at $\qty{1000}{K}$ instead of $\qty{1323}{K}$. How does the splitting of @ex:stg-splitting-1922 change?
3. Why do the two bands meet at the ends of the trace?
:::
