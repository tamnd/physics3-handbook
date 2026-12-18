---
title: The second law
---

We can now measure a force with a spring and a mass with a ratio of accelerations. The experiments of @sec:force-and-mass give one more result. Pull carts of different masses with different forces. The acceleration of each cart has the direction of the net force on it, and its size is in proportion to the force and in inverse proportion to the mass. This result is the second law.

## The law

::: law law:newton-second (Newton's second law) {evidence=lab:cart-second-law,lab:sprinter-splits}
In an inertial frame of reference, the net force on a body is equal to its mass times its acceleration:
$$ \mathbf{F}_\text{net} = m\mathbf{a}. $$ {#eq:second-law}
:::

The statement above is **Newton's second law**. It is a vector equation, so it holds for each component: $F_{\text{net},x} = ma_x$, $F_{\text{net},y} = ma_y$ and $F_{\text{net},z} = ma_z$. The acceleration has the direction of the net force, not the direction of the velocity. A ball thrown up has a velocity up and a net force down, and its speed falls.

::: lean law:newton-second
Lean states the second law as a definition: a body of mass $m$ obeys it under a net force $\mathbf{F}_\text{net}(t)$ when $\mathbf{F}_\text{net}(t) = m\mathbf{a}(t)$ at each time. Here $\mathbf{a}$ is the derivative of the velocity, and $\mathbf{v}$ is the derivative of the position. A law is not a theorem, so Lean has nothing to prove here. It uses this statement as the assumption of the first law and of @prop:zero-force-motion. Experiments, such as @lab:cart-second-law, test whether nature obeys the law.
:::

The law fixes the unit of force from the units of mass, length and time.

::: definition def:newton-unit (The newton)
The **newton** (N) is the net force that gives a body of mass \qty{1}{kg} an acceleration of \qty{1}{m/s^2}:
$$ \qty{1}{N} = \qty{1}{kg}\,\text{m/s}^2. $$
:::

An apple of \qty{100}{g} has a weight of about \qty{1}{N}. A person of \qty{70}{kg} has a weight of about \qty{690}{N}. A car engine gives a car a forward push of a few thousand newtons.

In the 1687 text, Newton stated the law for the "change of motion", which we now call the change of momentum $\mathbf{p} = m\mathbf{v}$ [@newton1999, Law 2]. For a body whose mass does not change, $\mathrm{d}\mathbf{p}/\mathrm{d}t = m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = m\mathbf{a}$, and the two forms agree. Chapter 5 uses the form with momentum for systems whose mass changes, such as a rocket.

## Weight

All bodies near the ground fall with the same acceleration $\mathbf{g}$ when the air is not important (Chapter 1 of this volume). The second law then says that the net force on a falling body is $m\mathbf{g}$. In free fall the only force is the pull of the Earth, so the pull of the Earth on a body of mass $m$ is
$$ \mathbf{F}_g = m\mathbf{g}. $$ {#eq:weight}
This force is the weight of the body. It acts on the body whether the body falls, rests on a table or hangs from a string. In this chapter $g = \const[3]{g_n}$, and Chapter 11 shows how $g$ changes over the Earth.

## Two worked examples

Each force problem starts with a free-body diagram: one body, drawn as a dot or a box, with an arrow for each force that another body exerts on it. Section 3.5 gives the method in five steps. The two examples below use it in its short form.

::: example ex:car-braking (A car that brakes)
A car of mass $m = \qty{1200}{kg}$ brakes on a level road from $v_0 = \qty{20}{m/s}$ to rest in $\Delta x = \qty{40}{m}$, with a constant deceleration. Find the net force on the car.

The free-body diagram is in @fig:car-braking-fbd. Take $x$ in the direction of motion and $y$ up. The forces on the car are its weight $\mathbf{F}_g$ (from the Earth), the normal force $\mathbf{F}_N$ of the road (up), and the friction $\mathbf{F}_f$ of the road on the tyres (back). The air drag is small at these speeds and we neglect it.

From the motion with a constant acceleration (Chapter 1), $v^2 = v_0^2 + 2a_x\Delta x$, so
$$ a_x = \frac{v^2 - v_0^2}{2\Delta x} = \frac{0 - (\qty{20}{m/s})^2}{2 \times \qty{40}{m}}. $$
So $a_x = \qty{-5.0}{m/s^2}$. The $x$ component of the second law gives $-F_f = ma_x$, so $F_f = \qty{1200}{kg} \times \qty{5.0}{m/s^2} = \qty{6.0}{kN}$. The $y$ component gives $F_N - mg = 0$, so $F_N = mg = \qty{11.8}{kN}$ with $g = \const[3]{g_n}$. The car stops after $t = v_0/|a_x| = \qty{4.0}{s}$.

Check: the friction is half the weight. A good tyre on dry asphalt can give a friction of about 0.8 times the weight (Chapter 4), so this braking is firm but not an emergency stop.
:::

::: figure fig:car-braking-fbd {fig=m1-03-car-braking-fbd width=1 alt="Left: a car on a road moves to the right with velocity arrow v and acceleration arrow a to the left. Right: a dot for the car with three force arrows: the weight down, the normal force of the road up with the same length, and the friction of the road to the left."}
A car that brakes. (a) The car moves to the right and its acceleration points to the left. (b) Its free-body diagram: the weight $\mathbf{F}_g$ = \qty{11.8}{kN}, the normal force $\mathbf{F}_N$ = \qty{11.8}{kN} and the friction $\mathbf{F}_f$ = \qty{6.0}{kN}. The net force is the friction, and it points along $\mathbf{a}$, not along $\mathbf{v}$.
:::

::: example ex:lift-scale (A scale in a lift)
A person of mass \qty{60}{kg} stands on a bathroom scale in a lift. The lift starts to go up with an acceleration of \qty{1.5}{m/s^2}. What does the scale read?

A bathroom scale measures the force with which it pushes up on the feet, the normal force $\mathbf{F}_N$. It shows this force divided by \const[3]{g_n}, as a mass in kilograms. The free-body diagram of the person is in @fig:lift-scale-fbd. Take $y$ up. The $y$ component of the second law is
$$ F_N - mg = ma_y, \qquad F_N = m(g + a_y). $$
With $a_y = \qty{1.5}{m/s^2}$, $F_N = \qty{60}{kg} \times (\const[3]{g_n} + \qty{1.5}{m/s^2}) = \qty{679}{N}$. The scale reads $\qty{679}{N}/\const[3]{g_n} = \qty{69.2}{kg}$, which is 15 percent more than at rest. When the lift slows down at the top, $a_y$ is negative and the scale reads less than \qty{60}{kg}. In a lift that falls freely, $a_y = -g$ and the scale reads zero. At school you met this result as a rule (S14); here it follows from the diagram.
:::

::: figure fig:lift-scale-fbd {fig=m1-03-lift-scale-fbd width=0.8 alt="Left: a person on a scale in a lift, with an acceleration arrow up. Right: the free-body diagram of the person: the weight of 589 newtons down and a longer normal force of 679 newtons up."}
A scale in a lift that speeds up going up. (a) The person, the scale and the lift. (b) The free-body diagram of the person: the weight $\mathbf{F}_g$ = \qty{589}{N} down and the normal force $\mathbf{F}_N$ = \qty{679}{N} up. The difference, \qty{90}{N}, gives the acceleration of \qty{1.5}{m/s^2}.
:::

## The law as a differential equation

The acceleration is the second derivative of the position. For a body that moves along the $x$ axis, the second law is
$$ m\frac{\mathrm{d}^2x}{\mathrm{d}t^2} = F(t, x, v), \qquad v = \frac{\mathrm{d}x}{\mathrm{d}t}, $$ {#eq:equation-of-motion}
where $F$ is the net force. The force may depend on the time (a push that dies away), on the position (a spring) and on the velocity (the drag of the air). @eq:equation-of-motion is a differential equation of the second order for $x(t)$, the equation of motion. Its solution needs two more numbers: the position $x_0$ and the velocity $v_0$ at one time $t_0$. For the forces of this volume, one pair $(x_0, v_0)$ gives one and only one motion (math3:N1, Chapter 17). This is the sense in which Newton's mechanics predicts: know the forces and the state now, and you know the motion at all later times. Section 3.6 solves the equation for each kind of force. @fig:initial-state shows three motions under the same force, the weight of a ball, from the same $x_0$. Only $v_0$ differs, and the three motions are different.

::: figure fig:initial-state {fig=m1-03-initial-state width=0.9}
The height $x$ of a ball against the time for three throws up from $x_0 = \qty{1.5}{m}$, with $v_0 = 0$, 4 and \qty{8}{m/s}, and $g = \const[3]{g_n}$. The dashed lines are the tangents at $t = 0$: their slopes are the three values of $v_0$. The balls reach the ground after \qty{0.55}{s}, \qty{1.09}{s} and \qty{1.80}{s}. The fastest one rises to \qty{4.76}{m}.
:::

The simplest case is no net force at all. Here the second law gives back the motion of the first law.

::: proposition prop:zero-force-motion (Zero net force gives straight-line motion)
If $\mathbf{F}_\text{net} = \mathbf{0}$ at all times, then $\mathbf{r}(t) = \mathbf{r}_0 + \mathbf{v}_0 t$, where $\mathbf{r}_0$ and $\mathbf{v}_0$ are the position and the velocity at $t = 0$.
:::

::: proof
From @eq:second-law, $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = \mathbf{0}$ with $m > 0$, so each component of $\mathbf{v}$ has a zero derivative and is constant: $\mathbf{v}(t) = \mathbf{v}_0$. Then each component of $\mathbf{r}$ has the constant derivative $\mathbf{v}_0$, and the mean value theorem gives $\mathbf{r}(t) - \mathbf{r}_0 = \mathbf{v}_0 t$.
:::

::: lean prop:zero-force-motion
Lean proves this proposition for a body of mass $m > 0$ that obeys the second law with a net force that is zero at all times. The proof follows the one above: the acceleration is zero, so the velocity is constant, and then $\mathbf{r}(t) = \mathbf{r}_0 + \mathbf{v}_0 t$. Lean does not split the vectors into components. It uses the theorem of Mathlib that a function with a zero derivative is constant, a form of the mean value theorem. On a line, Lean also shows that such a motion is a free particle of Physlib (ClassicalMechanics.FreeParticle), which obeys the second law of Physlib with no force.
:::

The proposition does not make the first law a special case of the second. The second law holds only in inertial frames, and the first law is what tells us which frames these are.

## How we know that the law holds

The test of the law is a set of measurements of $a$ against $F$ for one mass, and of $a$ against $m$ for one force. @lab:cart-second-law is such a test: a hanging mass pulls a cart through a string, and a phone on the cart records its acceleration. A plot of $a$ against the pulling force is a straight line, and its slope is $1/m$ for the total mass that moves. The lab reaches about 2 percent with a toy cart and a phone, as @fig:cart-a-vs-force shows. Air tracks in teaching labs reach 1 percent. The motion of the planets and of spacecraft tests the law, with the law of gravitation, to many more digits (Chapters 11 and 12).

## Where the law fails

The law fails in two places, and both are outside this volume.

- **Speeds near the speed of light.** The momentum of a body is $\gamma m\mathbf{v}$ with $\gamma = 1/\sqrt{1 - v^2/c^2}$, and the force is the rate of change of this momentum. At a tenth of the speed of light $\gamma = 1.005$. Then $m\mathbf{a}$ misses the force by 0.5 percent for a force across the motion and by 1.5 percent for a force along it, as @fig:relativity-error shows. For a car at \qty{30}{m/s} the error is about 1 part in $10^{14}$. Shelf R treats fast bodies.
- **Atoms.** An electron in an atom has no path $x(t)$ that we could put into @eq:equation-of-motion. Its motion obeys quantum mechanics (volume Q1). For a large body the spread of the quantum position is tiny, and the mean position follows Newton's law to high precision (volume Q1).

::: figure fig:relativity-error {fig=m1-03-relativity-error width=0.9 alt="Log-log plot of the relative error of F equals m a against the speed as a fraction of the speed of light, from ten to the minus eight to 0.9. Two straight lines rise with slope 2 and bend up near the speed of light. Marks show a car, a satellite in low orbit and the Earth on its orbit."}
The relative error of $\mathbf{F}_\text{net} = m\mathbf{a}$ against the speed $v/c$. For a force across the motion the error is $\gamma - 1$, and for a force along the motion it is $\gamma^3 - 1$. Both grow as $v^2/c^2$ at low speeds. A car at \qty{30}{m/s}, a satellite at \qty{7.7}{km/s} and the Earth on its orbit at \qty{30}{km/s} are far below the error of any measurement in this volume.
:::

Chapter 13 sums up these limits and gives their size for the examples of this volume.

::: check chk:second-law
1. A net force of \qty{12}{N} acts on a \qty{4.0}{kg} body. What is its acceleration? What force gives the same body an acceleration of \qty{0.50}{m/s^2}?
2. A ball is thrown up. At the top of its path, what is its acceleration, and what is the net force on it?
3. In the lift of @ex:lift-scale, the lift moves up at a constant speed. What does the scale read?
:::
