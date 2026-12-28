---
title: Fresnel diffraction
---

Hold a pinhole \qty{1.0}{mm} across in the beam of a red laser pointer, and move a white card behind it. At \qty{0.38}{m} the middle of the patch on the card is four times as bright as the open beam. At \qty{0.19}{m} the middle is dark. The far patterns of the last three sections cannot explain this, since here $N_\mathrm{F}$ is about 1. This section treats **Fresnel diffraction**, the pattern close to an opening, where $N_\mathrm{F}$ is about 1 or more. Fresnel found a way to add the wavelets there by cutting the opening into rings.

## Fresnel zones

Let a plane wave fall straight on a round hole, and look at a point $P$ on the axis, a distance $L$ behind it. A ring of the hole at the radius $\rho$ lies the distance $r = \sqrt{L^2 + \rho^2}$ from $P$. For $\rho$ much less than $L$ this is about $L + \rho^2/(2L)$, as in @sec:dif-huygens-fresnel. So the path grows with the square of the radius.

Cut the hole into rings at the radii where the path from the ring to $P$ exceeds $L$ by $\lambda/2$, $2\lambda/2$, $3\lambda/2$ and so on. The $n$-th cut lies where $\rho_n^2/(2L) = n\lambda/2$, at the radius
$$ \rho_n = \sqrt{n\lambda L} . $$ {#eq:dif-zone-radii}
The ring between two cuts is called a **Fresnel zone** (@fig:dif-zones (a)). Across one zone the path grows by half a wavelength, so the phase of the wavelets turns by half a turn. The wavelets of two neighbouring zones arrive, on the whole, in opposite phase.

The zones have equal areas. The $n$-th zone has the area $\pi\rho_n^2 - \pi\rho_{n-1}^2 = \pi n\lambda L - \pi(n - 1)\lambda L = \pi\lambda L$. In red light of \qty{650}{nm}, seen from \qty{1.0}{m}, the first zone is a disc of radius \qty{0.81}{mm}. The next cuts lie at 1.14 and \qty{1.40}{mm}, closer and closer together. A hole of radius $b$ holds $b^2/(\lambda L)$ zones. This is the Fresnel number of @eq:dif-fresnel-number. So $N_\mathrm{F}$ counts the zones that a round hole lays open.

::: figure fig:dif-zones {fig=e3-10-zones width=1 interactive=dif-zones}
The Fresnel zones of a point $P$ on the axis, \qty{1.0}{m} behind a round hole, in light of \qty{650}{nm}, computed. (a) The first eight zones, shaded in turn. They have equal areas, so they grow narrower outwards. (b) The phasors of thin rings of the hole, tip to tail. Each zone makes half a turn. The chord across the first half turn is the field of one open zone. The arrow below, as long as the chord from the start to the centre, is the field of the open wave. In the moving figure, open the hole zone by zone, and watch the light on the axis rise and fall.
:::

## The light on the axis

The zones give the shape of the answer, and @eq:dif-huygens-fresnel gives the numbers. Near the axis the obliquity factor $K$ is close to 1. Cut the hole into thin rings of radius $\rho$ and width $\mathrm{d}\rho$, each with the area $2\pi\rho\,\mathrm{d}\rho$.

::: derivation der:dif-axis (The light on the axis of a round hole)
The field in the hole is $E_A$ everywhere, so @eq:dif-huygens-fresnel gives
$$ E_P = \frac{i}{\lambda}\int_0^b E_A\,\frac{e^{-ikr}}{r}\,2\pi\rho\,\mathrm{d}\rho . $$
Change the variable from $\rho$ to $r$. From $r^2 = L^2 + \rho^2$ it follows that $r\,\mathrm{d}r = \rho\,\mathrm{d}\rho$. So $2\pi\rho\,\mathrm{d}\rho/r = 2\pi\,\mathrm{d}r$, and the $1/r$ drops out. The edge of the hole lies at $R = \sqrt{L^2 + b^2}$:
$$ E_P = \frac{2\pi i E_A}{\lambda}\int_L^R e^{-ikr}\,\mathrm{d}r = \frac{2\pi i E_A}{\lambda}\,\frac{e^{-ikR} - e^{-ikL}}{-ik} . $$
Since $k = 2\pi/\lambda$, the factor in front is $-E_A$. Take $e^{-ikL}$ out of the bracket:
$$ E_P = E_A e^{-ikL}\left[1 - e^{-ik(R - L)}\right] . $$
The extra path is $R - L \approx b^2/(2L)$, so the phase $k(R - L)$ is $\pi b^2/(\lambda L) = \pi N_\mathrm{F}$. The square of the bracket is $|1 - e^{-i\pi N_\mathrm{F}}|^2 = 2 - 2\cos(\pi N_\mathrm{F}) = 4\sin^2(\pi N_\mathrm{F}/2)$. With $I_A$ for the irradiance of the open beam,
$$ I_P = 4I_A\sin^2\frac{\pi N_\mathrm{F}}{2} . $$ {#eq:dif-axis}
:::

The light on the axis rises and falls as the hole opens. One open zone, $N_\mathrm{F} = 1$, gives $4I_A$, four times the open beam. Two zones give zero. Three give $4I_A$ again. The phasors of @fig:dif-zones (b) show why. The first zone makes half a turn, and its chord is twice the radius of the spiral. The second zone turns back along the other half of the circle, and closes it.

What happens with no screen at all? Then $R$ grows without end, and @eq:dif-axis keeps swinging. Here the obliquity factor matters. Far out it falls below 1, and each zone adds a little less than the one before. So the phasors wind slowly inwards, as in @fig:dif-zones (b), and end at the centre of the spiral. The chord from the start to the centre is the radius, $E_A$, as it must be. The first zone on its own gives twice the field of the whole wave. The rest of the zones together cancel half of it.

::: example ex:dif-pinhole (A pinhole in a laser beam)
A pinhole \qty{1.0}{mm} across stands in a red beam of \qty{650}{nm}. Find the distances at which the middle of the patch on a card is brightest and darkest. Then find the irradiance on the axis at \qty{2.0}{m}.

*Estimate.* The first zone fills the hole where $\lambda L = b^2$, so at $L = (\qty{0.5}{mm})^2/\qty{650}{nm}$, a little less than \qty{0.4}{m}.

*Solution.* The hole has the radius $b = \qty{0.50}{mm}$. By @eq:dif-axis the middle is brightest where $N_\mathrm{F} = 1$, 3, 5 and so on, and dark where $N_\mathrm{F} = 2$, 4, 6. From $N_\mathrm{F} = b^2/(\lambda L)$, the distance is $L = b^2/(N_\mathrm{F}\lambda)$. For one zone,
$$ L = \frac{(0.50 \times 10^{-3}\,\mathrm{m})^2}{650 \times 10^{-9}\,\mathrm{m}} = \qty{0.385}{m} . $$
Two zones give a dark middle at \qty{0.192}{m}, and three a bright one at \qty{0.128}{m}. At \qty{2.0}{m}, $N_\mathrm{F} = 0.192$, and @eq:dif-axis gives $I_P = 4I_A\sin^2(0.302) = 0.354\,I_A$. @fig:dif-pinhole-axis shows the whole curve.

*Check.* Beyond \qty{0.385}{m} the hole holds less than one zone, and the light on the axis fades. Far away, the sine of a small angle is close to the angle, and @eq:dif-axis turns into $I_P = (\pi N_\mathrm{F})^2 I_A$. This is $(\pi b^2/\lambda L)^2 I_A$, the centre of the Airy pattern of the hole. At \qty{2.0}{m} it gives $0.365\,I_A$, close to the exact value.
:::

::: figure fig:dif-pinhole-axis {fig=e3-10-pinhole-axis width=1}
The irradiance on the axis behind a pinhole \qty{1.0}{mm} across in light of \qty{650}{nm}, computed from @eq:dif-axis. It is relative to the open beam, against the distance $L$ on a logarithmic scale. It reaches $4I_A$ where the hole holds 1, 3 or 5 zones, and falls to zero where it holds 2, 4 or 6. Beyond \qty{0.385}{m} the hole holds less than one zone. There the curve follows the centre of the far pattern (dashed).
:::

## The zone plate

If the zones of opposite phase cancel, then a screen that stops every second zone will let the rest add up. Print the zones of @eq:dif-zone-radii on film, and make the even ones black. The open zones all send light to $P$ in step, and each adds the field $2E_A$. With $N$ open zones the field on the axis is about $2NE_A$, and the irradiance about $4N^2I_A$. Such a screen is called a **zone plate**, and it focuses light to the point $P$ like a lens (@fig:dif-zone-plate).

The zone plate is made for one distance $L$, which is its focal length $f$. The first zone has the radius $\rho_1 = \sqrt{\lambda f}$, so
$$ f = \frac{\rho_1^2}{\lambda} . $$ {#eq:dif-zone-plate}
The focal length depends on the colour. Red light comes to a focus closer to the plate than blue light, the other way round from a lens of glass. The plate also has foci at $f/3$, $f/5$ and so on. At $f/3$ each open zone of the plate holds three zones of the new point. Two of them cancel, and one is left. So each open zone still adds $2E_A$, and the axis is as bright as at $f$. But the zones of the new point are narrower, so the spot is three times smaller and holds less of the light.

::: figure fig:dif-zone-plate {fig=e3-10-zone-plate width=1}
A zone plate with the first zone \qty{0.50}{mm} in radius, computed. (a) The plate with 20 zones, the even ones black. It is \qty{4.5}{mm} across. (b) The irradiance on its axis in light of \qty{650}{nm}, relative to the open beam, against the distance $L$. The main focus lies at $f = \qty{0.385}{m}$, with 400 times the open beam. Further foci lie at $f/3$ and $f/5$, as bright on the axis but narrower.
:::

::: example ex:dif-zone-plate-focus (The focal length of a zone plate)
A zone plate has its first zone \qty{0.50}{mm} in radius, and 20 zones in all, of which 10 are open. Find its focal length in red light of \qty{650}{nm} and in green light of \qty{532}{nm}, and the width of its outermost zone.

*Estimate.* The plate was made for red light at \qty{0.385}{m}, as in @ex:dif-pinhole. Green light has a shorter wavelength, so its focus lies a little further away.

*Solution.* By @eq:dif-zone-plate, in red light $f = (0.50 \times 10^{-3}\,\mathrm{m})^2/(650 \times 10^{-9}\,\mathrm{m}) = \qty{0.385}{m}$. In green light, $f = (0.50 \times 10^{-3}\,\mathrm{m})^2/(532 \times 10^{-9}\,\mathrm{m}) = \qty{0.470}{m}$. The radii of the zones go as $\sqrt{n}$, so the outermost zone runs from $\rho_{19} = \sqrt{19} \times \qty{0.50}{mm} = \qty{2.179}{mm}$ to $\rho_{20} = \sqrt{20} \times \qty{0.50}{mm} = \qty{2.236}{mm}$. It is \qty{57}{\micro m} wide.

*Check.* The two foci differ by the ratio $650/532 = 1.22$ of the wavelengths. A zone \qty{57}{\micro m} wide can be printed on film. A plate for X-rays needs zones far narrower, since $\lambda$ is a thousand times smaller. Microscopes for X-rays use such plates, since glass hardly bends X-rays at all.
:::

## Poisson's spot

In 1818 Fresnel sent his memoir on diffraction to the Academy of Sciences in Paris. One of the judges, Siméon Denis Poisson, did not believe in waves of light. From Fresnel's sums he worked out that the centre of the shadow of a round disc must be as bright as the open beam. To him this was absurd. François Arago, another judge, did the experiment and found the bright spot [@arago1819]. It is now called Poisson's spot, or the spot of Arago.

Babinet's principle gives the spot in one line. A disc and a hole of the same radius $b$ are complementary screens. By @eq:dif-babinet the field on the axis behind the disc is the field of the open wave minus the field behind the hole. The derivation above gives both:
$$ E_P = E_A e^{-ikL} - E_A e^{-ikL}\left[1 - e^{-i\pi N_\mathrm{F}}\right] = E_A e^{-ikL}e^{-i\pi N_\mathrm{F}} . $$
The size of this field is $E_A$ for every disc and every distance. So the centre of the shadow of a round disc is as bright as the open beam. Seen in zones, the disc covers the first $N_\mathrm{F}$ of them. The rest of the spiral of @fig:dif-zones (b) still winds to the centre, and its chord is almost as long as the whole radius.

The spot is small. A sum over the rim of the disc puts its first dark ring at the radius $0.38\lambda L/b$. For a steel ball \qty{3.0}{mm} across in red light, seen at \qty{2.0}{m}, this is \qty{0.33}{mm} (@fig:dif-poisson). The rim must also be round to a small part of the width of the zone at the rim, $\lambda L/(2b)$, here \qty{0.43}{mm}. A ball from a bearing is round to about a micrometre, so it shows the spot well. The beam must be wider than the ball, and a short lens in front of the laser spreads it.

::: figure fig:dif-poisson {fig=e3-10-poisson width=1}
The shadow of a round disc \qty{3.0}{mm} across, in a plane wave of \qty{650}{nm}, on a screen \qty{2.0}{m} behind it, computed. (a) The shadow seen face on, with fringes round its edge and a bright spot in its middle. (b) The irradiance across the shadow, relative to the open beam, against the distance $X$ from the axis. The spot reaches the brightness of the open beam, and its first dark ring lies \qty{0.33}{mm} from the axis.
:::

## The edge

A straight edge, such as a razor blade, is the simplest screen of all. Chapter 1 showed its pattern (@fig:lit-edge-fringes). The edge of the shadow gets a quarter of the light, the lit side has fringes, and the dark side fades smoothly. For a straight edge, strips parallel to the edge serve better than rings.

Put the edge along the line $x' = 0$, with the open half at $x' > 0$. Look at a point $P$ a distance $L$ behind, at the height $X$ above the edge. The strip at $x'$ adds the extra path $(x' - X)^2/(2L)$, as in @sec:dif-huygens-fresnel. So its phase lags by $\pi(x' - X)^2/(\lambda L)$. Measure the distance from the foot of $P$ in the unit $\sqrt{\lambda L/2}$, with $w = (x' - X)\sqrt{2/(\lambda L)}$. Then the phase is $\pi w^2/2$, and the sum over the open strips needs two integrals,
$$ C(w) = \int_0^w \cos\frac{\pi t^2}{2}\,\mathrm{d}t , \qquad S(w) = \int_0^w \sin\frac{\pi t^2}{2}\,\mathrm{d}t , $$
called the Fresnel integrals. They have no answer in sines and cosines, so they are tabled and computed.

The phasors of the strips, tip to tail, make the curve with the points $(C(w), S(w))$, the Cornu spiral (@fig:dif-edge (a)). Its two arms wind into the points $(\tfrac{1}{2}, \tfrac{1}{2})$ and $(-\tfrac{1}{2}, -\tfrac{1}{2})$, as $w$ goes to plus and minus infinity. The open wave has strips on both sides of $P$, so its field is the chord between the two ends, of length $\sqrt{2}$. With the edge in place the strips start at $w_0 = -X\sqrt{2/(\lambda L)}$. The field is then the chord from the point $w_0$ to the end $(\tfrac{1}{2}, \tfrac{1}{2})$. Compare its square with the square of $\sqrt{2}$:
$$ \frac{I}{I_A} = \frac{1}{2}\left\{\left[\tfrac{1}{2} - C(w_0)\right]^2 + \left[\tfrac{1}{2} - S(w_0)\right]^2\right\} . $$ {#eq:dif-edge}

At the edge of the shadow $X = 0$, so $w_0 = 0$, and the chord runs from the centre of the spiral to one end. It is half the full chord, and $I = I_A/4$. Into the shadow, $w_0$ moves up the arm that winds into $(\tfrac{1}{2}, \tfrac{1}{2})$, and the chord shrinks steadily. So the light fades with no fringes. Into the lit side, $w_0$ moves round the other arm, and the chord grows and shrinks as it goes round. The longest chord comes at $w_0 = -1.22$, where $I = 1.37I_A$. In red light at \qty{2.0}{m} the unit $\sqrt{\lambda L/2}$ is \qty{0.81}{mm}, so this first fringe lies \qty{0.98}{mm} from the edge of the shadow. The next fringes lie at 1.89 and \qty{2.48}{mm}, closer and closer together (@fig:dif-edge (b)).

::: figure fig:dif-edge {fig=e3-10-edge width=1}
A straight edge in light of \qty{650}{nm}, computed. (a) The Cornu spiral, the points $(C(w), S(w))$, with the chord from one point to the end $(\tfrac{1}{2}, \tfrac{1}{2})$ that gives the field. (b) The irradiance on a screen \qty{2.0}{m} behind the edge, from @eq:dif-edge. It is relative to the open beam, against the height $X$ above the edge of the shadow. The ray model gives the dashed step.
:::

All the lengths of the edge pattern scale as $\sqrt{\lambda L}$. Move the screen four times as far, and the fringes grow twice as wide. A far pattern grows in proportion to $L$, so the edge fringes grow more slowly than a far pattern. Every shadow in sunlight has such fringes at its edge, but sunlight comes from a disc half a degree across. Each point of the Sun makes its own fringes, shifted a little, and together they blur out. The light of a laser comes as if from one point, so it shows them.

::: check chk:dif-fresnel
1. Find the radius of the first Fresnel zone for a point \qty{0.50}{m} behind a hole, in light of \qty{500}{nm}.
2. A round hole holds exactly two zones for a point on its axis. How bright is that point, and why?
3. A zone plate has the focal length \qty{0.40}{m} in red light. Does green light come to a focus nearer the plate or further from it?
4. Find the irradiance at the edge of the shadow of a straight edge, as a part of the open beam.
:::
