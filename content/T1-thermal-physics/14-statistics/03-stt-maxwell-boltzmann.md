---
title: The speeds of molecules
---

The molecules of nitrogen in your room have a root-mean-square speed of \qty{517}{m/s} (@ex:gas-rms-nitrogen). That is one number for some $10^{27}$ molecules. How many of them are slow enough for you to outrun? Is there one that could leave the Earth? The mean will not tell. We need the whole spread of the speeds, and the count of the last section gives it.

## Give them all one speed

Suppose that you could start a gas with all its molecules at the same speed, each in a direction of its own. What would the hits do to it? A computer can try. @fig:stt-hits shows 2000 molecules that start with the speed 1. Then pairs are picked by lot and collide. Each hit keeps the energy and the momentum of the pair and throws the two into a new direction, as two hard balls would do.

::: figure fig:stt-hits {fig=t1-14-hits width=1 interactive=stt-speeds}
The speeds of 2000 molecules in a computer. All start with the speed 1, and pairs picked by lot collide. The bars count the molecules in each step of 0.2 in speed. (a) After one hit for each molecule on average. (b) After eight. The curve is @eq:stt-maxwell-boltzmann.
:::

After one hit for each molecule, the single speed is already breaking up. Some molecules have been hit from behind and are fast. Some have met another one head on and are nearly at rest. After eight hits the bars have a new form, and this form stays. The molecules do not settle down. Each one still changes its speed at every hit. But the number in each bar hardly changes any more, since about as many molecules enter it as leave it.

In air, a molecule is hit several times in each nanosecond. So a gas forgets its start at once, and what remains depends only on the temperature. What is the form of the curve?

## The price of energy

Take one molecule and treat all the others as its surroundings. They are a store of energy at the temperature $T$, so large that one molecule can never change its temperature.

::: derivation der:stt-factor (The Boltzmann factor)
Let the gas have the energy $U$ in all. Suppose that our molecule is in one given microstate, with the energy $E$. Then the rest has $U - E$. The molecule has one way to be where it is, and the rest has $\Omega_\mathrm{rest}(U - E)$ ways. All microstates of the whole are equally likely, so the chance to find the molecule in this state is proportional to $\Omega_\mathrm{rest}(U - E)$.

