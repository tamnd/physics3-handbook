---
title: Two postulates
---

Chapter 1 left physics with two rules that cannot both be right. Newton's mechanics keeps its form under the Galilean transformation, and Maxwell's equations do not. Either the principle of relativity fails for light, or the Galilean transformation is wrong. Which one should go? This section follows Einstein's choice of 1905, and the reasons that he gave for it.

## The magnet and the coil

Einstein's paper "On the electrodynamics of moving bodies" does not start with the ether [@einstein1905d]. It starts with a magnet and a coil of wire. Move the magnet toward the coil, and a current flows in the coil. Hold the magnet still and move the coil toward it at the same speed, and the same current flows (@fig:pst-magnet-coil). The current depends only on the motion of the one relative to the other.

::: figure fig:pst-magnet-coil {fig=r1-02-magnet-coil width=1}
The two cases of Einstein's paper of 1905 [@einstein1905d]. (a) The magnet moves toward the coil at the speed $v$, and the coil is at rest. (b) The coil moves toward the magnet at $v$, and the magnet is at rest. The meter on the coil shows the same current in both.
:::

The theory of the day told the two cases in different words. In case (a) the moving magnet changes the magnetic field at the coil. A changing magnetic field makes an electric field, and that field drives the charges round the wire. In case (b) the field at the coil does not change, and there is no electric field. The charges in the wire move with the coil through the field, and the magnetic force $q\mathbf{v}\times\mathbf{B}$ pushes them along the wire. One story uses an electric field, the other a magnetic force. Yet the two give exactly the same current.

::: example ex:pst-rod (A rod in a magnetic field, seen from two frames)
*Problem.* A metal rod \qty{0.20}{m} long slides at \qty{2.0}{m/s} across a magnetic field of \qty{0.50}{T}, as in E1, Chapter 10. The field is at right angles to the rod and to its velocity. Find the electromotive force between the ends of the rod, first in the frame of the magnet and then in the frame of the rod.

*Solution.* In the frame of the magnet the rod moves, and each charge in it feels the magnetic force $qvB$ along the rod. Take the work of that force on a charge that runs the length $\ell$ of the rod, and divide by the charge. That is the electromotive force of @eq:far-motional:

$$
\mathcal{E} = vB\ell = 2.0 \times 0.50 \times 0.20 = \qty{0.20}{V} .
$$

In the frame of the rod the charges are at rest, so the magnetic force on them is zero. Yet the rod still drives a current round a circuit. If physics is the same in both frames, then in this frame there is an electric field along the rod, of size $E = vB = \qty{1.0}{V/m}$. Over the length of the rod it gives $E\ell = \qty{0.20}{V}$, the same value.

*Check.* A tesla is a volt second per square metre. So $vB$ has the unit (m/s)(V s/m²), which is V/m, as a field should. E1, Chapter 13, found the same relation $E = vB$ for the fields of a light wave (@eq:emw-step-faraday).
:::

So what one frame calls a magnetic force, another calls an electric field. For Einstein this was an asymmetry of the theory, not of nature. Nature shows only the relative motion. Add the failure of every attempt to find the motion of the Earth through the ether, and he drew a conclusion. There is no frame of absolute rest, in electromagnetism and optics any more than in mechanics.

## The principle of relativity for all of physics

Chapter 1 stated the principle of relativity for mechanics (@def:gal-relativity). Einstein extended it to every law of physics. No experiment of any kind inside a closed laboratory can tell whether the laboratory is at rest or moves at a constant velocity. The experiment may use springs and balls, or light, magnets and clocks. The ether wind of Chapter 1 would have been such an experiment, and the principle says that it must fail.

The extended principle is a strong claim. It says that Maxwell's equations hold, with the same constants, in the frame of the Earth, of a plane, or of a fast proton. Then each of these frames finds the same speed of light, $c = 1/\sqrt{\mu_0\varepsilon_0}$, from @eq:emw-c. Einstein made this consequence a second postulate of its own, and stated it without any reference to the ether.

## One speed of light

The second postulate says that light in empty space moves at the speed $c$, whatever the motion of the body that sends it out. For sound this part would be no surprise. Sound moves at its speed relative to the air, whatever the motion of the whistle. The surprise comes with the principle of relativity. The speed $c$ then holds in every inertial frame, not only in the frame of some medium. A lamp on a fast coach sends light at $c$ relative to the coach, and the same light moves at $c$ relative to the platform.

The rule $u' = u - v$ of @eq:gal-velocity forbids exactly this. That is why the postulates look as if they contradict each other. They do not: the next sections show that they contradict only the Galilean transformation and its rule $t' = t$.

