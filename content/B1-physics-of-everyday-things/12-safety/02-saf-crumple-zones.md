---
title: Crumple zones
---

When the stop fails, the car hits. Take the car of the opening: a Toyota Camry of $\qty{1719}{kg}$ that drove into a rigid wall at $\qty{57.09}{km/h}$, or $\qty{15.86}{m/s}$ [@nhtsa10146]. M1 followed its kinetic energy of $\qty{216}{kJ}$ into the bent steel of its front (@lab:crash-pulse). This section asks what the people inside feel. It uses the same data, and a second data set from the same test: the dummies in the front seats.

## The same impulse, a smaller force

Whatever the car is made of, the wall must stop it. By the theorem of impulse and momentum, @der:impulse-momentum of M1, the impulse of the wall on the car is the change of its momentum. Here it is $\qty{1719}{kg} \times \qty{15.86}{m/s} = \qty{27300}{N s}$, the same for a soft car and a hard one. A soft car spreads this impulse over a longer time, and the mean force is smaller.

The work gives the same answer in terms of distance. Treat the cabin as a body that carries the mass $m$ of the car. From the moment of contact until it stops, the cabin moves a distance $d$. Over that distance the folding front holds it back with a mean force $\bar F$, and so does the work $-\bar F d$ on it. By the theorem of work and energy this takes away all the kinetic energy, $\tfrac12 m v_0^2$. The front takes this energy as the work of bending its metal. The rigid wall does no work, because the point where it touches the car does not move. So the mean force is $\bar F = m v_0^2/(2d)$, and the mean deceleration is
$$ \bar a = \frac{v_0^2}{2d} . $$ {#eq:saf-mean-decel}
The mass has cancelled again. Double the distance, and the mean deceleration halves. Engineers build the front of a car to make $d$ as long as the room allows.

::: definition def:saf-crumple-zone (Crumple zone)
A **crumple zone** is a part of a car, at the front or the back, built to fold up in a set way in a crash. Its folds take the kinetic energy of the car as the work of bending metal, and they lengthen the distance in which the cabin stops.
:::

## The pulse of a real crash

@fig:saf-crash-pulse shows the deceleration of the cabin of the Camry, the mean of four accelerometers under the rear seat. Panel (a) plots it against time, as in @fig:crash-pulse of M1. Panel (b) plots it against the distance that the cabin moved after contact, from the integrals of @fig:crash-v-and-x. The cabin moved $\qty{0.74}{m}$ before it stopped, at $\qty{74}{ms}$. Crash engineers give an acceleration in units of $g$, where $g$ stands for the standard acceleration of free fall, $g_\mathrm{n} = \const{g_n}$. A deceleration of 20 $g$ is 20 times that, about $\qty{196}{m/s^2}$.

::: figure fig:saf-crash-pulse {fig=b1-12-crash-pulse width=1}
The deceleration of the cabin in the crash of @fig:saf-opening, the mean of four accelerometers [@nhtsa10146]. (a) Against the time after contact. The dashed line is the mean over the $\qty{74}{ms}$ of the stop, 21.9 $g$. (b) Against the distance that the cabin moved. The shaded rectangle has the same area as the curve up to $\qty{0.74}{m}$; its height is the mean over the distance, 17.3 $g$.
:::

::: example ex:saf-car-mean (The mean deceleration of the car)
Use @fig:saf-crash-pulse to find the mean deceleration of the cabin over the distance and over the time. Compare both with the peak.

*Estimate.* A speed of $\qty{16}{m/s}$ lost in $\qty{0.075}{s}$ gives about $\qty{210}{m/s^2}$, near 21 $g$. Over $\qty{0.75}{m}$, @eq:saf-mean-decel gives $256/1.5 \approx \qty{170}{m/s^2}$, near 17 $g$.

*Solution.* Over the distance, @eq:saf-mean-decel gives
$$ \bar a = \frac{(\qty{15.86}{m/s})^2}{2 \times \qty{0.74}{m}} = \qty{170}{m/s^2} = 17.3\,g . $$
Over the time, the mean is $\qty{15.86}{m/s} / \qty{0.074}{s} = \qty{214}{m/s^2} = 21.9\,g$. The peak of the curve is about 42 $g$, at $\qty{64}{ms}$.

*Check.* The two means differ, and both are right. The pulse is largest late in the stop, when the car is slow. Then the car covers little distance in each millisecond, so the mean over the distance gives that part less weight than the mean over the time. The work and the energy use the mean over the distance. The impulse uses the mean over the time. The peak is about twice either mean.
:::

How large is 17 $g$? A person of $\qty{70}{kg}$ who stopped with the cabin would need a mean force of $70 \times \qty{170}{m/s^2} = \qty{11.9}{kN}$, the weight of more than a tonne. A belt and an airbag can give that force for a tenth of a second. A person survives it.

## Stiff and soft fronts

How does the stiffness of the front set the pulse? A simple model takes the front as a spring of stiffness $k$, which the wall squeezes. This is only a sketch of real steel, which folds at a more even force, but it shows how the numbers scale.

::: derivation der:saf-spring-front (A car with a spring for a front)
A car of mass $m$ hits a wall at $v_0$, and its front acts as a spring of stiffness $k$. The front stops the car when the energy stored in it equals the kinetic energy, $\tfrac12 k d^2 = \tfrac12 m v_0^2$. So the crush is $d = v_0\sqrt{m/k}$. The force is largest at the full crush, $kd$, so the peak deceleration is
$$ a_\mathrm{max} = \frac{kd}{m} = \frac{v_0^2}{d} . $$ {#eq:saf-spring-peak}
The car moves as a mass on a spring with the angular frequency $\omega = \sqrt{k/m}$. It stops after a quarter of the period, at the time $t_\mathrm{s} = \pi/(2\omega) = \pi d/(2 v_0)$.
:::

The peak is twice the mean of @eq:saf-mean-decel, because a spring pushes hardest at the end. For the Camry, with $d = \qty{0.74}{m}$, the model gives a peak of 34.7 $g$ and a stop after $\qty{73}{ms}$. The real crash took $\qty{74}{ms}$ and peaked at 42 $g$. The spring gets the time right, and the peak to within a fifth.

Now make the front four times as stiff. The crush halves, to $\qty{0.37}{m}$. The peak doubles, to 69 $g$, and the stop takes $\qty{37}{ms}$. @fig:saf-stiff-soft compares the two pulses. Both have the same area under them, the same change of speed, because the impulse is the same. The stiff car squeezes it into half the time, at twice the height.

::: figure fig:saf-stiff-soft {fig=b1-12-stiff-soft width=0.9 interactive=saf-crush}
The pulse of the spring model of @der:saf-spring-front for a car that hits a wall at $\qty{15.86}{m/s}$. A soft front that crushes by $\qty{0.74}{m}$ stops the car in $\qty{73}{ms}$ at a peak of 34.7 $g$. A front four times as stiff crushes by $\qty{0.37}{m}$ and peaks at 69 $g$. The thin curve is the measured pulse of @fig:saf-crash-pulse.
:::

A car cannot be soft all through. The people need room, and an engine or a wheel pushed into their legs hurts them. So the car is built in two parts, as @fig:saf-cell shows. The front and the back are crumple zones, soft and long. Around the seats is a rigid cell of strong steel, made to keep its shape. The front folds so that the cell does not have to. After the crash test, the front of the Camry was more than half a metre shorter. Yet both front doors stayed shut in the crash and opened normally after it [@mga2017camry].

::: figure fig:saf-cell {fig=b1-12-cell width=0.9}
A sketch of a car seen from the side, not to scale. The front and the back are crumple zones, which fold in a crash. The rigid cell around the seats keeps its shape, so the people inside keep their room.
:::

## Inside the car: the belt and the airbag

A person in the car is not bolted to it. When the car hits the wall, a person without a belt goes on at $\qty{15.86}{m/s}$, by the first law, while the cabin slows down around them. Take a gap of $\qty{0.5}{m}$ between the chest of the driver and the wheel. The integral of the measured pulse says that the cabin falls behind the body by $\qty{0.5}{m}$ at $\qty{79}{ms}$. By then the car has stopped and moves back at $\qty{1.3}{m/s}$. So the chest hits the wheel at $\qty{17.2}{m/s}$, or $\qty{62}{km/h}$, faster than the car hit the wall. It stops in the few centimetres that the wheel and the ribs can give. Over $\qty{10}{cm}$, @eq:saf-mean-decel gives a mean of 150 $g$.

The belt changes the stop. It holds the body to the cabin from the start, so the body shares the crush of the front. And the belt stretches, so the body moves forward a little more than the cabin does. @fig:saf-belt-v shows the speed of the cabin and of the chest of the driver dummy, from the second data set. The dummy was a model of a man of average size, belted, with an airbag in the wheel and a second one at the knees [@mga2017camry].

::: figure fig:saf-belt-v {fig=b1-12-belt-v width=0.9}
The speed of the cabin and of the chest of the belted driver dummy in the crash of @fig:saf-opening, from the integrals of their measured accelerations [@nhtsa10146]. The chest starts to slow at about $\qty{25}{ms}$ and stops at $\qty{88}{ms}$, $\qty{14}{ms}$ after the cabin. The dashed line is a model of a person without a belt, who keeps the speed of the crash until the chest meets the wheel, $\qty{0.5}{m}$ ahead.
:::

::: example ex:saf-belt-force (The force of the belt)
The chest of the driver dummy stops $\qty{88}{ms}$ after contact, after moving $\qty{0.98}{m}$. Find its mean deceleration over that distance, and the mean force on a person of $\qty{70}{kg}$ who moves the same way. Compare the force with the weight.

*Estimate.* The distance is about $\qty{1}{m}$, so @eq:saf-mean-decel gives about $256/2 = \qty{130}{m/s^2}$, near 13 $g$. On $\qty{70}{kg}$ that is about $\qty{9}{kN}$.

*Solution.*
$$ \bar a = \frac{(\qty{15.86}{m/s})^2}{2 \times \qty{0.98}{m}} = \qty{128}{m/s^2} = 13.1\,g . $$
The mean force over the stop is $\qty{70}{kg} \times \qty{128}{m/s^2} = \qty{9.0}{kN}$. The weight is $\qty{70}{kg} \times \const{g_n} = \qty{0.69}{kN}$, so the force is 13 times the weight.

*Check.* The cabin stopped in $\qty{0.74}{m}$, at a mean of 17.3 $g$. The body gained $\qty{0.24}{m}$ from the stretch of the belt and the airbag, and its mean fell by a quarter. The peak was larger: the chest accelerometer read 39 $g$ at $\qty{80}{ms}$. The ribs bent inward by $\qty{23}{mm}$, against a limit of $\qty{63}{mm}$ in the test [@mga2017camry].
:::

@fig:saf-belt-fbd draws the forces on a belted person while the car stops. The two straps of the belt pull back on the hips and on the chest, and the airbag pushes back on the chest and the head. Together they stop the person. The weight and the push of the seat are small beside them. This test did not measure how the force was shared between the straps and the bag, because no load cells were fitted to the belt [@mga2017camry].

::: figure fig:saf-belt-fbd {fig=b1-12-belt-fbd width=0.8}
The free-body diagram of a belted driver while the car stops, with the car moving to the right. The lap strap and the shoulder strap pull back on the body, and the airbag pushes back on the chest and the head. The split between the three was not measured, so these three arrows are not drawn to scale. Their sum is drawn as 13 times the weight $m\mathbf{g}$, the mean of @ex:saf-belt-force. The weight and the force of the seat $\mathbf{N}$ are drawn to the same scale.
:::

The belt does three things. It makes the body stop with the cabin, so the crumple zone works for the body too. It spreads the force over the strong bones of the hips and the chest. And its stretch adds a little more distance. The airbag adds a soft stop for the head, which no belt holds.

::: check chk:saf-crumple
1. A car hits a wall at $\qty{36}{km/h}$, and its cabin moves $\qty{0.50}{m}$ before it stops. Find the mean deceleration over the distance in units of $g$.
2. In the spring model, the stiffness of the front doubles. By what factor do the crush and the peak deceleration change?
3. Why can a person without a belt hit the wheel at a higher speed than the car hit the wall?
:::
