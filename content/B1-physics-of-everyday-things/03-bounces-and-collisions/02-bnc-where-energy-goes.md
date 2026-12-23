---
title: Where the energy goes
---

A tennis ball dropped in the test of the rules loses more than 40 percent of its energy at one bounce (@sec:bnc-measuring-e). To see where this energy goes, we must look inside the bounce. For some milliseconds the ball is squashed against the floor. In this time the floor pushes on it with a force that rises from zero, reaches a peak of hundreds of times the weight of the ball, and falls back to zero.

## A ball as a spring and a damper

The simplest model of a squashing ball is a mass on a spring with a damper (@fig:bnc-spring-damper). The spring stands for the elastic push of the squashed ball, $kx$, where $x$ is how far the centre of the ball has moved past the point where the ball first touched the floor. The damper stands for the losses inside the rubber, a force $bv$ that opposes the motion and grows with the speed. While the ball touches the floor, its motion obeys
$$ m\ddot{x} = -kx - b\dot{x} , $$ {#eq:bnc-spring-damper}
where $x$ is counted down into the floor. This is the damped oscillator of M2 (@eq:dmp-equation), with $\omega_0 = \sqrt{k/m}$ and $\gamma = b/m$ by @eq:dmp-gamma.

::: figure fig:bnc-spring-damper {fig=b1-03-spring-damper width=1 interactive=bnc-spring-damper}
Left: the model of a bounce, a mass $m$ on a spring $k$ and a damper $b$ side by side, which touch the floor during the contact. Right: the force of the floor on the ball against time for the tennis ball of @ex:bnc-tennis-contact. It jumps to $bv$ at the touch, peaks at $\qty{236}{N}$ and ends at $t_\mathrm{c} = \qty{4.83}{ms}$. The dashed curve has no damper; it is symmetric, and the ball leaves at its speed of arrival. In the moving figure, sliders set the stiffness $k$ and the damping $b$. The squash, the force and $e$ change with them.
:::

::: derivation der:bnc-contact (The contact time and $e$ of the model)
The ball arrives at the speed $v$, so $x = 0$ and $\dot{x} = v$ at $t = 0$. For weak damping, $\gamma < 2\omega_0$, the solution of @eq:bnc-spring-damper that fits these starting values is, by @eq:dmp-underdamped,
$$ x(t) = \frac{v}{\omega_\mathrm{d}}\,\mathrm{e}^{-\gamma t/2}\sin(\omega_\mathrm{d} t) , $$
with $\omega_\mathrm{d}$ from @eq:dmp-omega-d. The ball comes back to $x = 0$ after half a period of the sine, and there it leaves the floor. So the contact time is
$$ t_\mathrm{c} = \frac{\pi}{\omega_\mathrm{d}} . $$ {#eq:bnc-contact-time}
At that moment $\dot{x} = -v\,\mathrm{e}^{-\gamma t_\mathrm{c}/2}$, so the ball leaves at the speed $ev$ with
$$ e = \exp\!\left(-\frac{\pi\gamma}{2\omega_\mathrm{d}}\right) . $$ {#eq:bnc-damper-e}
:::

The **contact time** of a bounce is the time from the first touch of the ball on the floor to the moment it leaves. In this model it is half a period of the oscillation of the ball on its own spring. A stiff ball, with a large $k$, has a short contact; a heavy ball has a long one. The coefficient of restitution depends only on the ratio $\gamma/\omega_\mathrm{d}$, which measures how much the damper takes in one swing. Neither $t_\mathrm{c}$ nor $e$ depends on the speed $v$. This is a property of the linear model, and we shall see that real balls do not follow it exactly.

::: example ex:bnc-tennis-contact (The contact time of a tennis ball)
The rules of tennis test the stiffness of a ball [@itf2024]. A load of $\qty{8.165}{kg}$ squeezes the ball between two flat plates, and it must make the ball shorter by $\qty{0.56}{cm}$ to $\qty{0.74}{cm}$. Take a ball of $m = \qty{57.7}{g}$ that shortens by $\qty{0.65}{cm}$ and has $e = 0.75$. Find the contact time of a bounce in the spring and damper model, the damping rate $\gamma$, and the peak force for a drop from $\qty{254}{cm}$.

*Estimate.* The load weighs about $\qty{80}{N}$, and a stiffness of about $\qty{80}{N} / \qty{0.006}{m} \approx \qty{13}{kN/m}$ gives a period $2\pi\sqrt{m/k} \approx \qty{13}{ms}$, and a contact of half of that, some milliseconds.

*Solution.* The load is $F = \qty{8.165}{kg} \times \const{g} = \qty{80.10}{N}$. Between two plates the ball is squashed at two contacts, one at each plate, and by symmetry each flattens by half of the $\qty{0.65}{cm}$. On a floor there is one contact. So the stiffness of one contact is
$$ k = \frac{F}{\qty{0.00325}{m}} = \qty{24.6}{kN/m} , \qquad \omega_0 = \sqrt{\frac{k}{m}} = \qty{653.6}{rad/s} . $$
By @eq:bnc-damper-e, $\gamma/\omega_\mathrm{d} = -2\ln e/\pi = 0.1831$. Then @eq:dmp-omega-d gives $\omega_0^2 = \omega_\mathrm{d}^2(1 + 0.1831^2/4)$, so $\omega_\mathrm{d} = \qty{650.8}{rad/s}$, and
$$ t_\mathrm{c} = \frac{\pi}{\omega_\mathrm{d}} = \qty{4.83}{ms} , \qquad \gamma = 0.1831\,\omega_\mathrm{d} = \qty{119.2}{s^{-1}} . $$
The ball reaches the floor at $v = \sqrt{2\const{g} \times \qty{2.54}{m}} = \qty{7.06}{m/s}$. A step by step solution of @eq:bnc-spring-damper, as in @fig:bnc-spring-damper, gives a peak force of $\qty{236}{N}$, at a squash of $\qty{9.3}{mm}$.

*Check.* The mean force over the contact is the change of momentum over the time, $m(1 + e)v/t_\mathrm{c} = \qty{148}{N}$, by @eq:mean-contact-force. The peak is larger than the mean, as it must be. Cross measured a contact time of about $\qty{5}{ms}$ for a tennis ball on a hard floor [@cross1999], close to the model. The peak force is about 420 times the weight of the ball.
:::

The model has two faults that show in @fig:bnc-spring-damper. At the touch the force jumps at once to $bv = \qty{48.6}{N}$, because the damper pushes as soon as the ball moves into the floor. Near the end the force becomes negative: the model ball pulls on the floor before it leaves. A real ball does neither. Its force starts at zero, and it leaves the floor when the force falls to zero. The model is a first picture, good for the order of the contact time and for the idea of the lost energy.

## The loop of the squash

Plot the force on the ball against the squash $x$, not against time (@fig:bnc-hysteresis). As the ball squashes, the force follows the upper curve. As it springs back, the force follows a lower curve. The work done on the ball while it squashes is the area under the upper curve. The work that the ball does on the floor while it springs back is the area under the lower curve. The ball gets back less than it gave, and the area inside the loop is the energy lost in one bounce:
$$ \oint F\,\mathrm{d}x = \left(1 - e^2\right)\tfrac12 m v^2 . $$ {#eq:bnc-loop-area}
A loop of this kind, where the way back differs from the way out, is called hysteresis. The same word names the loop of a magnet in E1. In rubber the loop comes from the long molecules of the material. When the ball squashes, the chains slide past each other and pull on their neighbours, and part of the work of the squash becomes the random motion of the molecules: internal energy.

::: figure fig:bnc-hysteresis {fig=b1-03-hysteresis width=0.7}
The force of the floor on the ball against the squash $x$, for the model tennis ball of @ex:bnc-tennis-contact. The upper branch is the squash and the lower branch is the spring back. The shaded area inside the loop is the energy lost, $\qty{0.629}{J}$, which is $1 - e^2 = 0.44$ of the kinetic energy at the touch.
:::

For the tennis ball of @ex:bnc-tennis-contact the kinetic energy at the touch is $\frac12 m v^2 = \qty{1.438}{J}$, and the loop holds $0.4375 \times \qty{1.438}{J} = \qty{0.629}{J}$. Where does it go? Most of it becomes internal energy of the ball, which warms a little. A small part goes into the floor, as internal energy and as vibration. A small part goes into the air as the sound of the bounce. The sound is what the lab of this chapter listens to, but it carries only a tiny part of the energy.

## Contact time and speed

A ball is not a linear spring. When a ball first touches a floor, the contact is a point, and a small force flattens it. As it squashes more, the flat area of contact grows, and each extra millimetre needs more force. Hertz found the law for the contact of two elastic spheres, or of a sphere and a flat [@hertz1882]. The force grows as the squash to the power $3/2$:
$$ F = K\,x^{3/2} , $$ {#eq:bnc-hertz}
where $K$ depends on the radius of the ball and on the stiffness of the two materials.

::: derivation der:bnc-hertz-time (How the contact time depends on the speed)
The ball stops at the largest squash $x_\mathrm{m}$, where all its kinetic energy has become the work of the force:
$$ \tfrac12 m v^2 = \int_0^{x_\mathrm{m}} K x^{3/2}\,\mathrm{d}x = \tfrac25 K x_\mathrm{m}^{5/2} , \qquad x_\mathrm{m} = \left(\frac{5 m v^2}{4K}\right)^{2/5} . $$
So $x_\mathrm{m}$ grows as $v^{4/5}$. The contact time is the time to cover a distance of the order of $x_\mathrm{m}$ at a speed of the order of $v$. The full solution gives $t_\mathrm{c} = 2.94\,x_\mathrm{m}/v$ [@johnson1985], so
$$ t_\mathrm{c} \propto \frac{v^{4/5}}{v} = v^{-1/5} . $$ {#eq:bnc-hertz-time}
:::

A ball with a Hertz contact has a shorter contact at a higher speed, but the change is slow. Ten times the speed gives $10^{-1/5} = 0.631$ times the contact time. A steel ball on a steel block stays in contact for some tens of microseconds [@cross1999]. @fig:bnc-contact-time compares the two models.

::: figure fig:bnc-contact-time {fig=b1-03-contact-time width=0.8}
The contact time against the speed of the bounce, as a fraction of the contact time at $\qty{1}{m/s}$, on logarithmic axes. The linear spring of @eq:bnc-contact-time gives a flat line. The Hertz contact of @eq:bnc-hertz-time gives a line of slope $-1/5$. Both are models, not measurements.
:::

## The cold and the warm squash ball

Now we can answer the question of the chapter. By @eq:bnc-damper-e, the coefficient of restitution of the model depends only on the ratio $\gamma/\omega_\mathrm{d}$, so a value of $e$ gives this ratio at once: $\gamma/\omega_\mathrm{d} = -2\ln e/\pi$. @fig:bnc-damper-e draws the curve and marks the balls of @sec:bnc-measuring-e. A ping-pong ball with $e = 0.941$ has $\gamma/\omega_\mathrm{d} = 0.039$, and a tennis ball with $e = 0.75$ has $0.183$. A squash ball at $\qty{23}{°C}$ at the lowest $e$ of the rules, $0.346$, has $0.676$. The damper of a cold squash ball takes nearly four times as much in one swing as that of a tennis ball. At $\qty{45}{°C}$ the rules ask for $e = 0.500$ to $0.548$, which is $\gamma/\omega_\mathrm{d} = 0.441$ to $0.383$. So warming the ball must cut the ratio by a third or more.

::: figure fig:bnc-damper-e {fig=b1-03-damper-e width=0.8}
The coefficient of restitution of the spring and damper model against the ratio $\gamma/\omega_\mathrm{d}$, from @eq:bnc-damper-e. The marks are a ping-pong ball with $e = 0.941$, a tennis ball with $e = 0.75$ and a squash ball at $\qty{45}{°C}$ with $e$ from $0.500$ to $0.548$. The last mark is a squash ball at $\qty{23}{°C}$ at the lowest $e$ of the rules, $0.346$.
:::

Two things change when a squash ball warms. The first is the air inside it. A squash ball is a hollow shell of rubber, $\qty{40}{mm}$ across [@wsf2021squashball], with air inside. In a closed shell the pressure grows with the absolute temperature, so from $\qty{23}{°C}$ to $\qty{45}{°C}$ it grows by the factor $318.15/296.15 = 1.074$, about 7 percent. The second is the rubber. Lewis and his colleagues dropped and squeezed squash balls at several temperatures, and they found that $e$ grows with the temperature, from about $0.45$ to about $0.65$ over the range they tested [@lewis2011]. They also drilled holes in some balls, so that the air could escape. The air gives about a third of the force of the squash, but little of the lost energy. So the rubber, not the air, sets the bounce.

The losses in rubber come from the sliding of its long molecules past each other, and this sliding depends strongly on the temperature. When rubber is cold, the chains move slowly, and at the rate of a bounce they rub against each other through the whole squash. When it is warm, they move more freely, and less of the work of the squash is lost. Lewis and his colleagues found the same trend with the rate: a faster squeeze, like a colder ball, loses more energy [@lewis2011]. In the model, warming lowers $b$, and with it $\gamma/\omega_\mathrm{d}$.

The energy that the ball loses is also what warms it. Each bounce turns the fraction $1 - e^2$ of the kinetic energy into internal energy, and most of it stays in the rubber.

::: example ex:bnc-squash-warm (How warm does a squash ball get?)
A squash ball of $\qty{24}{g}$ is hit 100 times at $\qty{30}{m/s}$ in a warm-up. Take $e = 0.45$ for each hit and the specific heat capacity of natural rubber, $\qty{1.88}{kJ/(kg K)}$ [@bekkedahl1935]. Find the energy lost in the 100 hits, and the rise in temperature of the ball if all of this energy stays in the ball.

*Estimate.* The kinetic energy is about $\frac12 \times \qty{0.024}{kg} \times (\qty{30}{m/s})^2 \approx \qty{11}{J}$, and most of it is lost at each hit. A hundred hits give some $\qty{900}{J}$. To warm $\qty{24}{g}$ of rubber by $\qty{1}{K}$ takes about $\qty{45}{J}$, so the rise is some tens of kelvin.

*Solution.* By @eq:bnc-loop-area each hit loses
$$ \Delta E = \left(1 - e^2\right)\tfrac12 m v^2 = (1 - 0.2025) \times \tfrac12 \times \qty{0.024}{kg} \times (\qty{30}{m/s})^2 = \qty{8.613}{J} . $$
A hundred hits lose $\qty{861.3}{J}$. With $Q = mc\,\Delta T$,
$$ \Delta T = \frac{\qty{861.3}{J}}{\qty{0.024}{kg} \times \qty{1880}{J/(kg K)}} = \qty{19.1}{K} . $$

*Check.* A ball at $\qty{23}{°C}$ that keeps all of this energy reaches about $\qty{42}{°C}$, close to the warm temperature of the rules. The rubber of a squash ball is a compound, not pure natural rubber, so its specific heat capacity differs a little. A real ball loses heat to the air and the racket between the hits, so it warms less and more slowly. A part of each loss also goes into the racket, the wall and the floor. The value $\qty{19}{K}$ is an upper limit.
:::

So a cold squash ball hardly bounces because its rubber turns most of the work of each squash into internal energy. As the game goes on, this energy warms the rubber, the losses fall, and the ball becomes faster. The ball heats itself by its own losses.

::: check chk:bnc-where-energy-goes
1. In the spring and damper model, what happens to the contact time if the mass of the ball is four times as large and the spring is the same?
2. A ball in the model has $e = 0.50$. What is $\gamma/\omega_\mathrm{d}$?
3. What does the area inside the loop of @fig:bnc-hysteresis measure?
4. By the Hertz law, how does the contact time change when the speed of the bounce doubles?
:::
