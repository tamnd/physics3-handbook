---
title: The field of a moving charge
---

Coulomb's law gives the field of a charge at rest (@eq:chg-coulomb-vector). This section finds the field of a charge that moves at a constant velocity, by viewing it from the frame in which it is at rest. On the way it finds how an electric field changes from one frame to another when its sources are at rest in one of them.

## The field of charged plates in two frames

Let two large parallel plates be at rest in the frame $S'$, with the charges $+\sigma'$ and $-\sigma'$ on each area. Between them the field is $\sigma'/\varepsilon_0$, at right angles to the plates (@eq:gau-plane). The frame $S'$ moves at the speed $v$ along the $x$ axis of the frame $S$. Two cases cover every direction of the field.

::: derivation der:emr-plates (The field of moving plates)
Let the plates lie parallel to the $x$ axis, so that the field $E'_y$ points across the motion. In $S$ the plates move along their own surface. Their length along $x$ contracts by $\gamma$ (@eq:tdl-contraction), and their width along $z$ does not change. The charge of a plate is the same in both frames, and its area is smaller in $S$ by $\gamma$. So $\sigma = \gamma\sigma'$.

Gauss's law is one of Maxwell's equations, and by the principle of relativity it holds in $S$ too (@sec:pst-postulates). By symmetry the field of the moving plates is still at right angles to them, so Gauss's law gives it as $\sigma/\varepsilon_0$. Then

