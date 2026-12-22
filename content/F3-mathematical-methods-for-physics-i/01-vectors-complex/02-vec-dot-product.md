---
title: The dot product
---

Pull a sledge with a rope over level snow. Only the part of the pull along the path moves the sledge forward; the part that lifts the front of the sledge does no work on it. A force $\mathbf{F}$ that makes the angle $\theta$ with a straight displacement $\mathbf{d}$ does the work
$$ W = Fd\cos\theta . $$ {#eq:vec-work}
The factor $F\cos\theta$ is the component of the force along the path (@fig:vec-work). The work is a number with no direction, and it depends on the angle between two vectors. The rule that makes a number from two vectors in this way is the dot product.

::: figure fig:vec-work {fig=f3-01-work width=0.9}
A pull $\mathbf{F}$ on a sledge at the angle $\theta$ to the displacement $\mathbf{d}$. The shaded arrow is the component $F\cos\theta$ along the path, the only part of the pull that does work. The part $F\sin\theta$ at a right angle to the path does none.
:::

## The definition

The dot product of the vectors $\mathbf{a}$ and $\mathbf{b}$ is the number
$$ \mathbf{a} \cdot \mathbf{b} = ab\cos\theta , $$ {#eq:vec-dot}
where $\theta$ is the angle between the two arrows when their tails are at one point, from $0^\circ$ to $180^\circ$. Read it as the length of $\mathbf{a}$ times the component of $\mathbf{b}$ along $\mathbf{a}$, or the other way round. The work of a constant force on a straight path is then $W = \mathbf{F} \cdot \mathbf{d}$.

The sign of the dot product tells you the kind of angle (@fig:vec-dot-angles). It is positive for an angle less than $90^\circ$, zero for a right angle and negative for an angle more than $90^\circ$. When a ball goes round on a string, the tension does no work on it, because the string pulls at a right angle to the motion. The normal force on a car on a level road does no work for the same reason. A force with a component against the motion, as friction, does negative work and takes energy out.

::: figure fig:vec-dot-angles {fig=f3-01-dot-angles width=1 interactive=dot-turn}
The dot product of two vectors of length 2 and 1.5 for the angles $0^\circ$, $60^\circ$, $90^\circ$ and $120^\circ$. The shaded segment is the component of $\mathbf{b}$ along $\mathbf{a}$, which is negative at $120^\circ$. Below, the value $\mathbf{a} \cdot \mathbf{b} = 3\cos\theta$ against the angle.
:::

Three facts follow from @eq:vec-dot. The order does not matter: $\mathbf{a} \cdot \mathbf{b} = \mathbf{b} \cdot \mathbf{a}$. A vector with itself gives the square of its length: $\mathbf{a} \cdot \mathbf{a} = a^2$. Two vectors that are not zero are at a right angle exactly when $\mathbf{a} \cdot \mathbf{b} = 0$. The dot product also spreads over a sum, $\mathbf{a} \cdot (\mathbf{b} + \mathbf{c}) = \mathbf{a} \cdot \mathbf{b} + \mathbf{a} \cdot \mathbf{c}$, because the component of a sum along $\mathbf{a}$ is the sum of the components. For forces this says that the work of the total force is the sum of the works of the single forces.

## The dot product from components

The unit vectors of the axes have the length 1 and are at right angles to each other. So $\hat{\mathbf{x}} \cdot \hat{\mathbf{x}} = 1$ and $\hat{\mathbf{x}} \cdot \hat{\mathbf{y}} = 0$, and the same for the other pairs. Spread the product of $\mathbf{a} = a_x\hat{\mathbf{x}} + a_y\hat{\mathbf{y}} + a_z\hat{\mathbf{z}}$ and $\mathbf{b}$ over the nine pairs of terms. Only the three pairs of equal unit vectors are left:
$$ \mathbf{a} \cdot \mathbf{b} = a_x b_x + a_y b_y + a_z b_z . $$ {#eq:vec-dot-components}
This form needs no angle, and @eq:vec-dot needs no axes. Together they give the angle between two vectors from their components:
$$ \cos\theta = \frac{\mathbf{a} \cdot \mathbf{b}}{ab} = \frac{a_x b_x + a_y b_y + a_z b_z}{\sqrt{a_x^2 + a_y^2 + a_z^2}\,\sqrt{b_x^2 + b_y^2 + b_z^2}} . $$ {#eq:vec-angle}
In the plane, put $a_z = b_z = 0$. A full proof that the two forms agree, from the law of cosines, is in math3:S23, Chapter 3. Check them on $\mathbf{a} = (1, 0)$ and $\mathbf{b} = (\cos\theta, \sin\theta)$: @eq:vec-dot-components gives $\cos\theta$, the same as @eq:vec-dot.

::: example ex:vec-work-sledge (The work of a pull at an angle)
You pull a sledge \qty{10}{m} over level snow with a rope at $30^\circ$ above the snow. The force in the rope is \qty{50}{N}. Find the work that the rope does.

*Estimate.* The rope is not far from the path, so the work is a little less than $(\qty{50}{N})(\qty{10}{m}) = \qty{500}{J}$.

*With the angle.* By @eq:vec-work, $W = (\qty{50}{N})(\qty{10}{m})\cos 30^\circ = (\qty{500}{J})(0.866) = \qty{433}{J}$.

*With components.* Take $x$ along the path and $y$ up. Then $\mathbf{F} = (43.3,\ 25.0)\ \mathrm{N}$ and $\mathbf{d} = (10,\ 0)\ \mathrm{m}$, and @eq:vec-dot-components gives $W = (\qty{43.3}{N})(\qty{10}{m}) + (\qty{25.0}{N})(\qty{0}{m}) = \qty{433}{J}$.

*Check.* The answer is less than \qty{500}{J}, as the estimate said. The unit is the newton metre, \unit{N m}, which is the joule. The vertical part of the pull, \qty{25.0}{N}, does no work. But it takes \qty{25.0}{N} of the weight of the sledge off the snow, and so it lowers the friction.
:::

## Components along any line

The component of a vector along any direction comes from the dot product with a unit vector $\hat{\mathbf{u}}$ in that direction:
$$ a_u = \mathbf{a} \cdot \hat{\mathbf{u}} = a\cos\theta . $$ {#eq:vec-projection}
The components $a_x = \mathbf{a} \cdot \hat{\mathbf{x}}$ and $a_y = \mathbf{a} \cdot \hat{\mathbf{y}}$ are two cases. To make a unit vector from any vector $\mathbf{b}$, divide it by its length: $\hat{\mathbf{u}} = \mathbf{b}/b$. The vector part of $\mathbf{a}$ along $\hat{\mathbf{u}}$ is $(\mathbf{a} \cdot \hat{\mathbf{u}})\hat{\mathbf{u}}$, and the rest, $\mathbf{a} - (\mathbf{a} \cdot \hat{\mathbf{u}})\hat{\mathbf{u}}$, is at a right angle to $\hat{\mathbf{u}}$. In this way you can split a force into a part along a slope and a part into it, for a slope in any direction.

::: example ex:vec-methane (The angle between two bonds of methane)
A methane molecule, $\mathrm{CH_4}$, fits into a cube (@fig:vec-methane). Its carbon atom is at the centre, and its four hydrogen atoms are at four corners, no two of them on one edge. Find the angle between two C-H bonds.

*Vectors.* Put the centre of the cube at the origin and its corners at $(\pm 1, \pm 1, \pm 1)$, in units of half the edge. Two of the bonds are $\mathbf{b}_1 = (1, 1, 1)$ and $\mathbf{b}_2 = (1, -1, -1)$.

*Angle.* By @eq:vec-dot-components, $\mathbf{b}_1 \cdot \mathbf{b}_2 = 1 - 1 - 1 = -1$, and each bond has the length $\sqrt{3}$. By @eq:vec-angle,
$$ \cos\theta = \frac{-1}{\sqrt{3}\sqrt{3}} = -\frac13 , \qquad \theta = 109.47^\circ . $$

*Check.* The angle is more than $90^\circ$, as the negative dot product says. Each pair of the four bonds gives $-1$ in the same way, so all six angles are equal. The four bonds point to the corners of a regular tetrahedron. The measured angle in methane is $109.5^\circ$. The size of the cube does not enter: a larger cube has the same angles.
:::

::: figure fig:vec-methane {fig=f3-01-methane width=0.65}
The methane molecule in a cube. The carbon atom is at the centre. The hydrogen atoms are at four corners of the cube, and a diagonal of a face joins each pair of them. The angle between two bonds is $109.47^\circ$.
:::

## The phone as a vector meter

The accelerometer of a phone measures a vector. It gives three components along three axes fixed in the phone: $x$ to the right of the screen, $y$ up the screen and $z$ out of the screen (@fig:vec-phone-axes). A phone at rest does not read zero. It reads the vector $-\mathbf{g}$ in its own axes. This is the push of the table on the phone, per unit mass; it points up and has the size $g$. Phyphox calls this the acceleration with $g$. Lay the phone flat on a table, screen up, and it reads about $(0,\ 0,\ g)$, with $g = \const{g}$.

::: figure fig:vec-phone-axes {fig=f3-01-phone-axes width=0.9}
The axes of the accelerometer of a phone: $x$ to the right of the screen, $y$ up the screen and $z$ out of the screen. (a) Flat on a table, the phone reads $(0, 0, g)$. (b) Leaning back at the angle $\theta$ from the vertical, it reads $(0,\ g\cos\theta,\ g\sin\theta)$. The dot product of the two readings gives the angle between the two positions.
:::

Tilt the phone, and the reading turns in the axes of the phone. Its length stays $g$, because the vector $\mathbf{g}$ in the room does not change. The angle between two positions of the phone is the angle between the two readings, and @eq:vec-angle gives it from the six components. @sec:vec-phone-vector-lab uses this to test the accelerometer. The length of the reading must be the same in each position, and the angle from the dot product must agree with a protractor.

::: check chk:vec-dot-product
1. Find $\mathbf{a} \cdot \mathbf{b}$ and the angle between $\mathbf{a} = (2,\ 1,\ -2)$ and $\mathbf{b} = (1,\ 2,\ 2)$.
2. A crate slides \qty{4.0}{m} down a slope. Its weight is \qty{200}{N}, and the slope makes $20^\circ$ with the floor. Find the work done by the weight, with the dot product.
3. A phone reads $(0.0,\ 6.94,\ 6.94)\ \mathrm{m/s^2}$ at rest. Find the length of the reading and the angle between the screen and the vertical.
:::
