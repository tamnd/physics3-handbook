---
title: Helmets
---

A cyclist falls sideways, and the head hits the road from about the height of a standing person. The head reaches the road at about $\qty{5.4}{m/s}$, the speed of a fall from $\qty{1.5}{m}$. A car has more than half a metre of crumple zone to stop in. A head has the thickness of its scalp, or the few centimetres of foam in a helmet. This section shows why those centimetres matter so much, and how engineers rate the blow to a head.

## The head without a helmet

Take a head of $\qty{4.7}{kg}$, the mass of the test headform that helmet labs use [@mills2003]. At $v = \qty{5.42}{m/s}$ it has the kinetic energy $\tfrac12 m v^2 = \qty{69}{J}$. Something must take this energy away in the distance that the head stops in. A bare skull on a road stops in the few millimetres that the scalp and the bone give.

Mills and Gilchrist dropped a headform covered with a rubber scalp $\qty{4}{mm}$ thick onto a flat steel plate [@mills2003]. Dropped from $\qty{10}{cm}$, the force grew nearly in step with the squash of the scalp, by about $\qty{2.8}{kN}$ for each millimetre. So the bare head behaves as a stiff spring. By @eq:saf-spring-peak, with $k = \qty{2.8e6}{N/m}$, the peak deceleration is
$$ a_\mathrm{max} = v\sqrt{\frac{k}{m}} = \qty{5.42}{m/s} \times \sqrt{\frac{\qty{2.8e6}{N/m}}{\qty{4.7}{kg}}} = \qty{4180}{m/s^2} = 427\,g . $$
In the spring model the head stops after $\qty{7.0}{mm}$, in a quarter of a period, $\qty{2.0}{ms}$. The model spring then gives all the energy back, so the whole pulse, with the bounce, lasts $\qty{4.1}{ms}$. But $\qty{7.0}{mm}$ is more than the $\qty{4}{mm}$ of the rubber scalp. The scalp would bottom out on the bone, so the real peak would be higher still. A real head is stiffer than the headform, so it would fare worse. The authors note that a test of a headform with no helmet, dropped from $\qty{1.5}{m}$, cannot be done, because the blow would damage the instruments inside it.

## A helmet in section

@fig:saf-helmet-section shows a bicycle helmet cut through. Most of it is a layer of rigid foam, the liner. Outside the foam is a thin plastic shell, about $\qty{0.3}{mm}$ thick on a bicycle helmet and about $\qty{4}{mm}$ on a motorcycle helmet [@mills2003]. The shell spreads a blow on a sharp edge over more of the foam and lets the helmet slide on the road. Inside the foam are soft pads, for comfort and fit, which do little in a crash.

::: figure fig:saf-helmet-section {fig=b1-12-helmet-section width=0.8}
A bicycle helmet cut through, on a head that hits the road. A thin shell covers a liner of rigid foam about $\qty{25}{mm}$ thick. Soft pads sit between the liner and the head. In the impact the foam crushes over the patch where the helmet meets the road. The sketch is not to scale.
:::

::: definition def:saf-helmet-liner (Helmet liner)
The **helmet liner** is the layer of rigid foam between the shell of a helmet and the head, most often expanded polystyrene (EPS). In an impact it crushes, takes the kinetic energy of the head as work, and lengthens the distance in which the head stops.
:::

## Foam that crushes

EPS is made of small beads of polystyrene, blown up with gas and pressed together. Most of its volume is gas in closed cells. Squeeze a block of it, and @fig:saf-foam shows what happens. At first it acts as a stiff spring. Then, at the yield stress, the cell walls buckle and crush, and the foam shortens a long way at a nearly constant stress. This plateau is where it takes up energy. Only when the cells are flat, near $90\,\%$ of the way, does the stress shoot up. The foam from one bicycle helmet, with a density of $\qty{83}{kg/m^3}$, began to yield at $\qty{1.0}{MPa}$ [@mills2003].

