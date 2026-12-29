---
title: "Images: corners and spheres"
---

A charge $q$ at the height $h$ above a grounded metal plane has the field of $q$ and of a charge $-q$ at the depth $h$, its image (@eq:cap-image). The pair gives $V = 0$ on the plane and $V \to 0$ far away, so by @thm:bnd-first it gives the potential above the plane, and nothing else does. The charge drawn into the plane is $-q$ in all, densest under the charge (@eq:cap-induced), and it pulls the charge with $q^2/(4\pi\varepsilon_0(2h)^2)$, the force of the image (@eq:cap-image-force). F4 found the same answer from the Green's function of half of space (@eq:grn-image). The method works whenever a few charges outside the region make the boundary an equipotential. This section finds them for a corner and for a sphere.

## A corner

Two grounded plates meet at a right angle along the $z$ axis, and a charge $q$ sits between them at $(x_0, y_0)$. The image of $q$ in the plate $x = 0$ is $-q$ at $(-x_0, y_0)$. That makes the plate $x = 0$ an equipotential, but not the plate $y = 0$. Reflect both charges in $y = 0$: $-q$ at $(x_0, -y_0)$ and $+q$ at $(-x_0, -y_0)$. The four charges now sit at the corners of a rectangle with signs that alternate round it. Each plate is a line of mirror symmetry with opposite charges on its two sides, so each is at $V = 0$. Three images do it (@fig:bnd-corner (a)).

The same works for any angle $\pi/n$ with $n$ a whole number. Reflect $q$ in each plate, then the images in the plates again, and so on. The images lie on a circle round the edge, with signs that alternate, and after $2n - 1$ images the reflections close up on $q$ itself. For $60°$ there are five images (@fig:bnd-corner (b)). For an angle that is not of the form $\pi/n$, the chain of reflections does not close, or an image falls inside the region, where it would add a charge that is not there. Then the method fails, and the field near the edge needs the conformal maps of F4 (@sec:anf-edges). Near the edge of a corner of angle $\beta$ the potential grows as $r^{\pi/\beta}$, so in a right angle the field and the induced charge vanish at the edge, as $r$. The charge on the plates crowds near the foot of $q$ on each plate and thins toward the edge.

::: figure fig:bnd-corner {fig=e4-01-corner width=1 interactive=bnd-corner}
Images in a grounded corner. (a) A right angle with the charge $q$ (accent) at $(1, 1.5)$ and three images (open circles) with the signs $-$, $+$, $-$ round a rectangle. The equipotentials of the four charges are drawn inside the corner; the plates are the equipotential $V = 0$. (b) An angle of $60°$ with five images on a circle round the edge, with signs that alternate. The images outside the region are drawn faint with the dashed lines of the reflections. In the moving figure, the sliders set the angle $180°/n$ and the place of the charge, and the images, the equipotentials and the pull on the charge follow.
:::

The force on $q$ is the force of its images. Put $q$ at the distance $d$ from both plates of a right angle. The two images $-q$ are at the distance $2d$, along each axis, and the image $+q$ is at $2\sqrt{2}\,d$ across the corner. The force points to the edge with the size
$$ F = \frac{q^2}{4\pi\varepsilon_0 d^2}\left(\frac{2}{4}\cos 45° - \frac{1}{8}\right) = 0.229\,\frac{q^2}{4\pi\varepsilon_0 d^2} . $$
Two plates far apart, each pulling with its own image, would give $\sqrt{2}/4 = 0.354$ in the bracket. The corner pulls less, because the third image repels. Each plate is drawn by the charge of the other, and the induced charge is not the sum of the charges each plate would hold by itself. For $q = \qty{1}{nC}$ at $d = \qty{1}{cm}$ the force is \qty{20.5}{\micro N}.

## A grounded sphere

A grounded metal sphere of radius $a$ has its centre at the origin, and a charge $q$ sits at the distance $d > a$ from the centre. F4 found the image from the series of Legendre polynomials (@ex:lgd-image). Here is the direct check.

::: derivation der:bnd-sphere-image (The image in a sphere) {lean="none: the algebra of the two distances is not in physics3-lean yet; it is asked for"}
Put the image $q'$ on the line to $q$ at the distance $b = a^2/d$ from the centre. Take any point P on the sphere, at the angle $\theta$ from that line. Its distances from $q$ and from the image are $r_1$ and $r_2$, with
$$ r_1^2 = a^2 + d^2 - 2ad\cos\theta , \qquad r_2^2 = a^2 + b^2 - 2ab\cos\theta = \frac{a^2}{d^2}\left(d^2 + a^2 - 2ad\cos\theta\right) = \frac{a^2}{d^2}\,r_1^2 . $$
So $r_2/r_1 = a/d$ at every point of the sphere, and $q/r_1 + q'/r_2 = 0$ there if
$$ q' = -\frac{a}{d}\,q , \qquad b = \frac{a^2}{d} . $$ {#eq:bnd-sphere-image}
:::