$$
E_y = \frac{\sigma}{\varepsilon_0} = \gamma\,\frac{\sigma'}{\varepsilon_0} = \gamma E'_y .
$$

Now turn the plates so that they lie at right angles to the $x$ axis, and the field $E'_x$ points along the motion. In $S$ the plates move face first. Their sides lie along $y$ and $z$, which do not contract, so $\sigma = \sigma'$. The distance between the plates contracts, but the field of a pair of plates does not depend on that distance. So

$$
E_x = E'_x .
$$

The same steps with the plates parallel to the $x$ axis and the field along $z$ give $E_z = \gamma E'_z$. When the sources are at rest in $S'$,

$$
E_\parallel = E'_\parallel , \qquad E_\perp = \gamma E'_\perp ,
$$ {#eq:emr-e-static}

with $\parallel$ the part of the field along the motion and $\perp$ the part across it.
:::

The rule holds for any charges at rest in $S'$, not only for plates. Any static field can be built from the fields of many small pairs of plates, and each pair obeys @eq:emr-e-static. The rule does not hold when the sources also move in $S'$. Then $S'$ has a magnetic field as well, and @sec:emr-transform gives the full rule.

## The field of a point charge

Let a charge $q$ move at the speed $v$ along the $x$ axis of $S$, and let it pass the origin at $t = 0$. In its own frame $S'$ it sits at the origin of $S'$, and its field is that of Coulomb's law.

::: derivation der:emr-moving-charge (The field of a charge in uniform motion)
Take the point $(x, y, 0)$ of $S$ at the time $t = 0$. The boost (@eq:lrt-boost) gives its place in $S'$ as $x' = \gamma x$ and $y' = y$. The field in $S'$ does not change with time, so the time $t'$ of the event does not matter. With $k = 1/(4\pi\varepsilon_0)$, Coulomb's law gives at that place

$$
E'_x = \frac{kq\,\gamma x}{(\gamma^2x^2 + y^2)^{3/2}} , \qquad E'_y = \frac{kq\,y}{(\gamma^2x^2 + y^2)^{3/2}} .
$$

The charge is at rest in $S'$, so @eq:emr-e-static applies: $E_x = E'_x$ and $E_y = \gamma E'_y$. Both parts in $S$ carry the same factor:

$$
E_x = \frac{kq\,\gamma x}{(\gamma^2x^2 + y^2)^{3/2}} , \qquad E_y = \frac{kq\,\gamma y}{(\gamma^2x^2 + y^2)^{3/2}} .
$$

So $E_y/E_x = y/x$, and the field points straight away from the origin, where the charge is at $t = 0$. Let $r$ be the distance of the point from the charge, and $\theta$ the angle between the line to the point and the velocity. Then $x = r\cos\theta$ and $y = r\sin\theta$, and

$$
\gamma^2x^2 + y^2 = r^2 \left( \gamma^2\cos^2\theta + \sin^2\theta \right) = \gamma^2 r^2 \left( 1 - \beta^2\sin^2\theta \right) ,
$$

with $\beta = v/c$. The last step uses $\cos^2\theta = 1 - \sin^2\theta$ and $1/\gamma^2 = 1 - \beta^2$. Put this into $E = \sqrt{E_x^2 + E_y^2} = kq\gamma r/(\gamma^2x^2 + y^2)^{3/2}$:

$$
E = \frac{kq}{r^2} \, \frac{1 - \beta^2}{\left( 1 - \beta^2\sin^2\theta \right)^{3/2}} .
$$ {#eq:emr-moving-charge}
:::

This is the **field of a moving charge**. It points away from the place where the charge is at the same moment of $S$, along every direction. It is not the field of Coulomb's law, because its size depends on the direction. Along the line of motion, at $\theta = 0$ and $180°$, the sine is zero and the field is $kq/(\gamma^2 r^2)$, weaker than Coulomb's by $\gamma^2$. Across the line of motion, at $\theta = 90°$, the sine is one and the field is $\gamma kq/r^2$, stronger by $\gamma$. At a low speed both factors are close to 1, and Coulomb's law holds up to terms of the order $\beta^2$.

@fig:emr-pancake shows the field lines. In $S'$ they leave the charge evenly in all directions. In $S$ each line keeps its place across the motion and comes closer to the charge along it, so the lines bunch toward the plane at right angles to the motion. At $0.9c$ the field is 12 times stronger across the motion than along it. As $\beta \to 1$ the field squeezes into a thin disc that moves with the charge, like a pancake. By @eq:emr-moving-charge it falls to half its value at $90°$ about $0.77/\gamma$ rad away from the plane of the disc.

::: figure fig:emr-pancake {fig=r1-11-pancake width=1 interactive=emr-pancake}
The field lines of a charge that moves to the right, at the moment it passes the centre. (a) At rest, or at a low speed: 16 lines leave the charge at equal angles, $22.5°$ apart. (b) At $0.9c$, with $\gamma = 2.29$: the same 16 lines, which bunch toward the vertical. The arrows on the dashed circle give the size of the field at equal distances: across the motion it is $\gamma = 2.29$ times the field at rest, and along the motion $1/\gamma^2 = 0.19$ times.
:::

The field points away from where the charge is now, not from where it was when the field left it. That seems to break the rule that no signal goes faster than light. It does not. The charge has moved at the same velocity for all time, and the field near any point carries the information of that motion. If the charge stopped, the news would spread outward at $c$, and outside the sphere that the news has reached, the field would still point to where the charge would have been [@purcell2013].

Gauss's law still holds for the moving charge. The field is weaker along the motion and stronger across it, and the flux through a sphere round the charge is still $q/\varepsilon_0$. @exr:emr-gauss asks you to show it.

::: example ex:emr-lhc-field (The field of a proton of the LHC)
*Problem.* A proton of the Large Hadron Collider has the energy \qty{6.8}{TeV} (@sec:emc-relation), and its energy at rest is \qty{0.938272}{GeV}. (a) Find its field \qty{1.0}{cm} from its path, at the moment it passes, and \qty{1.0}{cm} ahead of it. (b) A detector sits \qty{1.0}{cm} from the path. For how long is the field there above half its largest value?

*Solution.* (a) Here $\gamma = E/(mc^2) = 6800/0.938272 = 7247$. At rest the field at \qty{1.0}{cm} would be

$$
\frac{ke}{r^2} = \frac{8.988 \times 10^9 \times 1.602 \times 10^{-19}}{(0.010)^2} = \qty{1.44e-5}{V/m} .
$$

By @eq:emr-moving-charge the field beside the proton is $\gamma$ times this, $7247 \times 1.44 \times 10^{-5} = \qty{0.104}{V/m}$. Ahead of it the field is $1/\gamma^2$ times the field at rest, $1.44 \times 10^{-5}/7247^2 = \qty{2.7e-13}{V/m}$.

(b) Let the detector be at the distance $b$ from the path, and let the proton be at $x$ along the path. The part of the field toward the detector is $E_y = kq\gamma b/(\gamma^2x^2 + b^2)^{3/2}$, from @der:emr-moving-charge. It is largest at $x = 0$, and it falls to half when $(1 + \gamma^2x^2/b^2)^{3/2} = 2$, or $\gamma x/b = \sqrt{2^{2/3} - 1} = 0.7664$. So the field is above half while the proton covers $2 \times 0.7664\,b/\gamma$, at nearly $c$:

$$
\Delta t = \frac{1.533\,b}{\gamma c} = \frac{1.533 \times 0.010}{7247 \times 2.998 \times 10^8} = \qty{7.1e-15}{s} .
$$

*Check.* The time is that which light takes to cross $1.533\,b/\gamma = \qty{2.1}{\micro m}$, the thickness of the pancake at the detector. A slow charge would give a pulse that lasts a time of the order of $b/v$, and the factor $\gamma$ makes the pulse shorter.
:::

::: check chk:emr-moving-charge
1. An electron moves at $0.6c$. Compare its field at \qty{1}{mm} straight ahead and at \qty{1}{mm} to the side with its field at rest.
2. At which speed is the field across the motion twice the field at rest? How large is the field along the motion then?
3. Two charges move side by side at the same velocity. In their own frame they repel by Coulomb's law. In $S$, is the electric force between them larger or smaller than in their frame? What else acts on them in $S$?
:::