::: figure fig:saf-foam {fig=b1-12-foam width=0.8}
The shape of the stress against the strain for a rigid foam squeezed in one direction, a sketch and not a measurement. A short stiff rise ends at the yield stress. Then the foam crushes along a plateau, where the stress rises slowly. Near a strain of 0.9 the cells are flat, and the stress rises steeply. The shaded area up to a strain is the energy taken up by each cubic metre of foam.
:::

The crushed foam does not spring back. Its cells stay broken, so the work done on it is lost as heat and broken walls, not given back to the head. This is what a liner should do: a spring that gave the energy back would bounce the head off the road. It is also why a helmet is used once. After a hard blow the liner is thinner where it hit, even when the shell looks whole.

## How thick should the liner be?

Suppose the foam pushed on the head with a constant force $F$, all the way through its crush $s$. The work $Fs$ must take the kinetic energy $\tfrac12 m v^2$. So
$$ s = \frac{v^2}{2a} , \qquad a = \frac{F}{m} , $$ {#eq:saf-liner}
which is @eq:saf-mean-decel again, now with a deceleration that does not change.

::: example ex:saf-liner (The least crush for 250 g)
The European test of bicycle helmets, EN 1078, drops a helmet on a headform onto a flat steel anvil at $\qty{5.42}{m/s}$ [@en1078]. The headform must not pass 250 $g$. Find the least crush that a liner of constant force needs, and the force.

*Estimate.* At 250 $g$, about $\qty{2500}{m/s^2}$, @eq:saf-liner gives $30/5000 = \qty{0.006}{m}$. The force is $5 \times 2500 \approx \qty{12}{kN}$.

*Solution.* The deceleration is $250 \times \const{g_n} = \qty{2452}{m/s^2}$. Then
$$ s = \frac{(\qty{5.42}{m/s})^2}{2 \times \qty{2452}{m/s^2}} = \qty{6.0e-3}{m} = \qty{6.0}{mm} , $$
and the force is $F = \qty{4.7}{kg} \times \qty{2452}{m/s^2} = \qty{11.5}{kN}$.

*Check.* The head stops in $2s/v = \qty{2.2}{ms}$. Six millimetres of crush at a constant force would pass the test. Real liners are 25 to $\qty{30}{mm}$ thick [@mills2003]. The next paragraphs say why.
:::

There are two reasons for the extra thickness. First, 250 $g$ is the line between a pass and a fail, not a safe level. Mills and Gilchrist suggest that the peak force should not pass $\qty{10}{kN}$. Their headform had a mass of $\qty{4.7}{kg}$, so this force gives it $\qty{10000}{N}/\qty{4.7}{kg} = \qty{2130}{m/s^2}$, which is 217 $g$. The authors round it to about 200 $g$. The foam should then crush to about $90\,\%$ by the end of the test [@mills2003]. A lower force needs a longer crush.

Second, a head is round. When a helmet meets a flat road, only a small patch of foam crushes at first. As the head sinks in, the patch grows. For a sphere of radius $R$ that sinks a depth $x$ into a flat surface, the patch has the area $2\pi R x$, for $x$ small beside $R$. With a foam of yield stress $\sigma$, the force is
$$ F = 2\pi R \sigma\, x . $$ {#eq:saf-helmet-spring}
The force grows in step with the crush, like a spring of stiffness $k = 2\pi R\sigma$ [@mills2003]. For a helmet of outer radius $R = \qty{0.13}{m}$ and a foam with $\sigma = \qty{0.4}{MPa}$, $k = \qty{3.3e5}{N/m}$, or $\qty{330}{N/mm}$. @fig:saf-liner compares a spring liner with a liner of constant force. To stop the same head at the same peak, the spring needs twice the crush, because the area under a triangle is half that of a rectangle.

::: figure fig:saf-liner {fig=b1-12-liner width=0.8}
The force on the head against the crush of the liner, for a head of $\qty{4.7}{kg}$ that hits a flat road at $\qty{5.42}{m/s}$. Both liners take the $\qty{69}{J}$ of the head, the shaded area, and both peak at 250 $g$. A liner of constant force crushes $\qty{6.0}{mm}$. A liner whose force grows in step with the crush, as on a round head, needs $\qty{12.0}{mm}$.
:::

## The head with a helmet

Mills and Gilchrist measured the force against the crush for a real helmet on a flat surface at $\qty{5.4}{m/s}$ [@mills2003]. It rose nearly in a straight line, with a slope of $\qty{253}{N/mm}$. Put $k = \qty{2.53e5}{N/m}$ into the spring model:
$$ a_\mathrm{max} = \qty{5.42}{m/s} \times \sqrt{\frac{\qty{2.53e5}{N/m}}{\qty{4.7}{kg}}} = \qty{1.26e3}{m/s^2} = 128\,g . $$
The foam crushes by $\qty{23}{mm}$, and the head stops in a quarter of a period, $\qty{6.8}{ms}$. The whole pulse of the model, with its bounce, lasts $\qty{13.5}{ms}$. The measured peak of the same helmet in that test was 132 $g$. @fig:saf-head-drop compares the head with and without the helmet.

::: figure fig:saf-head-drop {fig=b1-12-head-drop width=0.9 interactive=saf-helmet}
The deceleration of a head of $\qty{4.7}{kg}$ that hits a flat surface at $\qty{5.42}{m/s}$, in the spring model. The model gives all the energy back, so each pulse includes the bounce. With a helmet ($\qty{253}{N/mm}$, the slope measured by @mills2003), the pulse peaks at 128 $g$ and lasts $\qty{13.5}{ms}$. Without a helmet (the headform with a scalp, $\qty{2800}{N/mm}$), it peaks at 427 $g$ and lasts $\qty{4.1}{ms}$. The dashed line is the limit of 250 $g$ of EN 1078 [@en1078].
:::

This answers the question of the chapter. In the model the head always bounces back at the speed it came in with. So within the model the impulse is the same with and without the helmet, and the two pulses of @fig:saf-head-drop have the same area. The helmet stretches the stop from $\qty{7}{mm}$ to $\qty{23}{mm}$, and from $\qty{2.0}{ms}$ to $\qty{6.8}{ms}$. The peak falls from 427 $g$ to 128 $g$, more than three times. Real foam does not spring back like the model. It keeps about $90\,\%$ of the energy (@exr:saf-helmet-curve), so the head hardly bounces, and the real pulse is shorter than the pulse of the model. A few centimetres make a large difference, because the distance that they replace is a few millimetres.

## The head injury criterion

Is the peak the right measure of harm? A brain can take a large acceleration for a short time, but not for a long time. Tests on cadavers and animals in the 1960s gave a curve of the acceleration that a skull could take for each duration. In 1971 John Versace proposed one number to sum up a pulse [@versace1971]. Its modern form is the head injury criterion.

::: definition def:saf-hic (Head injury criterion)
Let $a(t)$ be the magnitude of the acceleration of the head, in units of $g$. For each window of time from $t_1$ to $t_2$, take the mean acceleration $\bar a$ over the window. The **head injury criterion** is the largest value of
$$ \mathrm{HIC} = (t_2 - t_1)\, \bar a^{\,2.5} , \qquad \bar a = \frac{1}{t_2 - t_1}\int_{t_1}^{t_2} a\,\mathrm{d}t , $$ {#eq:saf-hic}
over all windows no longer than a set width, with $t_2 - t_1$ in seconds. With a width of $\qty{15}{ms}$ it is called HIC15.
:::

The power 2.5 works in two directions. For a pulse of constant acceleration $a_0$ that lasts a time $T$ shorter than the window, the best window is the pulse itself, and $\mathrm{HIC} = T a_0^{2.5}$. A pulse of 100 $g$ for $\qty{10}{ms}$ gives $0.010 \times 100^{2.5} = 1000$. For the same acceleration a shorter pulse is milder. Halve the time, and you may raise the acceleration by $2^{1/2.5} = 1.32$ times for the same HIC. For the same change of speed, $a_0 T$, a shorter pulse is harsher. Halve the time, and the acceleration doubles, so the HIC grows $2^{1.5} = 2.8$ times.

::: example ex:saf-hic (The HIC of a half-sine pulse)
A head pulse rises and falls as half a sine wave, with a peak of 100 $g$ and a duration of $\qty{10}{ms}$. Find its HIC.

*Estimate.* The mean of a half sine over its whole length is $2/\pi$ of the peak, 64 $g$. Then $0.010 \times 64^{2.5} \approx 330$. A shorter window round the peak has a higher mean, so the HIC is somewhat larger.

*Solution.* A window of width $w$ centred on the peak has the mean
$$ \bar a = \frac{2 a_\mathrm{max} T}{\pi w} \sin\frac{\pi w}{2T} , $$
from the integral of the sine. The whole pulse, $w = \qty{10}{ms}$, gives $\bar a = 63.7\,g$ and $\mathrm{HIC} = 323$. The middle $\qty{4.0}{ms}$ gives $93.6\,g$ but only $339$. In between, the middle $\qty{6.7}{ms}$, from 1.65 to $\qty{8.35}{ms}$, gives $\bar a = 82.5\,g$ and
$$ \mathrm{HIC} = 0.0067 \times 82.5^{2.5} = 415 . $$
A computer that tries every window finds the same best window and the same value.

*Check.* The answer lies between 323, the value for the whole pulse, and 1000, the value for a pulse that stays at the peak. A wider or a narrower window gives less.
:::

@fig:saf-hic shows the criterion at work on the heads of the two dummies in the crash of the opening. The passenger dummy, a model of a small woman, reached a peak of 59 $g$ at $\qty{77}{ms}$. Its worst window of $\qty{15}{ms}$ ran from 67.8 to $\qty{82.8}{ms}$, with a mean of 54.9 $g$, and its HIC15 was 335. The driver had 140. The limit of the test for both is 700 [@mga2017camry]. Both heads met the airbags, not the wheel or the dashboard.

::: figure fig:saf-hic {fig=b1-12-hic width=1}
(a) The acceleration of the heads of the two dummies in the crash of @fig:saf-opening [@nhtsa10146]. The shaded windows are the worst $\qty{15}{ms}$ of each. Their HIC15 is 335 for the passenger and 140 for the driver, as the report of the test gives [@mga2017camry]. (b) The half-sine pulse of @ex:saf-hic, 100 $g$ for $\qty{10}{ms}$. Its worst window is the middle $\qty{6.7}{ms}$, and its HIC is 415.
:::

For the helmet of @fig:saf-head-drop, the half sine of 128 $g$ over $\qty{13.5}{ms}$ has a HIC of about 1050. The bare head has about 6300. Both are upper values, because a real liner keeps most of the energy and its pulse is shorter. EN 1078 limits only the peak, and in this model a helmet that passes it can still give a HIC near 1000. A foam that crushed at a constant force over the same $\qty{23}{mm}$ would give 64 $g$ for $\qty{8.6}{ms}$, with a HIC of 280. Much of the thickness of a liner goes to the round shape of the head.

## Helmets on the road

Do helmets save lives on real roads? A review of the studies of motorcycle crashes looked at the risk of death and the risk of a head injury [@liu2008]. A helmet lowers the first by about $42\,\%$, and the second by about $69\,\%$. Viet Nam made helmets the law for everyone on a motorbike on 15 December 2007. In 20 hospitals, the three months after the law were compared with the three months before. Among the road injuries, the risk of a head injury fell by about $16\,\%$, and the risk of death by about $18\,\%$ [@passmore2010]. A helmet that is not fastened, or does not fit, can come off before the head hits. The numbers count helmets as they were worn.

::: check chk:saf-helmets
1. A liner pushes with a constant force of $\qty{5.0}{kN}$ on a head of $\qty{4.7}{kg}$ that hits the road at $\qty{5.42}{m/s}$. Find the deceleration in units of $g$ and the crush.
2. A head has a constant acceleration of 80 $g$ for $\qty{12}{ms}$. Find its HIC15.
3. Why should a helmet be thrown away after a hard fall, even if it looks whole?
:::
