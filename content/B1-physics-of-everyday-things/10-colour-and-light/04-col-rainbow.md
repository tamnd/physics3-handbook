---
title: The rainbow
---

On a sunny morning a drop of dew hangs on the tip of a leaf. Move your head a little, and the drop flashes red, then yellow, then green and blue. Each colour leaves the drop in its own direction, and your eye catches one at a time. A shower holds millions of such drops. How do they make one bow at one angle, the same for everyone?

## A ray in a drop

Small raindrops are round, held in shape by surface tension (@sec:srf-pressure-in-drops). Take one drop and send a ray of sunlight into it. @fig:col-drop-ray follows the ray. It enters at the front and bends toward the normal, by the law of refraction. It crosses the drop and meets the back. There most of the light goes out, but a small part is reflected. That part crosses the drop again, meets the front and leaves, bending away from the normal.

Where the ray strikes the drop sets its whole path. Let $b$ be the distance of the ray from the line through the centre, as a fraction of the radius. A ray with $b = 0$ hits the drop head on, and a ray with $b = 1$ grazes its edge. The radius at the point of entry is the normal, so the ray meets it at the angle $\theta_\mathrm{i}$ with $\sin\theta_\mathrm{i} = b$. Inside, the ray goes on at the angle $\theta_\mathrm{r}$, with $\sin\theta_\mathrm{i} = n\sin\theta_\mathrm{r}$ by @eq:rfr-snell.

The path inside has a neat property. The two radii to the ends of each chord form a triangle with two equal sides. So the ray meets the back of the drop at $\theta_\mathrm{r}$ again, and the front at $\theta_\mathrm{r}$ once more. It leaves at $\theta_\mathrm{i}$, the angle at which it came in.

