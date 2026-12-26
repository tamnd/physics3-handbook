---
title: Ways out
---

The readings of 1887 left physicists in a bind. Light was a wave, and a wave needs a medium. Yet the Earth showed no wind through that medium. How could the ether be saved? Between 1887 and 1905 three ways out were tried, and each one saved the readings of the turning stone [@french1968]. Each one also failed another test. This section takes them in turn.

## An ether that the Earth drags along

A ball that flies through the air drags a thin layer of air with it. Perhaps the Earth drags the ether near its surface in the same way. Then the ether in the cellar at Cleveland moved with the stone, there was no wind to find, and the null result follows at once.

The stars rule this out. In 1728 James Bradley found that every star traces a small ellipse in the sky over a year [@bradley1729]. It is not the parallax that he sought, which depends on the distance of the star. All stars show the same tilt, about 20 seconds of arc along the motion of the Earth. This shift is the **aberration of starlight**.

Rain shows where it comes from. Rain falls straight down, and you walk through it. Relative to you the drops come slanting from in front, and you tilt your umbrella forward. In the same way a telescope must tilt forward to catch the light of a star (@fig:gal-aberration). It moves across the light while the light runs down its tube. For light that falls at right angles to the motion, the tilt $\alpha$ satisfies

$$
\tan\alpha = \frac{v}{c} = \beta .
$$ {#eq:gal-aberration}

::: figure fig:gal-aberration {fig=r1-01-aberration width=1}
The aberration of starlight. (a) Rain falls straight down at the speed $r$ on a person who walks to the right at the speed $w$. Relative to the person the drops come slanting from in front, and the umbrella tilts forward. (b) Light from a star overhead falls at $c$, and the telescope moves to the right at the speed $v$ of the Earth. To keep the light on the axis of the tube, the telescope tilts forward by the angle $\alpha$, with $\tan\alpha = v/c$. The angle is drawn much larger than it is.
:::

The tilt needs the telescope to move through the light as the light travels down it. An ether that moved with the Earth would carry the light along with the telescope, as a closed car carries the air inside it. The light would then come straight down the tube, with no tilt. Bradley saw the tilt, so the ether near the ground does not move with the Earth. The ether must stand still for the aberration and move with the Earth for the stone. It cannot do both.

::: example ex:gal-aberration (The tilt of a telescope)
*Problem.* The Earth moves round the Sun at \qty{29.8}{km/s}. Find the angle of aberration of a star whose light falls at right angles to the motion, in seconds of arc.

*Solution.* By @eq:gal-aberration, $\tan\alpha = \beta = 0.994 \times 10^{-4}$. For so small an angle the tangent equals the angle in radians, so $\alpha = 0.994 \times 10^{-4}$ rad. A radian holds $206\,265$ seconds of arc, so the angle is $0.994 \times 10^{-4} \times 206\,265$, or 20.5 seconds of arc.

*Check.* Half a year later the Earth moves the other way, and the star tilts by the same angle to the other side. The whole swing is 41 seconds of arc. Bradley measured about 20 seconds of arc for the half swing [@bradley1729].
:::

## Light that keeps the speed of its source

A second way out keeps the Galilean rule and gives up the ether. Suppose that light leaves its source at $c$ relative to the source, as a ball leaves a thrower. In the turning stone, the lamp and the mirrors move together. Light then has the speed $c$ relative to the whole apparatus, in every direction, and there is no swing. Walther Ritz built a theory of this kind in 1908 [@french1968].

Double stars test the idea. In a close pair, each star moves toward us for half of its orbit and away for the other half. Under the rule of Ritz, light from the approaching star travels at $c + v$ and light from the receding star at $c - v$. Over a great distance $D$ the two arrive at different times. The difference is

$$
\frac{D}{c - v} - \frac{D}{c + v} \approx \frac{2D}{c}\,\beta .
$$ {#eq:gal-double-star}

Over the common denominator $c^2 - v^2$ the two fractions give $2Dv/(c^2 - v^2)$. Since $v^2$ is tiny beside $c^2$, this is $2Dv/c^2 = (2D/c)\beta$. For a star \num{1000} light years away at $\beta = 3 \times 10^{-4}$, the difference is 0.6 years. Many such pairs go round in a few days. Fast light from one part of the orbit would then overtake slow light from earlier parts. A distant observer would see the star in several places at once, or moving backwards (@fig:gal-double-star).

::: figure fig:gal-double-star {fig=r1-01-double-star width=0.85}
When the light of a double star would arrive if light kept the speed of its source. The time of arrival is drawn against the time of emission, over two orbits of the star. Each curve is for a larger distance, given by the time lag $(D/c)\beta$ in units of the period. For a small lag the curve rises steadily, and the orbit looks normal. For a large lag the curve folds back: light sent later arrives first, and one moment brings light from several parts of the orbit. Real double stars show orderly orbits.
:::

In 1913 Willem de Sitter saw no such scrambled orbits among the double stars [@desitter1913]. Later work used the X rays of double stars, and put the dependence on the speed of the source below two parts in $10^9$ [@brecher1977]. Chapter 2 adds a test on the ground, with sources at almost the speed of light (@ex:pst-pions).

## The moving arm grows shorter

The third way out keeps both the ether and its wind. In 1889 George FitzGerald, and in 1892 Hendrik Lorentz, proposed that a body that moves through the ether becomes shorter along its motion. The forces that hold its atoms together are electric, and these might change with the motion. Suppose that the arm along the wind shrinks from $L$ to

$$
L_\parallel = L\sqrt{1 - \beta^2} .
$$ {#eq:gal-contraction}

Put $L_\parallel$ for $L$ in @eq:gal-t-parallel. The round trip along the wind takes $(2L/c)\sqrt{1 - \beta^2}/(1 - \beta^2) = (2L/c)/\sqrt{1 - \beta^2}$, which is $t_\perp$ of @eq:gal-t-perp. The two arms then tie at every angle, and the swing vanishes. At the speed of the Earth the arm of \qty{11}{m} would shrink by $L\beta^2/2 = \qty{55}{nm}$, since $\sqrt{1 - \beta^2} \approx 1 - \beta^2/2$ for small $\beta$. That is a tenth of a wavelength. No ruler could see it, because the ruler would shrink with the arm.

The contraction explains every turning instrument with equal arms. Roy Kennedy and Edward Thorndike tried arms of unequal length [@kennedy1932]. Their arms differed by about \qty{16}{cm}. With the contraction, an arm of length $L_1$ takes $(2L_1/c)/\sqrt{1 - \beta^2}$ for its round trip at every angle. An arm of length $L_2$ takes the same time with $L_2$ in place of $L_1$. If the contraction is the only change, the two round trips still differ by $2(L_1 - L_2)/(c\sqrt{1 - \beta^2})$. That difference depends on the speed of the Earth through the ether, which changes with the turning of the Earth and over the year. So the fringes should drift slowly as the months go by. Kennedy and Thorndike held their instrument at a steady temperature and watched it for many months. The fringes did not drift, and the speed came out as $10 \pm 10$ km/s.

The contraction needs a partner. Kennedy and Thorndike showed that moving clocks must also run slow, by the same factor $\sqrt{1 - \beta^2}$. By 1904 Lorentz and Henri Poincaré had written down the rules for both changes. They still took them as effects of the ether on rods and on clocks, set up so that the ether always hides.

## Einstein's step

Each way out kept the ether and added a new hypothesis to hide it. In 1905 Albert Einstein went the other way [@einstein1905d]. He took the failure to find the ether wind as a law of nature. No experiment of any kind finds the speed of a laboratory that moves steadily. Light moves at $c$ in every such laboratory. The contraction and the slow clocks are then no longer extra hypotheses. They follow from these two statements, and they belong to space and time, not to an ether. Chapter 2 starts from Einstein's two statements.

::: check chk:gal-ways-out
1. Why does an ether dragged by the Earth explain the readings of 1887?
2. What does the aberration of starlight show about the motion of the ether near the ground?
3. A double star is 100 light years away, with $\beta = 2 \times 10^{-4}$. Under the rule of Ritz, find the difference in the times of arrival of light from the two halves of its orbit.
4. Why could the contraction of FitzGerald and Lorentz not explain the result of Kennedy and Thorndike?
:::