The image lies inside the sphere and is smaller than $q$. Outside the sphere, $q$ and $q'$ give the potential, by @thm:bnd-first. The charge on the sphere is $q'$, by Gauss's law round the sphere: all the flux that ends on it is the flux of the image. So a grounded sphere takes from the ground the charge $-qa/d$, less than $q$ in size, because some lines from $q$ miss it and go far away. The force on $q$ is the pull of its image,
$$ F = \frac{q\,q'}{4\pi\varepsilon_0(d - b)^2} = -\frac{q^2\,a\,d}{4\pi\varepsilon_0\left(d^2 - a^2\right)^2} . $$ {#eq:bnd-sphere-force}
Far away it falls as $1/d^3$, faster than between two charges, since the induced charge shrinks as $a/d$. Close in, with the gap $g = d - a$ much smaller than $a$, it becomes $-q^2/(4\pi\varepsilon_0(2g)^2)$, the pull of a plane, as it should.

## An insulated sphere

Now cut the wire to the ground, so that the sphere keeps its charge $Q$. The image $q'$ by itself would give the sphere the charge $q'$ and the potential zero. Add a second image $Q - q'$ at the centre. A charge at the centre keeps the sphere an equipotential, since every point of it is at the distance $a$, and it brings the total charge to $Q$. By @thm:bnd-second the charge $q$ and the two images give the field outside the insulated sphere. The potential of the sphere is now $(Q - q')/(4\pi\varepsilon_0a) = (Q + qa/d)/(4\pi\varepsilon_0 a)$.

A neutral sphere, $Q = 0$, carries $-qa/d$ at the point $b$ and $+qa/d$ at the centre (@fig:bnd-sphere (a)). The near image is closer to $q$, so the attraction wins. The force on $q$ is
$$ F = -\frac{q^2}{4\pi\varepsilon_0}\left(\frac{a\,d}{(d^2 - a^2)^2} - \frac{a}{d^3}\right) = -\frac{q^2}{4\pi\varepsilon_0}\,\frac{a^3\left(2d^2 - a^2\right)}{d^3\left(d^2 - a^2\right)^2} . $$ {#eq:bnd-neutral-force}
Far away it becomes $-2q^2a^3/(4\pi\varepsilon_0 d^5)$. A neutral conductor attracts a charge of either sign. This is the pull of a comb on scraps of paper, and Chapter 2 finds the same $1/d^5$ for a dipole that the field of $q$ induces in a small body.

::: figure fig:bnd-sphere {fig=e4-01-sphere width=1}
A charge near an insulated sphere. (a) A neutral sphere of radius $a$ with the charge $q$ (accent) at $d = 2.5a$. The image $-qa/d$ sits at $a^2/d$ and the image $+qa/d$ at the centre (open circles). The equipotentials of the three charges are drawn outside; the sphere is one of them. (b) The force $F$ on $q$ in units of $F_0 = q^2/(4\pi\varepsilon_0a^2)$ against $d/a$, for a grounded sphere (ink), a neutral sphere (dashed) and a sphere with the charge $Q = q$ (accent). A positive force repels. The charged sphere repels far away and attracts closer than $d/a = 1.618$ (dot).
:::

A sphere that carries $Q$ of the same sign as $q$ repels far away, where the centre charge wins. But the near image grows without bound as $q$ comes close, so every charged sphere attracts a charge that comes close enough. With $Q = q$ the force vanishes at $d = 1.618\,a$, the golden ratio, and inside that the sphere pulls (@fig:bnd-sphere (b)). This is why a charged body can still pick up a speck charged with the same sign, once the speck is near its surface.

::: example ex:bnd-sphere (A charge near a small sphere)
A metal sphere of radius $a = \qty{2.0}{cm}$ is near a charge $q = \qty{1.0}{nC}$, with $d = \qty{5.0}{cm}$ between the charge and the centre. Find the force on the charge if the sphere is grounded, if it is insulated and neutral, and the charge $Q$ that the sphere would need for zero force.

*Estimate.* A plane at the distance $d - a = \qty{3}{cm}$ would pull with $q^2/(4\pi\varepsilon_0(\qty{6}{cm})^2) = \qty{2.5}{\micro N}$. The sphere is smaller than a plane, so its pull is less, and the neutral sphere pulls less again.

*Solution.* The image is $q' = -qa/d = \qty{-0.40}{nC}$ at $b = a^2/d = \qty{0.80}{cm}$ from the centre, \qty{4.2}{cm} from $q$. Grounded, the force is the pull of $q'$:
$$ F = \frac{\qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-9}{C} \times \qty{0.40e-9}{C}}{(\qty{0.042}{m})^2} = \qty{2.04}{\micro N} . $$
Insulated and neutral, the centre carries $+\qty{0.40}{nC}$ at \qty{5.0}{cm}, which pushes with \qty{1.44}{\micro N}, and the net pull is \qty{0.60}{\micro N}, as @eq:bnd-neutral-force gives. For zero force the centre must carry the charge that pushes with \qty{2.04}{\micro N}, which is \qty{0.567}{nC}. Of that, \qty{0.40}{nC} balances the image, so $Q = \qty{0.167}{nC}$.

*Check.* The force on the induced charge must be the same in size. Each patch of the grounded sphere feels the pull $\sigma^2/2\varepsilon_0$ per area, outward along the normal. With $\sigma$ from @eq:lgd-image-sigma, from \qty{-3.09e-7}{C/m^2} on the near side to \qty{-2.44e-8}{C/m^2} on the far side, the sum over the sphere along the axis gives \qty{2.04}{\micro N} toward $q$. The far law $2q^2a^3/(4\pi\varepsilon_0d^5)$ gives \qty{0.46}{\micro N} for the neutral sphere, 23 percent low at $d = 2.5a$.
:::

The images are more than a trick. Each tells where the induced charge is and how much there is, and the force on a conductor is the force on that charge. Chapter 5 finds the same force from the stress of the field on the surface, and the check above is a first look at it.

::: check chk:bnd-images
1. Why can the images not work for a corner of $120°$?
2. A charge sits at $d = 3a$ from a grounded sphere. What fraction of its field lines end on the sphere?
3. In @ex:bnd-sphere the sphere is insulated and carries $Q = \qty{1.0}{nC}$. Does it attract or repel the charge at $d = \qty{5.0}{cm}$? At what $d$ does the force change sign?
:::