Now count how far the ray turns. At the entry it turns by $\theta_\mathrm{i} - \theta_\mathrm{r}$. At the back it turns by $180^\circ - 2\theta_\mathrm{r}$, as at any mirror. At the exit it turns by $\theta_\mathrm{i} - \theta_\mathrm{r}$ again. All three turns go the same way, so the total turning $D$ is
$$ D = 180^\circ + 2\theta_\mathrm{i} - 4\theta_\mathrm{r} . $$ {#eq:col-deviation}
A ray that came straight back would have $D = 180^\circ$. So $180^\circ - D$ is the angle between the ray that leaves and the direction back toward the Sun.

::: figure fig:col-drop-ray {fig=b1-10-drop-ray width=0.85 interactive=col-drop-rays}
A ray of sunlight in a round drop of water, entering at the height $b = 0.86$ of the radius above the centre. It meets the drop at $\theta_\mathrm{i}$ from the normal and goes on at $\theta_\mathrm{r}$. It is reflected once at the back and leaves at the front at $\theta_\mathrm{i}$ again. It has turned through the angle $D$ in all, and leaves at $180^\circ - D$ from the direction back toward the Sun. In the moving version the reader moves the point of entry and sets the wavelength. A graph beside the drop plots $180^\circ - D$ against $b$, with the ray marked.
:::

::: example ex:col-drop-half (A ray halfway out)
A ray of sunlight enters a drop at $b = 0.5$. By how much does it turn, if it is reflected once inside? Take $n = 1.333$.

*Estimate.* A ray that hits the drop head on comes straight back, with $D = 180^\circ$. A ray halfway out should turn a little less and come back at a small angle.

*Solution.* The ray meets the drop at $\theta_\mathrm{i} = 30^\circ$, since $\sin 30^\circ = 0.5$. Inside,
$$ \sin\theta_\mathrm{r} = \frac{0.5}{1.333} = 0.3751 , \qquad \theta_\mathrm{r} = 22.03^\circ . $$
By @eq:col-deviation,
$$ D = 180^\circ + 2 \times 30^\circ - 4 \times 22.03^\circ = 151.9^\circ . $$
The ray leaves at $180^\circ - 151.9^\circ = 28.1^\circ$ from the direction back toward the Sun.

*Check.* The answer lies below $180^\circ$, as the estimate said. All three angles are in degrees, so the sum is in degrees too.
:::

## Where the rays pile up

Sunlight falls on the whole face of the drop, with every $b$ from 0 to 1. Each ray leaves at its own angle. @fig:col-deviation plots that angle, $180^\circ - D$, against $b$. Near the centre the angle grows with $b$, as the ray of @ex:col-drop-half showed. It grows more and more slowly, stops near $b = 0.86$ and then falls back. No ray with one reflection comes back at more than about $\qty{42}{°}$.

::: figure fig:col-deviation {fig=b1-10-deviation width=1}
The angle between a ray that leaves a drop and the direction back toward the Sun, against the point of entry $b$. The lower curves are for rays reflected once inside, the upper ones for rays reflected twice. Solid curves are red light at $\qty{700}{nm}$ and dashed ones violet at $\qty{400}{nm}$. Rays reflected once reach at most $\qty{42.4}{°}$ for red and $\qty{40.6}{°}$ for violet. Rays reflected twice reach no less than $\qty{50.2}{°}$ for red and $\qty{53.6}{°}$ for violet. No ray of either kind leaves between $\qty{42.4}{°}$ and $\qty{50.2}{°}$, the shaded band.
:::

The top of the curve is flat, and that is what makes the bow. Near the top, a wide range of $b$ gives almost the same angle. All those rays leave the drop together, in a bright bundle. Rays far from the top spread over many angles and give only a faint glow. @fig:col-drop-fan draws twenty rays spaced evenly across the drop. The rays near $b = 0.86$ leave almost parallel, while the others fan out.

::: figure fig:col-drop-fan {fig=b1-10-drop-fan width=0.85}
Twenty parallel rays of sunlight, evenly spaced across the upper half of a drop, each followed through one reflection inside and out again. The four rays that enter between $b = 0.78$ and $b = 0.93$ leave almost parallel, between $\qty{40.4}{°}$ and $\qty{42.0}{°}$ from the direction back toward the Sun. They are drawn darker. The rays that enter nearer the centre or the edge leave spread over many angles. Only the paths after the reflection are drawn outside the drop.
:::

The top of the curve is where $D$ is least, so its slope is zero there. By @eq:col-deviation the slope is $\mathrm{d}D/\mathrm{d}\theta_\mathrm{i} = 2 - 4\,\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i}$. It is zero when $\theta_\mathrm{r}$ changes half as fast as $\theta_\mathrm{i}$. The law of refraction, taken one small step at a time, gives $\cos\theta_\mathrm{i} = n\cos\theta_\mathrm{r}\,\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i}$. At the least turning this reads $2\cos\theta_\mathrm{i} = n\cos\theta_\mathrm{r}$. Square both sides and put $n^2\cos^2\theta_\mathrm{r} = n^2 - \sin^2\theta_\mathrm{i}$, from the law of refraction again. Then $4\cos^2\theta_\mathrm{i} = n^2 - 1 + \cos^2\theta_\mathrm{i}$, so
$$ \cos^2\theta_\mathrm{i} = \frac{n^2 - 1}{3} . $$ {#eq:col-rainbow-min}
This ray of least turning is the rainbow ray. The angle it makes with the direction back toward the Sun is the **rainbow angle**.

::: example ex:col-rainbow-angle (The angle of the bow)
Find the rainbow angle for water with $n = 1.333$.

*Estimate.* The curve of @fig:col-deviation peaks a little above $40^\circ$, near $b = 0.86$.

*Solution.* By @eq:col-rainbow-min,
$$ \cos^2\theta_\mathrm{i} = \frac{1.333^2 - 1}{3} = \frac{0.7769}{3} = 0.2590 , \qquad \cos\theta_\mathrm{i} = 0.5089 , \qquad \theta_\mathrm{i} = 59.41^\circ . $$
So $b = \sin 59.41^\circ = 0.8608$. Inside, $\sin\theta_\mathrm{r} = 0.8608/1.333 = 0.6458$, so $\theta_\mathrm{r} = 40.23^\circ$. By @eq:col-deviation,
$$ D = 180^\circ + 2 \times 59.41^\circ - 4 \times 40.23^\circ = 137.9^\circ . $$
The rainbow angle is $180^\circ - 137.9^\circ = 42.1^\circ$.

*Check.* The value of $b$ matches the top of the curve. The angle depends only on $n$, not on the size of the drop. So drops of every size send their bright bundle the same way.
:::

## The colours in order

The index of water is a little different for each colour (@fig:col-index), so each colour has its own rainbow angle. For red light at $\qty{700}{nm}$, $n = 1.3305$. @eq:col-rainbow-min gives $\theta_\mathrm{i} = 59.56^\circ$ and $\theta_\mathrm{r} = 40.39^\circ$, so $D = 137.56^\circ$ and the rainbow angle is $\qty{42.4}{°}$. For violet at $\qty{400}{nm}$, $n = 1.3436$. Then $\theta_\mathrm{i} = 58.80^\circ$ and $\theta_\mathrm{r} = 39.54^\circ$, so $D = 139.44^\circ$ and the angle is $\qty{40.6}{°}$. Red leaves the drop at the larger angle, so red lies on the outside of the bow and violet on the inside.

The bow is $\qty{1.9}{°}$ wide from red to violet, almost four times the width of the full Moon. The Sun itself is $\qty{0.5}{°}$ across, and each point of its face makes its own bow. That smears every colour over half a degree. So the colours of a real bow overlap, and violet is often lost in blue.

Which drops send light to your eye? A drop sends its red bundle at $\qty{42.4}{°}$ from the line back toward the Sun. That line passes through your head and ends at the [antisolar point]{.idx}, where the shadow of your head falls. It is the point of the sky straight opposite the Sun. So every drop that lies $\qty{42.4}{°}$ from the antisolar point, seen from your eye, sends you red. Those drops lie on a cone with its tip at your eye, as @fig:col-cone shows. A drop a little closer to the axis of the cone sends you violet. This cone of light seen from inside is the **rainbow**.

::: figure fig:col-cone {fig=b1-10-cone width=1 interactive=col-rainbow-sky}
An observer with the Sun behind, $\qty{20}{°}$ above the horizon. The line from the Sun through the eye goes on to the antisolar point, $\qty{20}{°}$ below the horizon. Drops on a cone of half angle $\qty{42}{°}$ about this line send the rainbow ray to the eye. The top of the bow stands $\qty{22}{°}$ above the horizon. The ground hides the part of the cone below the horizon. In the moving version the reader sets the height of the Sun, and the bows rise and sink.
:::

The cone has several plain results. The bow is part of a circle about the antisolar point. Each person stands at the tip of their own cone, so two people see two different bows, made by different drops. You cannot walk to the end of a rainbow, since the cone moves with you. The higher the Sun, the lower the antisolar point and the lower the bow. From flat ground you see at most a half circle, at sunrise or sunset. From an aircraft, with drops below you too, you can see the full circle.

::: example ex:col-sun-height (Too high for a bow)
What is the greatest height of the Sun at which you can see a rainbow from flat ground? In Hanoi, at a latitude of $\qty{21.0}{°}$, can you ever see one at noon?

*Estimate.* The bow is a circle of about $\qty{42}{°}$ about a point as far below the horizon as the Sun is above it. So the bow must vanish once the Sun is about $\qty{42}{°}$ up.

*Solution.* With the Sun at the height $h$, the antisolar point lies $h$ below the horizon. The top of the red edge stands $\qty{42.4}{°} - h$ above the horizon. It sinks below the ground when $h$ passes $\qty{42.4}{°}$. At noon the Sun in Hanoi is lowest at the winter solstice, at $90^\circ - 21.0^\circ - 23.4^\circ = 45.6^\circ$, where $23.4^\circ$ is the tilt of the axis of the Earth. That is above $\qty{42.4}{°}$, so the primary bow can never stand over flat ground at noon.

*Check.* At sunset, with $h = 0$, the formula gives a half circle with its top $\qty{42.4}{°}$ up, as one sees. Rainbows in the tropics belong to the morning and the late afternoon.
:::

## The second bow and the dark band

Some light is reflected twice inside the drop before it leaves. @fig:col-second-bow follows such a ray. Each reflection at the back turns it by $180^\circ - 2\theta_\mathrm{r}$, so with two reflections the turning is
$$ D = 360^\circ + 2\theta_\mathrm{i} - 6\theta_\mathrm{r} . $$
This ray turns by more than $180^\circ$. It comes out on the other side of the line back toward the Sun, at the angle $D - 180^\circ$. The same steps as for @eq:col-rainbow-min, now with $\theta_\mathrm{r}$ changing a third as fast as $\theta_\mathrm{i}$, give $\cos^2\theta_\mathrm{i} = (n^2 - 1)/8$. For any number $k$ of reflections,
$$ \cos^2\theta_\mathrm{i} = \frac{n^2 - 1}{k^2 + 2k} . $$ {#eq:col-bow-k}

::: figure fig:col-second-bow {fig=b1-10-second-bow width=0.85}
A ray of sunlight that enters a drop near its lower edge and is reflected twice inside before it leaves. It turns through more than $180^\circ$. It leaves from the upper part of the drop and crosses the line of the entering light. It heads down at about $\qty{51}{°}$ from the direction back toward the Sun. Compare the ray of @fig:col-drop-ray, which enters above the centre and leaves at the bottom.
:::

For $n = 1.333$ and $k = 2$ this gives $\theta_\mathrm{i} = 71.84^\circ$ and $\theta_\mathrm{r} = 45.47^\circ$. Then $D = 230.9^\circ$, and the second bow lies $\qty{50.9}{°}$ from the antisolar point. Here the turning has a least value, so the angle $D - 180^\circ$ has a least value too. Rays reflected twice reach every angle above it and none below. For red, $\theta_\mathrm{i} = 71.92^\circ$ and $\theta_\mathrm{r} = 45.60^\circ$ give $\qty{50.2}{°}$. For violet, $\theta_\mathrm{i} = 71.50^\circ$ and $\theta_\mathrm{r} = 44.90^\circ$ give $\qty{53.6}{°}$. So the colours of the second bow run the other way, with red on the inside. The extra reflection lets more light escape, and the bow is fainter.

Look again at @fig:col-deviation. Rays reflected once never leave at more than $\qty{42.4}{°}$, and rays reflected twice never at less than $\qty{50.2}{°}$. The sky between the two bows gets light from neither, only the weak light scattered by the air and by drops in other ways. So the band between the bows is darker than the sky inside the first bow, where rays reflected once also land. It is called **Alexander's dark band**, after Alexander of Aphrodisias, who described it around the year 200 [@boyer1959].

A third bow, with three reflections, lies about $\qty{42}{°}$ from the Sun itself, in the glare of the sky toward the Sun. It is faint and hard to see. Problem @exr:col-third-bow finds its angle.

## A note on waves

Look closely at a bright bow, and inside its violet edge you may see faint bands of pink and green. These are the supernumerary bows. Rays cannot explain them. Near the rainbow ray, two rays with different $b$ leave the drop in the same direction after paths of different length. Their waves add or cancel, as two close tones do in beats (@sec:mus-scales). Thomas Young saw this in 1803. The bands are widest for small drops of one size [@nussenzveig1977]. The full wave theory of the rainbow, with the Airy function, belongs to Volume F10. For the rest of this book the rays are enough.

::: check chk:col-rainbow
1. A ray enters a drop at $b = 1$, grazing its edge. By @eq:col-deviation, at what angle from the direction back toward the Sun does it leave after one reflection?
2. The Sun is $\qty{30}{°}$ above the horizon. How high above the horizon is the top of the primary bow?
3. Does the second bow have red on the inside or on the outside? Why is it fainter than the first?
:::
