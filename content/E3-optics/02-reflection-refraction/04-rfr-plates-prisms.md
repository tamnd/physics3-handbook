---
title: Plates, depths and prisms
---

How deep is the water in a pool that you look into? Snell's law at one flat surface answers this. It also explains why a window does not move the view while a prism turns it, and you can test each answer at home.

## The apparent depth

Start with the pool. Look straight down into it. A point $P$ on the bottom, at the depth $d$, sends rays up to the eye. The rays that reach the eye leave the water close to the normal and bend away from it at the surface (@fig:rfr-depth). Drawn back, they meet at a point $P'$ above $P$. The eye sees the bottom at $P'$, at the **apparent depth** $d'$.

::: figure fig:rfr-depth {fig=e3-02-depth width=0.75}
The apparent depth. A ray from the point $P$ at the depth $d$ leaves the water at the horizontal distance $x$ from the point above $P$. Its angle is $\theta_2$ in the water and $\theta_1$ in the air. Drawn back (dashed), it meets the vertical through $P$ at $P'$, at the depth $d' = x/\tan\theta_1$. The angles are drawn larger than for a ray that reaches an eye straight above.
:::

To find $d'$, use the distance $x$ at which the ray of the figure leaves the surface. Seen from the water $x = d\tan\theta_2$, and drawn back from the air $x = d'\tan\theta_1$. So
$$ d' = d\,\frac{\tan\theta_2}{\tan\theta_1} . $$
The rays that reach an eye straight above make small angles with the normal, and then each tangent is close to its sine. Then Snell's law, $\sin\theta_1 = n\sin\theta_2$, gives
$$ d' = \frac{d}{n} . $$ {#eq:rfr-apparent-depth}
A pool \qty{2.0}{m} deep looks $2.0/1.333 = \qty{1.50}{m}$ deep from above. So people who jump into clear water often find it deeper than they expected. At a slant the bottom seems still higher: seen at $45^\circ$ from the vertical, the bottom of the same pool seems less than \qty{1.3}{m} down. This is why the far end of a pool seems shallow, and why the straw of @fig:rfr-straw seems bent.

::: example ex:rfr-coin (The coin in the mug)
Answer the question of @fig:rfr-predict. The mug is \qty{8.0}{cm} deep and \qty{8.0}{cm} wide inside. The eye looks past the near rim at $45^\circ$ from the vertical. The coin is \qty{1.8}{cm} across, with its centre \qty{6.0}{cm} from the near wall. The mug is filled with water to the rim.

*Estimate.* The ray from the eye that grazes the rim bends towards the normal in the water. So it meets the bottom short of the far corner. If it moves in by a few centimetres, the coin comes into view.

*Solution.* Follow the ray backward from the eye, past the rim and into the water. In the water its angle from the vertical is $\theta_2 = 32.0^\circ$, as in @ex:rfr-water-45. It meets the bottom at $8.0 \times \tan 32.0^\circ = \qty{5.0}{cm}$ from the near wall. Each point of the bottom beyond \qty{5.0}{cm} from the near wall now sends a ray past the rim to the eye. The coin reaches from 5.1 to \qty{6.9}{cm}, so the whole coin comes into view.

*Check.* Without the water the ray meets the bottom at \qty{8.0}{cm}, the far corner. So the water brings the bottom from 5.0 to \qty{8.0}{cm} into view. The coin also seems raised, by @eq:rfr-apparent-depth. Did you predict this?
:::

## The shift through a plate

