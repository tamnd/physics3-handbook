---
title: Problems
---

Take $G = \const[3]{G}$. Give each answer with the number of significant figures of the data.

## The Moon test and the law of gravitation

::: exercise exr:earth-moon-force {level=1 kind=computation}
The mass of the Earth is \qty{5.97e24}{kg}, the mass of the Moon is \qty{7.35e22}{kg}, and the distance between their centres is \qty{3.84e8}{m}. (a) Find the force of the Earth on the Moon. (b) Find the acceleration of the Moon and the acceleration of the Earth that this force gives. (c) Which body pulls harder on the other?
:::

::: exercise exr:g-on-mars {level=1 kind=computation}
Mars has the mass \qty{6.42e23}{kg} and the mean radius \qty{3.39e6}{m}. (a) Find the field of gravity at its surface. (b) A person can lift a bag of \qty{20}{kg} on the Earth. How large a mass can the same person lift on Mars with the same force?
:::

::: exercise exr:two-people {level=1 kind=estimation}
Estimate the force of gravity between two people who stand \qty{1}{m} apart. Treat each person as a ball. Compare the force with the weight of one person. Why is the model of two balls good enough for an estimate?
:::

::: exercise exr:phobos-moon-test {level=1 kind=computation}
Do the Moon test for Mars. Its moon Phobos moves on a near circle of radius \qty{9376}{km} about the centre of Mars, with the period \qty{7.65}{h}. The radius of Mars is \qty{3390}{km}, and the field at its surface is \qty{3.73}{m/s^2}. (a) Find the centripetal acceleration of Phobos. (b) Find the acceleration that the inverse square law predicts from the field at the surface. (c) By how many percent do they differ?
:::

::: exercise exr:earth-sun-zero {level=2 kind=computation}
The mass of the Sun is 332 946 times the mass of the Earth, and their distance is $\const[3]{au}$. (a) Find the point on the line between them where their fields cancel. (b) Compare its distance from the Earth with the distance of the Moon, \qty{3.84e8}{m}. (c) The Moon is always farther than this point. Why does the Moon still go around the Earth? Give a short answer in words; Chapter 13 treats the question fully.
:::

## The shell theorem and the field inside a body

::: exercise exr:ring-axis {level=2 kind=derivation}
A thin uniform ring has the mass $M$ and the radius $a$. (a) Show that the field at a point on its axis, at the distance $z$ from its centre, points toward the centre with the size
$$ g = \frac{GMz}{(a^2 + z^2)^{3/2}} . $$
(b) Check that the field is zero at the centre and close to $GM/z^2$ far away. (c) At what $z$ is the field largest? (d) Show that the pull of one ring in @der:shell-theorem is this formula, with the radius $a = R\sin\theta$ and the distance $z = r - R\cos\theta$ along the axis.
:::

::: exercise exr:tunnel-chord-speed {level=2 kind=computation}
A straight tunnel joins two cities through a uniform Earth with $R_\oplus = \const{R_E_mean}$ and $g_\text{s} = \qty{9.82}{m/s^2}$. The middle of the tunnel is at the distance $R_\oplus/2$ from the centre. A car rolls through it with no friction, starting from rest. (a) How long is the tunnel? (b) How long does the trip take? (c) What is the largest speed of the car, and where does it have it?
:::

::: exercise exr:density-linear {level=3 kind=derivation}
A planet of radius $R$ has the density $\rho(r) = \rho_0 (1 - r/R)$: largest at the centre and zero at the surface. (a) Find the mass $m(r)$ inside the radius $r$, and the total mass $M$. (b) Find the field $g(r)$ inside the planet. (c) At what $r$ is the field largest, and how large is it there compared with the field at the surface? (d) Compare your result with the field of PREM in @fig:field-inside-earth.
:::

::: exercise exr:water-tunnel {level=3 kind=derivation}
A straight tunnel through the centre of a uniform Earth, with no rotation, is closed at both ends and holds water. The water fills the tunnel from $x = -h$ to $x = h$, where $x$ is the position along the tunnel from the centre, and the space beyond is empty. (a) Why does the water sit in the middle with its two surfaces at the same distance from the centre? (b) Find the pressure of the water at the centre. (c) Find it for a tunnel that is full, $h = R_\oplus$, with the numbers of @exr:tunnel-chord-speed.
:::

