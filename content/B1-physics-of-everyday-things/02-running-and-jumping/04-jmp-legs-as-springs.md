---
title: Legs as springs
---

Watch a runner from the side. In the first half of each contact the hip drops and the knee bends; in the second half the hip rises and the leg straightens. A ball that bounces does the same, and so does a mass on a spring. In this section we model the leg as a spring. The model explains the shape of the force curves of @sec:jmp-running, and it lets us measure how stiff a leg is with nothing more than two times, which a phone can record.

## The spring-mass model

::: model mod:jmp-spring-mass (A body on a spring leg)
A runner or a hopper of mass $m$ is a point mass at the centre of mass, on one leg that is a massless linear spring of rest length $L_0$ and stiffness $k$. The model assumes that:

- the leg pushes only along its length, from the foot toward the mass, with the force $k(L_0 - L)$ when its length $L$ is less than $L_0$;
- the foot does not slip, so it stays at one point during the contact;
- the leg touches down at its rest length, at the angle $\theta_0$ from the vertical, and it leaves the ground when it is back at its rest length;
- no energy is lost in the contact, and the muscles do no net work;
- in the flight the leg gives no force, and the mass moves as in @mod:projectile.
:::

This is the **spring-mass model** of Blickhan [@blickhan1989] and of McMahon and Cheng [@mcmahon1990]. A real leg is made of bones, muscles and tendons, and in each contact it loses some energy that the muscles must give back. The model asks only that the leg give the forces of a spring. Blickhan showed that the stiffness and the rest length of the leg, with the velocity at touch-down, fix the whole motion of the model [@blickhan1989].

@fig:jmp-spring-run shows one contact of a runner in the model. The leg lands behind the vertical through the foot, compresses as the body moves over the foot, is shortest when the body is straight above the foot, and stretches again. The body moves on a shallow curve that dips below its height at touch-down.

::: figure fig:jmp-spring-run {fig=b1-02-spring-run width=0.8 interactive=jmp-spring-run}
One contact of a runner in the spring-mass model, computed, not measured: a body of $\qty{70}{kg}$ on a leg of $k = \qty{10}{kN/m}$ and $L_0 = \qty{0.90}{m}$, at $\qty{5}{m/s}$. The leg is drawn at its true length at touch-down, at a quarter, a half and three quarters of the contact, and at take-off. The curve is the path of the centre of mass, with half of the flight before and after the contact; the dashed line is its height at touch-down. The leg lands at $\theta_0 = \qty{30.9}{°}$, and the contact lasts $\qty{0.191}{s}$. In the moving figure, sliders set the stiffness of the leg and the forward speed. The touch-down angle, the contact time and the vertical stiffness change with them, and a panel shows the leg force against the time.
:::

## Hopping in place

The model is easiest for a person who hops on the spot. The leg stays vertical, and the body moves only up and down. Then the model is the mass on a spring of M1, with gravity added and with the spring in contact only part of the time.