The entropy of the rest tells how large that is. By @eq:stt-temperature, taking the small energy $E$ away from it lowers its entropy by $E/T$. With $\Omega = e^{S/k_\mathrm{B}}$,
$$ \Omega_\mathrm{rest}(U - E) = \Omega_\mathrm{rest}(U)\,e^{-E/(k_\mathrm{B}T)} . $$
The first factor is the same for every state of the molecule. So the chance of a microstate falls with its energy as
$$ P \propto e^{-E/(k_\mathrm{B}T)} . $$ {#eq:stt-factor}
:::

This is the *Boltzmann factor*. It is a price list. A molecule may have any energy it likes, but each amount $k_\mathrm{B}T$ that it takes leaves the rest with fewer ways, by the factor $1/e = 0.37$. Nothing pulls the molecule down. High energy is rare because it is expensive for everyone else. At \qty{300}{K} the unit of this price is $k_\mathrm{B}T = \qty{0.026}{eV}$.

## The distribution

::: derivation der:stt-maxwell-boltzmann (From the factor to the speeds)
The energy of a molecule in flight is $\tfrac12 mv^2$. Draw its velocity as a point in a space with the axes $v_x$, $v_y$ and $v_z$ (@fig:stt-shell). Equal boxes in this space hold equal numbers of microstates. So the points lie most densely at the origin, and their density falls off as $e^{-mv^2/(2k_\mathrm{B}T)}$ in every direction.

But we ask for the speed and not for the velocity. All the velocities with a speed between $v$ and $v + \mathrm{d}v$ fill a thin shell of radius $v$. Its volume is $4\pi v^2\,\mathrm{d}v$. The fraction of the molecules in this shell is the density times the volume,
$$ f(v)\,\mathrm{d}v = C\,4\pi v^2\,e^{-mv^2/(2k_\mathrm{B}T)}\,\mathrm{d}v . $$
All the fractions add up to 1, and this fixes the constant. The Gaussian integral (math3:N2) gives $C = \left(m/(2\pi k_\mathrm{B}T)\right)^{3/2}$.
:::

::: lean der:stt-maxwell-boltzmann
Lean checks the constant of this derivation. With the Gaussian integral of Mathlib, all fractions add up to 1 exactly for the $C$ of @eq:stt-maxwell-boltzmann. Lean also checks @der:stt-factor for a large body at a fixed $T$. The three speeds of @der:stt-three-speeds come from the same integrals.
:::

::: figure fig:stt-shell {fig=t1-14-shell width=1}
(a) The velocities of 600 molecules as points, seen in the plane of $v_x$ and $v_y$. The ring holds all the velocities with nearly the same speed. (b) Where the peak comes from. The volume of the shell grows as $v^2$, the Boltzmann factor falls, and their product has a peak. The speed is in units of $v_\mathrm{p} = \sqrt{2k_\mathrm{B}T/m}$.
:::

::: definition def:stt-maxwell-boltzmann (Maxwell-Boltzmann distribution)
In a gas in equilibrium at the temperature $T$, the fraction of the molecules with speeds between $v$ and $v + \mathrm{d}v$ is $f(v)\,\mathrm{d}v$, with
$$ f(v) = 4\pi \left(\frac{m}{2\pi k_\mathrm{B}T}\right)^{3/2} v^2\,e^{-mv^2/(2k_\mathrm{B}T)} . $$ {#eq:stt-maxwell-boltzmann}
This is the **Maxwell-Boltzmann distribution** of the speeds. The unit of $f$ is \unit{s/m}.
:::

Maxwell found it in 1860, long before anyone could test it [@maxwell1860]. Volume F3 reaches the same formula from three normal distributions, one for each direction. The two factors of $v$ pull against each other. There are few ways to be slow, because a small shell has little room. There are few ways to be fast, because speed is expensive. In between is the peak.

The curve holds for any gas that obeys classical mechanics, thin or dense, and even for a liquid. The forces between the molecules change where they are, but not how fast they are. It fails for light particles in deep cold, where quantum physics takes over.

Heat the gas, and the curve gets lower and wider (@fig:stt-temperatures). The area below it stays 1, because every molecule must have some speed.

::: figure fig:stt-temperatures {fig=t1-14-temperatures width=0.9}
The distribution of the speeds in nitrogen at 100, 300 and \qty{1000}{K}. Each area is 1. The dots mark the most likely speeds, 244, 422 and \qty{770}{m/s}.
:::

## Three speeds

The curve leans to one side, so there is more than one typical speed.

::: derivation der:stt-three-speeds (The most likely, the mean and the root-mean-square speed)
*Most likely.* At the peak the slope of $v^2e^{-av^2}$ is zero, with $a = m/(2k_\mathrm{B}T)$. The slope is $2v(1 - av^2)e^{-av^2}$, so $v = 1/\sqrt a$.

*Mean.* The mean is $\int_0^\infty v f(v)\,\mathrm{d}v = 4\pi(a/\pi)^{3/2}\int_0^\infty v^3e^{-av^2}\,\mathrm{d}v$. The last integral is $1/(2a^2)$, by parts after putting $w = v^2$. The mean is then $2/\sqrt{\pi a}$.

*Root-mean-square.* From @eq:gas-mean-energy we already have $\overline{v^2} = 3k_\mathrm{B}T/m$. Together,
$$ v_\mathrm{p} = \sqrt{\frac{2k_\mathrm{B}T}{m}} , \qquad \bar{v} = \sqrt{\frac{8k_\mathrm{B}T}{\pi m}} , \qquad v_\mathrm{rms} = \sqrt{\frac{3k_\mathrm{B}T}{m}} . $$ {#eq:stt-three-speeds}
:::

They stand in the fixed ratio $1 : 1.128 : 1.225$, whatever the gas and the temperature. The few fast molecules pull the mean above the peak, and squaring counts them even more. The mean speed lies 8 % below $v_\mathrm{rms}$, as Chapter 2 promised.

::: example ex:stt-nitrogen (Nitrogen at 300 K)
Find the three speeds for nitrogen, $M = \qty{28.01}{g/mol}$, at \qty{300}{K}.

*Solve.* With $k_\mathrm{B}/m = R/M$,
$$ v_\mathrm{p} = \sqrt{\frac{2 \times 8.314 \times 300}{0.02801}} = \qty{422}{m/s} . $$
Then $\bar{v} = 1.128 \times 422 = \qty{476}{m/s}$ and $v_\mathrm{rms} = 1.225 \times 422 = \qty{517}{m/s}$.

*Check.* The last one is the result of @ex:gas-rms-nitrogen. In @fig:stt-temperatures the peak of the middle curve lies at \qty{422}{m/s}.
:::

## How many are faster?

The fraction of the molecules that are faster than a speed $v$ is the area under the curve to the right of $v$. It depends only on the ratio $u = v/v_\mathrm{p}$:
$$ F(u) = \operatorname{erfc}(u) + \frac{2u}{\sqrt\pi}\,e^{-u^2} . $$ {#eq:stt-tail}
Here $\operatorname{erfc}$ is one minus the error function, which any program for calculations has. @exr:stt-tail-derive derives the formula. The table gives what we need.

| $v/v_\mathrm{p}$ | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fraction faster | 0.919 | 0.572 | 0.212 | 0.046 | $4.4 \times 10^{-4}$ | $5.2 \times 10^{-7}$ | $8.0 \times 10^{-11}$ |

More than half of the molecules are faster than the most likely speed. About one in 20 is twice as fast. Then the numbers drop, faster and faster, since the square of the speed stands in the exponent (@fig:stt-tail).

::: figure fig:stt-tail {fig=t1-14-tail width=1}
(a) The speeds of hydrogen and nitrogen at \qty{390}{K}, near noon on the Moon. The dashed line is the Moon's escape speed. (b) The fraction of the molecules above a speed, on a scale of powers of ten. The dots are hydrogen and nitrogen on the Moon and atoms of hydrogen high above the Earth.
:::

::: example ex:stt-moon (Hydrogen on the Moon)
The equator of the Moon reaches about \qty{390}{K} near noon [@williams2017moon], and the escape speed is \qty{2.38}{km/s} (@ex:escape-earth-moon). What fraction of hydrogen molecules there is fast enough to escape? What fraction of nitrogen molecules?

*Solve.* For hydrogen, with $M = \qty{2.016}{g/mol}$, $v_\mathrm{p} = \sqrt{2 \times 8.314 \times 390/0.002016} = \qty{1794}{m/s}$. So $u = 2380/1794 = 1.33$, and @eq:stt-tail gives $F = 0.32$. For nitrogen $v_\mathrm{p} = \qty{481}{m/s}$ and $u = 4.95$, which gives $F = 1.3 \times 10^{-10}$.

*Check.* Both agree with the table: 1.33 lies between 1 and 1.5, and 4.95 just below 5.
:::

One hydrogen molecule in three is fast enough to leave, and the next bounce off the hot ground makes a new third. The Moon cannot keep hydrogen. For nitrogen the fraction is tiny, but it is not zero, and each bounce gives a molecule a new speed and a new chance. Heat is also not the only thief. Sunlight breaks molecules apart, and the wind of particles from the Sun carries them off.

Now the promise of Chapter 2. High above the Earth the gas is at about \qty{1000}{K}, and one must have \qty{11.2}{km/s} to leave. An atom of hydrogen has $v_\mathrm{p} = \qty{4.06}{km/s}$ there, so $u = 2.76$. That is a fraction of 0.0016, one atom in 600, and the hydrogen drains away. A molecule of nitrogen has $u = 14.5$ and a fraction near $10^{-91}$. There are not enough molecules on Earth to have a single one of that speed. The two gases differ in their typical speeds by a factor of 5. In the tail of the curve that small factor decides between leaving and staying for good.

The same tail governs much of what goes on around you. A puddle dries far below the boiling point, because a few molecules are fast enough to leave it. They take their energy with them, so the puddle cools. Many chemical reactions need a hit that is far harder than the average one. Heat the gas by \qty{10}{K} from \qty{300}{K}, and all speeds grow by less than 2 %. But the number of molecules above $4v_\mathrm{p}$ grows by 65 %.

::: check chk:stt-maxwell-boltzmann
1. Find the most likely speed and the mean speed of oxygen, $M = \qty{32.00}{g/mol}$, at \qty{300}{K}.
2. Why is $f(v)$ zero at $v = 0$, though the Boltzmann factor is largest there?
3. The temperature of a gas grows from 300 to \qty{1200}{K}. What happens to the position, the height and the area of the curve?
4. What fraction of the nitrogen molecules at \qty{300}{K} is faster than \qty{844}{m/s}? And slower than \qty{211}{m/s}?
5. Hydrogen and nitrogen have the same temperature. Which of their curves has the higher peak, and why?
:::