Can the speed of light depend on the speed of its source? Some physicists after 1905 proposed exactly that, a speed $c + kv$ for a source that moves at $v$ toward the observer. The ether wind would then cancel by itself, since light would always move at $c$ relative to its lamp. The Galilean rule is $k = 1$, and Einstein's postulate is $k = 0$.

::: example ex:pst-pions (Light from a source at almost the speed of light)
*Problem.* In 1964 Alväger and his colleagues at CERN made neutral pions that moved at $0.99975c$. Each pion decays into two photons, and they timed the photons sent forward [@alvager1964]. How long would those photons take over a path of \qty{30}{m} if $k = 1$, and how long if $k = 0$?

*Solution.* With $k = 1$ the photons move at $c + 0.99975c = 1.99975c$, and the time is

$$
\frac{\qty{30}{m}}{1.99975 \times \qty{2.998e8}{m/s}} = \qty{50.0}{ns} .
$$

With $k = 0$ they move at $c$, and the time is $30/c = \qty{100.1}{ns}$, twice as long.

*Check.* The experiment found a speed of $(2.9977 \pm 0.0004) \times 10^{8}$ m/s for the photons, equal to $c$ within its error. That gives $k = (-3 \pm 13) \times 10^{-5}$ [@alvager1964]. A source at almost the speed of light sends its light at $c$, not at nearly $2c$.
:::

The two postulates can now be stated together.

::: definition def:pst-postulates (The postulates of special relativity)
The two **postulates of special relativity**:

1. The principle of relativity: the laws of physics have the same form in every inertial frame. No experiment inside a closed laboratory can tell whether it is at rest or moves at a constant velocity.
2. The constancy of the speed of light: in every inertial frame, light in empty space moves at $c$, whatever the motion of its source.
:::

Einstein added a remark that later readers often skip. The ether is now superfluous [@einstein1905d]. No experiment needs a frame of absolute rest, and the theory has none. The waves of light need no medium, and the fields of E1 are physical things in their own right.

## The metre from the speed of light

Today the second postulate is built into the units of measurement. In 1983 the General Conference on Weights and Measures defined the metre anew. It is the path of light in empty space during $1/299\,792\,458$ of a second [@cgpm1983]. Since then the speed of light has the exact value $c = \const{c}$, by definition.

@fig:pst-metre shows the three definitions. The bar of 1889 had to be compared with its copies through microscopes, by eye. The line of krypton of 1960 let any good laboratory make its own metre. By 1983, lasers with steady frequencies could be counted against clocks. The frequency and the wavelength of a laser gave its speed, so the speed of light was known better than the old metre. The conference then fixed $c$ and let the metre follow from the second.

::: figure fig:pst-metre {fig=r1-02-metre width=1}
The three definitions of the metre since 1889 [@cgpm1983]. In 1889, the distance between two lines on a bar of platinum and iridium kept near Paris. In 1960, 1,650,763.73 wavelengths of the orange light of krypton-86, each \qty{605.78}{nm}. Since 1983, the path of light in empty space in $1/299\,792\,458$ of a second.
:::

The definition rests on the second postulate. If light moved at different speeds in different frames, a metre made in one laboratory would differ from a metre made in another. Every laboratory on the Earth moves, and the Earth changes its velocity through the year. Yet metres made with light agree, everywhere and in every season.

::: example ex:pst-light-ns (How far light goes in a nanosecond)
*Problem.* How far does light go in \qty{1}{ns}? A processor runs at \qty{3.0}{GHz}. A signal in the wires of the chip moves at half the speed of light. How far does it go in one tick of the clock?

*Solution.* In \qty{1}{ns} light covers $\const{c} \times 10^{-9}$ s, which is \qty{0.2998}{m}, about \qty{30}{cm}. One tick at \qty{3.0}{GHz} lasts $1/(3.0 \times 10^{9}) = \qty{0.33}{ns}$. At $c/2$ the signal covers \qty{0.15}{m} in each nanosecond, so in one tick it covers $0.15 \times 0.33 = \qty{0.050}{m}$, five centimetres.

*Check.* A chip a few centimetres across is near the limit at which a signal can cross it in one tick. That is one reason why fast chips are small.
:::

::: check chk:pst-postulates
1. In @ex:pst-rod, let the rod move at \qty{4.0}{m/s}. Find the electromotive force in the frame of the magnet, and the electric field and the electromotive force in the frame of the rod.
2. A spaceship moves away from the Earth at $0.5c$ and shines a laser forward. At what speed does the light pass a buoy at rest relative to the Earth, by each postulate? By the Galilean rule?
3. The krypton line has a wavelength of \qty{605.78}{nm}. How many wavelengths fit in \qty{1}{mm}?
4. Why can no laboratory now measure the speed of light in metres per second and find a new value? What does a careful measurement of the time of flight of light measure instead?
:::