You look through windows all day, and the world behind them does not seem bent. The reason lies in the two faces of the glass. A ray that goes through a flat plate of glass bends towards the normal at the first face. At the second face it bends away from the normal by the same angle. The layer rule of @sec:rfr-snell says why: $n\sin\theta$ is the same in the air on both sides. So the ray leaves in its first direction, but shifted to one side (@fig:rfr-plate). Inside the plate the ray goes the length $t/\cos\theta_2$, and its line is turned by $\theta_1 - \theta_2$ from the line of the incident ray. So the sideways shift is
$$ s = t\,\frac{\sin(\theta_1 - \theta_2)}{\cos\theta_2} , $$ {#eq:rfr-plate}
where $t$ is the thickness of the plate.

::: figure fig:rfr-plate {fig=e3-02-plate width=0.8}
The shift of a ray through a glass plate of thickness $t$. The ray leaves parallel to the incident ray, shifted sideways by $s$. Inside, the ray goes the length $t/\cos\theta_2$ at the angle $\theta_1 - \theta_2$ to the line of the incident ray (dotted).
:::

For a window \qty{4.0}{mm} thick, with $n = 1.52$, and a ray at $45^\circ$, $\sin\theta_2 = 0.7071/1.52$ gives $\theta_2 = 27.7^\circ$, and
$$ s = 4.0 \times \frac{\sin 17.3^\circ}{\cos 27.7^\circ} = \qty{1.34}{mm} . $$
All the rays from a distant object get the same shift. So the window moves the whole view sideways by a millimetre, and you do not notice it. A thick block of glass on a page is different. It shifts the lines of print that you see through it at a slant, and it raises them by @eq:rfr-apparent-depth (@exr:rfr-block).

## The prism

Now tilt the second face of the plate. The result is a prism, a block of glass with two flat faces at the apex angle $A$. The two bends no longer cancel. Both turn the ray the same way, towards the base of the prism (@fig:rfr-prism). The angle between the ray that leaves and the ray that arrives is the deviation $\delta$.

::: figure fig:rfr-prism {fig=e3-02-prism width=0.8}
A ray through a prism of apex angle $A$. It meets the first face at $\theta_1$ and goes on in the glass at $\theta_2$. It meets the second face at $\theta_3$ and leaves at $\theta_4$. The normals (dashed) meet at the angle $180^\circ - A$, so $\theta_2 + \theta_3 = A$. The ray is turned towards the base by the deviation $\delta$.
:::

The deviation is the sum of two turns. At the first face the ray turns by $\theta_1 - \theta_2$, and at the second face by $\theta_4 - \theta_3$. The two normals and the ray inside make a triangle whose angles give $\theta_2 + \theta_3 = A$. So the total turn is
$$ \delta = \theta_1 + \theta_4 - A . $$ {#eq:rfr-deviation}
With Snell's law at each face, $\sin\theta_1 = n\sin\theta_2$ and $\sin\theta_4 = n\sin\theta_3$, the deviation is a function of $\theta_1$ only. @fig:rfr-deviation shows it for a glass prism of $60^\circ$. The deviation is large at small and at large angles of incidence. Between them it has a least value.

::: figure fig:rfr-deviation {fig=e3-02-deviation width=0.75 interactive=rfr-prism}
The deviation $\delta$ of a glass prism with $A = 60^\circ$ and $n = 1.52$ against the angle of incidence $\theta_1$. Below $\theta_1 = 29.4^\circ$ the light does not leave by the second face. The deviation is least, $38.9^\circ$, at $\theta_1 = 49.5^\circ$, where the ray goes through the prism symmetrically. In the moving figure, turn the prism and watch the deviation pass its least value.
:::

The least value comes where the ray goes through the prism symmetrically, with $\theta_1 = \theta_4$ and $\theta_2 = \theta_3 = A/2$, because rays can be reversed. If the least deviation came at an angle with $\theta_1 \ne \theta_4$, the reversed ray, which goes in at $\theta_4$, would have the same deviation. The curve would then have two lowest points, but it has only one. At the symmetric path, @eq:rfr-deviation gives $\theta_1 = (A + \delta_\mathrm{m})/2$, and Snell's law at the first face gives
$$ n = \frac{\sin\big((A + \delta_\mathrm{m})/2\big)}{\sin(A/2)} . $$ {#eq:rfr-min-deviation}
The least deviation $\delta_\mathrm{m}$ is the **angle of minimum deviation**.

::: example ex:rfr-prism-60 (A glass prism of 60 degrees)
Find the angle of minimum deviation of a glass prism with $A = 60^\circ$ and $n = 1.52$, and the angle of incidence at which it comes.

*Estimate.* For a thin prism the deviation is about $(n - 1)A = 31^\circ$. A prism of $60^\circ$ is not thin, and the sines grow more slowly than the angles, so the deviation is somewhat larger.

*Solution.* At the symmetric path $\theta_2 = A/2 = 30^\circ$, so $\sin\theta_1 = 1.52 \times 0.5 = 0.760$ and $\theta_1 = 49.46^\circ$. By @eq:rfr-deviation with $\theta_4 = \theta_1$, $\delta_\mathrm{m} = 2 \times 49.46^\circ - 60^\circ = 38.9^\circ$.

*Check.* Put $\delta_\mathrm{m}$ back into @eq:rfr-min-deviation: $\sin(49.5^\circ)/\sin(30^\circ) = 0.760/0.500 = 1.52$.
:::

The minimum matters in the laboratory. At the minimum the curve is flat, so a small error in the angle of incidence does not change the deviation. That makes it the best way to measure an index. A spectrometer turns the prism until the image of a slit stops and turns back, and reads $\delta_\mathrm{m}$ to an arcminute. For the prism of @ex:rfr-prism-60, an arcminute changes $n$ by $1.9 \times 10^{-4}$, so the index is found to about two parts in the fourth decimal place. Newton and later Fraunhofer measured indices in this way. They also saw that the index of glass is a little larger for blue light than for red light. So a prism turns blue more than red, and it spreads white light into its colours. Chapter 13 explains why (@sec:lim-dispersion), and Chapter 12 compares the prism with the grating (@mis:grt-prism).

::: check chk:rfr-plates-prisms
1. A coin lies at the bottom of a glass of water \qty{12}{cm} deep. How deep does it seem from straight above?
2. A fish \qty{1.0}{m} below the surface looks straight up at a bird \qty{2.0}{m} above the surface. How far above the surface does the bird seem to the fish?
3. A ray meets a glass plate along its normal. Find its shift.
4. A prism of $60^\circ$ has $\delta_\mathrm{m} = 37.2^\circ$. Find its index.
5. Why is the minimum of the deviation the best point at which to measure an index?
:::