::: derivation der:jmp-contact-time (The exact contact time of a hop)
Let $s$ be the shortening of the leg, $L_0 - L$, so $s = 0$ at touch-down. The mass lands with the downward speed $v_\mathrm{l}$. Take down as positive. During the contact Newton's second law is
$$ m \frac{\mathrm{d}^2 s}{\mathrm{d}t^2} = mg - ks . $$
The spring is at rest at $s_\mathrm{e} = mg/k$, the sag of the leg under the weight. About this point the mass oscillates at the angular frequency $\omega = \sqrt{k/m}$ of @eq:oscillator-omega, so
$$ s = s_\mathrm{e} + A \sin(\omega t - \varphi) . $$
At $t = 0$, $s = 0$ and $\mathrm{d}s/\mathrm{d}t = v_\mathrm{l}$. So $A \sin\varphi = s_\mathrm{e}$ and $A\omega\cos\varphi = v_\mathrm{l}$, which give
$$ A = \sqrt{s_\mathrm{e}^2 + (v_\mathrm{l}/\omega)^2} . $$
The force $ks$ is largest at the lowest point, $F_\mathrm{max} = k(s_\mathrm{e} + A) = mg + kA$. The leg leaves the ground when $s$ is zero again. The sine is back at $-s_\mathrm{e}/A$ when $\omega t - \varphi = \pi + \varphi$, so the contact time is $t_\mathrm{c} = (\pi + 2\varphi)/\omega$. With $\sin\varphi = s_\mathrm{e}/A = mg/(kA) = mg/(F_\mathrm{max} - mg)$,
$$ t_\mathrm{c} = \left( \pi + 2 \arcsin \frac{mg}{F_\mathrm{max} - mg} \right) \sqrt{\frac{m}{k}} . $$ {#eq:jmp-contact-exact}
:::

The contact lasts more than half a period of the spring, because gravity moves the centre of the oscillation below the point of touch-down. The mass spends more than half of each cycle below that point, and the leg is on the ground for all of it. When the peak force is large compared with the weight, the arcsine is small, and
$$ t_\mathrm{c} \approx \pi \sqrt{\frac{m}{k}} , $$ {#eq:jmp-half-period}
the half period of the spring. The condition matters. At $F_\mathrm{max} = 3\,mg$ the arcsine is $\arcsin(1/2) = \pi/6$, and the exact contact time is $4/3 = 1.33$ times the half period. At $5\,mg$ the factor is 1.16, and at $10\,mg$ it is 1.07. For the forces of a hop or a run, 2 to 5 times the weight, the half period is too short by 15 to 30 percent. Blickhan made the same point: the contact time is not fixed by the natural frequency of the spring, but depends on the landing velocity too [@blickhan1989].

::: example ex:jmp-contact-time (The contact time of a hop)
A person of mass $m = \qty{70}{kg}$ hops on a leg of stiffness $k = \qty{20}{kN/m}$ and lands at $v_\mathrm{l} = \qty{1.5}{m/s}$. Find the half period, the peak force and the exact contact time.

The angular frequency is $\omega = \sqrt{\qty{20000}{N/m}/\qty{70}{kg}} = \qty{16.90}{rad/s}$, so the half period is $\pi/\omega = \qty{0.186}{s}$. The sag is $s_\mathrm{e} = mg/k = \qty{0.03434}{m}$, and $v_\mathrm{l}/\omega = \qty{0.08874}{m}$, so
$$ A = \sqrt{(\qty{0.03434}{m})^2 + (\qty{0.08874}{m})^2} = \qty{0.0952}{m} . $$
The peak force is $k(s_\mathrm{e} + A) = \qty{20000}{N/m} \times \qty{0.1295}{m} = \qty{2590}{N}$, or $3.77\,mg$. By @eq:jmp-contact-exact,
$$ t_\mathrm{c} = \left( \pi + 2 \arcsin \frac{1}{2.77} \right) \times \qty{0.0592}{s} = \qty{0.230}{s} , $$
1.24 times the half period. The hop leaves the ground at $\qty{1.5}{m/s}$, so it flies for $2v_\mathrm{l}/\const{g} = \qty{0.306}{s}$.
:::

@fig:jmp-model-vs-force draws the force of this hop. It is a piece of a sine curve, but not a half sine that starts and ends at zero: it is the weight plus a sine of amplitude $kA$, cut where the force reaches zero. Next to it is a half sine with the same contact time and the same impulse. The two curves differ by less than 3 percent at the peak.

::: figure fig:jmp-model-vs-force {fig=b1-02-model-vs-force width=0.9}
The ground force per weight in the hop of @ex:jmp-contact-time, a model. The solid curve is the exact spring with gravity. The dashed curve is a half sine with the same contact time, $\qty{0.230}{s}$, and the same impulse. Their peaks are $3.77\,W$ and $3.66\,W$. The dotted line marks the half period of the spring, $\qty{0.186}{s}$, which is shorter than the contact. The dashed level line is the weight.
:::

## Stiffness from two times

A force plate measures the force. Most people do not have one, but a phone or a video can measure the contact time and the flight time. Morin and his colleagues showed how to get the peak force and the stiffness from these two times [@morin2005]. They model the force in the contact as a half sine,
$$ F_\mathrm{N}(t) = F_\mathrm{max} \sin \frac{\pi t}{t_\mathrm{c}} , \qquad 0 \le t \le t_\mathrm{c} , $$
and use the balance of a step of @sec:jmp-running.

::: derivation der:jmp-sine-force (The peak force and the drop from two times)
The impulse of the half sine over the contact is $F_\mathrm{max} \int_0^{t_\mathrm{c}} \sin(\pi t/t_\mathrm{c})\,\mathrm{d}t = 2F_\mathrm{max} t_\mathrm{c}/\pi$. In a steady run or a steady series of hops it equals $mg(t_\mathrm{c} + t_\mathrm{a})$, as in @der:jmp-step-force. So
$$ F_\mathrm{max} = \frac{\pi}{2}\, mg \left( 1 + \frac{t_\mathrm{a}}{t_\mathrm{c}} \right) . $$ {#eq:jmp-fmax}
For the drop, take the vertical acceleration $F_\mathrm{N}/m - g$ in the contact. The force is symmetric about the middle of the contact, and the body lands and leaves at the same speed. So the vertical velocity is zero at $t = t_\mathrm{c}/2$, where the centre of mass is lowest. Integrate from there:
$$ v_y(t) = -\frac{F_\mathrm{max} t_\mathrm{c}}{\pi m} \cos\frac{\pi t}{t_\mathrm{c}} - g \left( t - \frac{t_\mathrm{c}}{2} \right) . $$
Integrate once more from $t_\mathrm{c}/2$ to $t_\mathrm{c}$ to find the rise of the centre of mass from its lowest point to take-off. The cosine gives $F_\mathrm{max} t_\mathrm{c}^2/(\pi^2 m)$, and gravity gives $-g (t_\mathrm{c}/2)^2/2$. Take-off is at the height of touch-down, so this rise is also the drop $\Delta y$:
$$ \Delta y = \frac{F_\mathrm{max}\, t_\mathrm{c}^2}{m \pi^2} - \frac{\const{g}\, t_\mathrm{c}^2}{8} . $$ {#eq:jmp-drop}
:::

The vertical stiffness is the peak force over the drop, $k_\mathrm{vert} = F_\mathrm{max}/\Delta y$. In a vertical hop the leg stays vertical, its shortening is the drop, and $k_\mathrm{vert}$ is the spring constant of the leg. The method needs a steady motion with a symmetric contact, and a force that is close to a half sine. @fig:jmp-model-vs-force shows that the second condition holds to a few percent for a spring leg. In runs from $\qty{3.33}{m/s}$ to the top speed, the values of the method were 0.67 to 6.93 percent lower than those of a force platform [@morin2005].

::: example ex:jmp-hop-stiffness (The stiffness of a hopper)
A person of $\qty{70}{kg}$ hops on the spot. A video shows a contact time of $\qty{0.20}{s}$ and a flight time of $\qty{0.40}{s}$. Find the peak force, the drop and the stiffness of the leg.

By @eq:jmp-fmax, $F_\mathrm{max} = (\pi/2) \times (1 + 2) \times mg = 4.712\,mg$. By @eq:jmp-drop,
$$ \Delta y = \frac{4.712\,\const{g} \times (\qty{0.20}{s})^2}{\pi^2} - \frac{\const{g} \times (\qty{0.20}{s})^2}{8} = \qty{0.18734}{m} - \qty{0.04905}{m} = \qty{0.13829}{m} . $$
Then $k_\mathrm{vert}/m = 4.712\,\const{g}/\qty{0.13829}{m} = \qty{334}{s^{-2}}$, and for $\qty{70}{kg}$, $k_\mathrm{vert} = \qty{23.4}{kN/m}$.

As a check, a spring of this stiffness has the half period $\pi/\sqrt{\qty{334}{s^{-2}}} = \qty{0.172}{s}$. With the peak force $4.712\,mg$, @eq:jmp-contact-exact gives $\qty{0.202}{s}$, within 1 percent of the measured $\qty{0.20}{s}$.
:::

## Running: the leg sweeps an angle

In running the leg does not stay vertical. It lands at the angle $\theta_0$ behind the foot and leaves at $\theta_0$ in front, as in @fig:jmp-spring-run. The hip at the top of the leg moves forward by the contact length $L_\mathrm{c} = v t_\mathrm{c}$ while the foot stays still. When the hip is over the foot, the leg would be shorter than $L_0$ even if the hip had not dropped: by $L_0 - \sqrt{L_0^2 - (L_\mathrm{c}/2)^2}$. The hip has also dropped by $\Delta y$. So the leg shortens by
$$ \Delta L = L_0 - \sqrt{L_0^2 - \left(\frac{v t_\mathrm{c}}{2}\right)^2} + \Delta y . $$ {#eq:jmp-leg-shortening}
This holds for a symmetric contact, with the foot fixed and the leg at its rest length at touch-down. The **leg stiffness** is the peak force over the shortening of the leg,
$$ k_\mathrm{leg} = \frac{F_\mathrm{max}}{\Delta L} . $$ {#eq:jmp-leg-stiffness}
It is the $k$ of @mod:jmp-spring-mass. Because the leg sweeps an angle, $\Delta L$ is larger than $\Delta y$, and $k_\mathrm{leg}$ is smaller than $k_\mathrm{vert}$. So the vertical stiffness is not a property of the leg: it also depends on how far the leg sweeps.

::: example ex:jmp-run-stiffness (The two stiffnesses of a runner)
A runner of mass $m = \qty{70}{kg}$ with legs of $L_0 = \qty{0.90}{m}$ runs at $\qty{5.0}{m/s}$. A video gives a contact time of $\qty{0.20}{s}$ and an aerial time of $\qty{0.12}{s}$. Find $k_\mathrm{vert}$ and $k_\mathrm{leg}$.

By @eq:jmp-fmax, $F_\mathrm{max} = (\pi/2) \times (1 + 0.60) \times mg = 2.513\,mg = \qty{1726}{N}$. By @eq:jmp-drop,
$$ \Delta y = \frac{\qty{1726}{N} \times (\qty{0.20}{s})^2}{\qty{70}{kg} \times \pi^2} - \frac{\const{g} \times (\qty{0.20}{s})^2}{8} = \qty{0.09993}{m} - \qty{0.04905}{m} = \qty{0.05088}{m} , $$
so $k_\mathrm{vert} = \qty{1726}{N}/\qty{0.05088}{m} = \qty{33.9}{kN/m}$. Half of the contact length is $\qty{5.0}{m/s} \times \qty{0.10}{s} = \qty{0.50}{m}$. By @eq:jmp-leg-shortening,
$$ \Delta L = \qty{0.90}{m} - \sqrt{(\qty{0.90}{m})^2 - (\qty{0.50}{m})^2} + \qty{0.05088}{m} = \qty{0.15167}{m} + \qty{0.05088}{m} = \qty{0.20255}{m} , $$
so $k_\mathrm{leg} = \qty{1726}{N}/\qty{0.20255}{m} = \qty{8.52}{kN/m}$. The vertical stiffness is four times the leg stiffness. Most of the shortening of the leg comes from its sweep, not from the drop of the hip.
:::

@fig:jmp-stiffness-speed shows the two stiffnesses of the model runner of @fig:jmp-spring-run at speeds from 2 to $\qty{7}{m/s}$. The leg is the same spring at every speed, $k = \qty{10}{kN/m}$, so $k_\mathrm{leg}$ stays at $\qty{10}{kN/m}$. The vertical stiffness grows from $\qty{15.6}{kN/m}$ to $\qty{57.4}{kN/m}$. At a higher speed the body moves farther during the contact, the leg sweeps a larger angle, and the hip drops less for the same spring. The contact time falls from $\qty{0.330}{s}$ to $\qty{0.149}{s}$.

::: figure fig:jmp-stiffness-speed {fig=b1-02-stiffness-speed width=0.9}
The vertical stiffness $k_\mathrm{vert}$ and the leg stiffness $k_\mathrm{leg}$ (top) and the contact time (bottom) of the spring-mass runner of @fig:jmp-spring-run against the forward speed at touch-down; a model, not a measurement. The leg is one spring of $\qty{10}{kN/m}$ and the runner lands at the same downward speed, $\qty{0.535}{m/s}$, at every forward speed. The vertical stiffness grows with the speed because the leg sweeps a larger angle.
:::

McMahon and Cheng wrote the model in numbers without units, so that it holds for animals of any size [@mcmahon1990]. Two of their numbers are the leg stiffness $K_\mathrm{leg} = kL_0/(mg)$ and the landing speed $V = v_\mathrm{l}/\sqrt{\const{g} L_0}$. With one fixed pair, $K_\mathrm{leg} = 15$ and $V = 0.18$, their model agreed with measurements on human runners, and its vertical stiffness grew with the forward speed, as in @fig:jmp-stiffness-speed [@mcmahon1990]. Our runner has $V = 0.18$ and $K_\mathrm{leg} = 13.1$, close to their pair.

The two times of a video give the stiffness of the model runner well. For the run of @fig:jmp-spring-run the computed times are $t_\mathrm{c} = \qty{0.191}{s}$ and $t_\mathrm{a} = \qty{0.109}{s}$. From them @eq:jmp-fmax gives $2.47\,mg$, against the true peak of $2.52\,mg$. The vertical stiffness comes out at $\qty{37.8}{kN/m}$, against $\qty{38.1}{kN/m}$, and the leg stiffness at $\qty{9.3}{kN/m}$, against $\qty{10.0}{kN/m}$. The leg stiffness is 7 percent low. The method takes the contact length as $v t_\mathrm{c}$, but the body slows a little in the first half of the contact.

::: check chk:jmp-springs
1. A child of $\qty{30}{kg}$ hops on a leg of $\qty{10}{kN/m}$. What is the half period of the spring? Is the contact time longer or shorter than this?
2. By @eq:jmp-contact-exact, what is the contact time when $F_\mathrm{max} = 2\,mg$? What motion is this?
3. A hopper keeps the same contact time but doubles the flight time. By @eq:jmp-fmax, does the peak force double?
4. Two runners at the same speed have the same peak force, contact time and drop of the hip. One has longer legs. By @eq:jmp-leg-shortening, which has the larger leg stiffness?
:::
