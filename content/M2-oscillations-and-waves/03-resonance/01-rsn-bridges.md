---
title: Two bridges
---

Before we look for a cause, we collect what people saw and measured on the two bridges. Each one moved far more than its designers expected. And in each, the motion came at one of its natural frequencies.

## The Millennium Bridge

The London [Millennium Bridge]{.idx} is a footbridge across the Thames, a shallow suspension bridge with three spans of 81, 144 and 108 m and a deck 4 m wide [@dallard2001]. It opened on 10 June 2000. Between 80 000 and 100 000 people crossed it that day, with up to 2000 on the deck at once. The deck swayed from side to side, mostly on the south span, at about 0.8 Hz, and on the central span, at a little under 0.5 Hz and at 1.0 Hz. The engineers estimated by eye a largest sideways acceleration of 200 to 250 milli-g, that is 2.0 to $\qty{2.5}{m/s^2}$. At that level many walkers could not keep a straight line and held on to the rails. No large vertical motion was seen.

The sway did not go on all the time. It built up when many people were on a span and died down when the crowd thinned or stopped walking. On Sunday 11 June fewer people were let on, and the sway came far more rarely. On 12 June the bridge was closed so that the cause could be found.

How far did the deck move? A sway $x = X\cos\omega t$ has the acceleration $-\omega^2X\cos\omega t$, so its largest acceleration is $\omega^2X$. On the south span, at $f = \qty{0.8}{Hz}$, an acceleration of $\qty{2.0}{m/s^2}$ means
$$ X = \frac{a}{(2\pi f)^2} = \frac{\qty{2.0}{m/s^2}}{(2\pi \times \qty{0.8}{Hz})^2} = \qty{8}{cm} . $$
A sway of 8 cm each way is not dangerous for the steel of a bridge. But it is a great deal for a person who tries to walk on it.

The engineers measured the damping of the sideways modes and found 0.6 to 0.8 % of critical damping [@dallard2001]. In the language of Chapter 2, the ratio $b/b_\mathrm{c} = \gamma/2\omega_0$ is about 0.007, so $Q = \omega_0/\gamma \approx 70$. Such a deck, once pushed, sways for about 70 cycles before its energy falls to $e^{-2\pi}$ of its start. That is light damping, typical of a steel structure.

What pushed it? A walker pushes on the ground with each step, down and also a little to the side: to the left with the left foot and to the right with the right foot. The vertical push comes once per step, near 2.0 Hz for a normal walk. The sideways push repeats only once in two steps, so its frequency is half the rate of the steps, near 1 Hz [@dallard2001]. @fig:rsn-bridge-frequencies puts these numbers on one axis. The sideways push of the walkers lies close to the 0.8 Hz and 1.0 Hz modes, but far from the first mode of the central span at 0.48 Hz, which swayed too.

::: figure fig:rsn-bridge-frequencies {fig=m2-03-bridge-frequencies width=1}
The frequencies of the two bridges and of the forces on them. Top: the sideways modes of the Millennium Bridge that swayed in June 2000, and the pushes of the walkers, sideways near 1 Hz and vertical near 2 Hz. The engineers found that any bridge with a sideways mode below about 1.3 Hz can sway in this way [@dallard2001]. Filled dots are frequencies of a bridge, and hollow dots are frequencies of a push. Bottom: the Tacoma Narrows bridge on 7 November 1940. It moved up and down at 0.60 Hz in the morning and then twisted at 0.23 Hz and 0.20 Hz [@fuller2000]. The wind of that morning shed vortices from the deck at about 1 Hz [@billah1991].
:::

## The Tacoma Narrows bridge

The [Tacoma Narrows bridge]{.idx} was a suspension bridge with a main span of 2800 feet (853 m), only 39 feet (11.9 m) wide. It was stiffened by solid plate girders 8 feet (2.4 m) high along its edges [@fuller2000]. It opened on 1 July 1940. From the start its deck rose and fell in waves, which earned it the name [Galloping Gertie]{.idx}. Up to November only vertical motions were seen, with 0 to 8 nodes between the towers. The most common one had no node and came 8 times a minute, with up to 2 feet between its highest and lowest points. The size of the motion did not follow the wind. The deck sometimes moved several feet in a wind of 3 or 4 miles an hour, and at other times stayed still in 35 miles an hour.

On the morning of 7 November 1940 the wind blew at 40 to 45 miles an hour (64 to 72 km/h), harder than the bridge had seen before. By 9:30 the main span moved up and down in eight or nine segments, at 36 vibrations a minute (0.60 Hz), with about 3 feet between the highest and the lowest points. At about 10 o'clock the motion changed suddenly. The span began to twist about its centre line, in two segments with a node at mid-span, at 14 and then 12 twists a minute (0.23 and 0.20 Hz). Within minutes the twist grew to 35° each way, so that from one end of the bridge one could see the top of the roadway on one side and its underside on the other. The main span broke up shortly after 11 o'clock.

A steady wind pushed the deck, and the deck twisted at a frequency of its own. Engineers at the time first blamed the [vortices]{.idx key="vortex shedding"} that a wind sheds from a body in a regular train, alternately from its top and its bottom. That is a force that swings. But [Billah]{.idx key="Billah, K. Yusuf"} and [Scanlan]{.idx key="Scanlan, Robert H."} estimated that the wind of that morning shed vortices from the deck at about 1 Hz, five times the frequency of the twisting [@billah1991].

## The questions

The two bridges raise questions that a single oscillator can answer.

1. When a force swings at the natural frequency of an oscillator, how large does the motion become? What sets the limit?
2. How close to the natural frequency must the force be? The walkers' push near 1 Hz is far from 0.48 Hz. Is it close to 0.8 Hz?
3. How long does the motion take to grow, after the force starts?
4. What if the force depends on the motion itself, as the push of a walker on a swaying deck may, or the force of the wind on a twisting one?

@sec:rsn-driven to @sec:rsn-transients answer the first three for a mass on a spring with a drag force. The fourth needs one more idea, and the chapter comes back to both bridges after it has the tools.

::: check chk:rsn-bridges
1. A deck sways sideways at 0.49 Hz with a largest acceleration of $\qty{1.0}{m/s^2}$. How far does it move each way?
2. A walker takes 1.8 steps per second. At what frequency does the sideways push repeat?
3. The damping of a mode is 0.7 % of critical. Find $Q$, and the number of cycles in which the amplitude of a free sway falls by the factor $e$.
:::