## Potential energy and escape

::: exercise exr:asteroid-escape {level=1 kind=computation}
A small asteroid is a ball of radius \qty{5.0}{km} and density \qty{2000}{kg/m^3}. (a) Find its escape speed. (b) On the Earth you can jump up about \qty{0.5}{m}. With what speed do you leave the ground? (c) Could you jump off the asteroid?
:::

::: exercise exr:mgh-first-term {level=2 kind=derivation}
A ball is thrown straight up from the surface of a planet of radius $R$ with the speed $v_0$, with no air. With the potential energy $mg_\text{s}h$ of Chapter 6 it rises to the height $h_0 = v_0^2/(2g_\text{s})$. (a) Use @eq:gravitational-potential-energy to show that it rises to $h = h_0/(1 - h_0/R)$. (b) Show that $h_0$ is the first term of the series of $h$ in $h_0/R$, and find the second term. (c) Up to what speed $v_0$ is $h_0$ correct to 1 percent on the Earth, with $R_\oplus = \const{R_E_mean}$ and $g_\text{s} = \qty{9.82}{m/s^2}$? Compare this speed with the escape speed.
:::

::: exercise exr:potential-inside-ball {level=3 kind=derivation}
(a) Derive @eq:potential-uniform-ball for the potential inside a uniform ball of mass $M$ and radius $R$. (b) A ball is fired up the tunnel through the centre of a uniform Earth from the centre. What speed does it need to leave the Earth for ever? Compare it with the escape speed from the surface, and give the number for the Earth with $GM = \const{GM_E}$ and $R = \const{R_E_mean}$.
:::

## g on the real Earth and the weighing of the Earth

::: exercise exr:plane-weight {level=2 kind=context}
A passenger of \qty{70}{kg} stands on a bathroom scale on the ground, and then on the same scale in a plane that flies level at a constant speed \qty{10}{km} above the ground. Leave out the rotation of the Earth and the curve of the path of the plane. (a) By how many newtons is her weight smaller in the plane? (b) By how many kilograms does the reading of the scale fall? (c) Could she see the change on a bathroom scale that reads to \qty{0.1}{kg}?
:::

::: exercise exr:pendulum-clock {level=2 kind=context}
A pendulum clock keeps exact time at sea level in Hanoi, at the latitude $21.0^\circ$. It is moved to sea level in Oslo, at $59.9^\circ$. (a) Find $g$ at both places from @eq:normal-gravity. (b) Does the clock gain or lose time in Oslo, and how many seconds in one day? (c) By how much must the length of the pendulum change to correct it?
:::

::: exercise exr:mountain-plumb {level=2 kind=estimation}
Take a hill to be a ball of rock of radius \qty{1}{km} and density \qty{2700}{kg/m^3}. A plumb line hangs at the foot of the hill, at the distance \qty{1}{km} from the centre of the ball, on a level with it. Estimate the angle by which the pull of the hill turns the plumb line from the vertical, in seconds of arc. Astronomers of the eighteenth century measured angles of this size against the stars. What would such a measurement give, if the volume and the density of the hill were known?
:::

::: exercise exr:cavendish-wires {level=2 kind=data}
Use the data set `cavendish-1798` of @lab:cavendish. (a) Find the mean and the standard uncertainty of the mean of the first six values, which Cavendish measured with his first wire, and of the last 23. (b) Is the difference of the two means larger than twice its uncertainty? (c) Should you use all 29 values for the result, or only the last 23? Give a reason for each choice.
:::

::: exercise exr:lab-g-result {level=2 kind=data}
A reader in Hanoi, at the latitude $21.0^\circ$ and the height \qty{15}{m}, did @lab:phone-pendulum-g. The fit of $T^2L$ against $L^2$ gave the slope $b = \qty{4.034}{s^2/m}$ with the standard uncertainty \qty{0.004}{s^2/m}. (a) Find $g$ and its standard uncertainty. (b) Compare it with the normal gravity of @eq:normal-gravity at that place. (c) The reader kept the amplitude below $5^\circ$. By how much at most could the amplitude have changed $g$, and in which direction? Is that important next to the uncertainty of (a)?
:::
