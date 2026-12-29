---
title: Redshifts of quasars and jets that seem faster than light
---

Astronomers measure the shifts of the lines of stars and galaxies, and they find speeds from them. This section asks what a redshift can and cannot tell. It then turns to the jets of quasars, whose parts seem to cross the sky faster than light, and shows that the Doppler factor and the delays of light explain them.

## The redshift $z$

Astronomers give the shift of a line by the number $z$, with

$$
1 + z = \frac{\lambda}{\lambda_0} = \frac{f_0}{f} .
$$ {#eq:dop-z}

Here $\lambda_0$ is the wavelength of the line at rest, as measured in a laboratory, and $\lambda$ the wavelength that arrives. A positive $z$ is a shift to the red. So $1 + z = 1/D$, with $D$ the Doppler factor of @eq:dop-factor. If the shift came from a motion straight away from us at $\beta c$, then $(1 + z)^2 = (1 + \beta)/(1 - \beta)$. Solve for $\beta$:

$$
\beta = \frac{(1 + z)^2 - 1}{(1 + z)^2 + 1} .
$$ {#eq:dop-z-beta}

At small $z$ this gives $\beta \approx z$, the rule of first order. Every $z$, however large, gives a speed below $c$.

In 1963 Maarten Schmidt found the lines of hydrogen in the spectrum of the radio source 3C 273, which looks like a faint star. They were shifted by $z = 0.158$ [@schmidt1963]. Read with @eq:dop-z-beta, that is $(1.158^2 - 1)/(1.158^2 + 1) = 0.341/2.341 = 0.146$, a motion away at $0.146c$. Schmidt read the shift as that of a distant galaxy in the expanding universe, and 3C 273 became the first known quasar.

The reading as a speed is not the right one for 3C 273. A redshift has several causes, and one line does not say which of them acted:

- motion away from the receiver, by @eq:dop-factor;
- motion across the line of sight, by the transverse effect of @sec:dop-any-angle, which shifts toward the red with no motion away;
- light that climbs out of a field of gravity, which Chapter 12 finds;
- the expansion of the universe, which stretches light on its way over cosmic distances.

For the quasars the last cause wins. Its rule is not @eq:dop-z-beta, and A1 Chapter 12 treats it. The Doppler factor of this chapter holds for a source that moves in one inertial frame with the receiver. Stars of our galaxy are such sources, and so are the parts of a jet relative to its quasar.

## Jets that seem faster than light

Many quasars throw out two narrow jets in opposite directions. Radio telescopes far apart on the Earth, linked into one instrument, resolve blobs in the jets and follow them from year to year. In 1971 such measurements of the quasar 3C 279, at the distance set by its redshift, gave an apparent speed of separation about ten times the speed of light [@whitney1971]. Five years before, Martin Rees had shown that a source expanding at nearly $c$ could appear to grow faster than light [@rees1966].

Let a blob move at $\beta c$ in a direction that makes the angle $\theta$ with the line from the source to us. The source is far away, so all lines from it to us are parallel.

::: derivation der:dop-apparent (The apparent speed of a blob)
Let the blob send a flash at $t = 0$ from the point $A$, and a second flash at the time $t$ from the point $B$. Both times belong to the frame of the quasar, which we take as at rest relative to us. For a quasar at redshift $z$ all times also arrive stretched by the factor $1 + z$, and astronomers take this factor out. In the time $t$ the blob covers $\beta ct$. Of that, $\beta ct\cos\theta$ is along the line to us, and $\beta ct\sin\theta$ is across it.

The second flash starts closer to us by $\beta ct\cos\theta$, so it travels less far by that much. It leaves $t$ later than the first, but it gains the time $\beta t\cos\theta$ on the way. The two flashes arrive the time

$$
t_\mathrm{obs} = t\,(1 - \beta\cos\theta)
$$

apart. On the sky the blob has moved across the line of sight by $\beta ct\sin\theta$. The apparent speed is that distance divided by $t_\mathrm{obs}$, and in units of $c$ it is

$$
\beta_\mathrm{app} = \frac{\beta\sin\theta}{1 - \beta\cos\theta} .
$$ {#eq:dop-apparent}
:::

The denominator is the delay factor of @sec:dop-doppler. A blob that comes toward us almost catches up with its own light, so its flashes arrive crowded together, and its motion across the sky seems fast. Nothing moves faster than light. The blob moves at $\beta c$, and the speed $\beta_\mathrm{app}c$ is an apparent one, read from times of arrival. Such an apparent motion across the sky at more than $c$ is called **superluminal motion**.

For a given $\beta$, the apparent speed is largest at one angle. Set the derivative of @eq:dop-apparent with respect to $\theta$ to zero. With $s = \sin\theta$ and $k = \cos\theta$ it is proportional to $k(1 - \beta k) - \beta s^2 = k - \beta$, and it vanishes at

$$
\cos\theta = \beta , \qquad \beta_\mathrm{app,max} = \frac{\beta\sqrt{1 - \beta^2}}{1 - \beta^2} = \gamma\beta .
$$ {#eq:dop-apparent-max}

The largest apparent speed exceeds $c$ when $\gamma\beta > 1$, that is when $\beta > 1/\sqrt{2} = 0.707$. It has no upper bound: a blob with $\gamma = 10$ can seem to move at nearly $10c$. @fig:dop-jet shows the geometry and the apparent speed against the angle.

::: figure fig:dop-jet {fig=r1-10-jet width=1 interactive=dop-jet}
A jet that seems faster than light. (a) A blob moves at $0.95c$ from $A$ to $B$, at $18°$ to the line toward the observer, who is far to the right. The arrows show the part of its motion toward the observer and the part across. The light from $B$ starts closer to the observer and arrives soon after the light from $A$. (b) The apparent speed $\beta_\mathrm{app}$ against the angle $\theta$ in degrees, for $\beta = 0.7$, $0.95$ and $0.99$. The dotted line marks $\beta_\mathrm{app} = 1$. Each curve peaks at $\cos\theta = \beta$, at the height $\gamma\beta$.
:::

::: example ex:dop-jet (A jet at $0.95c$ and $18°$)
*Problem.* A blob moves at $0.95c$ at $18°$ to the line toward us. (a) Find its apparent speed. (b) Find the Doppler factor of its light. (c) A blob of the jet on the other side moves at the same speed in the opposite direction, at $162°$. Find its apparent speed and its Doppler factor.

*Solution.* (a) Here $\sin 18° = 0.3090$ and $\cos 18° = 0.9511$, so $1 - \beta\cos\theta = 1 - 0.95 \times 0.9511 = 0.0965$. By @eq:dop-apparent,

$$
\beta_\mathrm{app} = \frac{0.95 \times 0.3090}{0.0965} = \frac{0.2936}{0.0965} = 3.04 .
$$

The blob seems to move at three times the speed of light. Light sent a year apart, in the frame of the quasar, arrives \qty{0.0965}{yr}, or 35 days, apart.

(b) At $0.95c$, $\gamma = 1/\sqrt{1 - 0.9025} = 3.203$. By @eq:dop-angle the light that reaches us has the factor

$$
D = \frac{1}{\gamma\,(1 - \beta\cos\theta)} = \frac{1}{3.203 \times 0.0965} = 3.24 .
$$

(c) At $162°$ the cosine is $-0.9511$, so $1 - \beta\cos\theta = 1.9035$, and the sine is again $0.3090$:

$$
\beta_\mathrm{app} = \frac{0.2936}{1.9035} = 0.154 , \qquad D = \frac{1}{3.203 \times 1.9035} = 0.164 .
$$

*Check.* By @eq:dop-apparent-max the largest apparent speed at $0.95c$ is $\gamma\beta = 3.04$, at $\cos\theta = 0.95$, or $18.2°$. The angle of $18°$ lies close to it. The light of the blob that comes toward us has $3.24/0.164 \approx 20$ times the frequency of the light of the blob that recedes.
:::

The example explains why many jets seem one-sided. The light of the jet that comes toward us is shifted up in frequency, crowded in time and thrown forward by the headlight effect of @sec:dop-aberration. The jet that recedes has all three working against it, and often it is too faint to see.

The jet of the galaxy M87 has been followed with the Hubble Space Telescope. Between 1994 and 1998 eight of its features moved across the sky at $4c$ to $6c$ [@biretta1999]. By @eq:dop-apparent-max a feature at $6c$ needs $\gamma\beta \ge 6$, that is $\gamma \ge \sqrt{37} = 6.1$. And with $\beta$ close to 1, @eq:dop-apparent becomes $\sin\theta/(1 - \cos\theta) = \cot(\theta/2)$. This is 6 or more only when $\theta \le 18.9°$, so the jet points within $19°$ of our line of sight.

::: check chk:dop-astronomy
1. A line of hydrogen at \qty{656.3}{nm} arrives at \qty{721.9}{nm}. Find $z$, and the speed away from us that @eq:dop-z-beta gives.
2. Name two causes, other than motion away from us, that shift a line toward the red.
3. A blob moves at $0.6c$. Can it ever seem to cross the sky faster than light?
:::
