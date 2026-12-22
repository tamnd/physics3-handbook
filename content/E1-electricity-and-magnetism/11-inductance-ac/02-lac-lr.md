---
title: The LR circuit
---

Push a loaded shopping trolley from rest. It takes time to reach its speed, and when you stop pushing, it rolls on for a while. The current in a coil behaves in the same way, and the simplest circuit that shows it is a coil and a resistor in series with a battery, the **LR circuit**. @fig:lac-lr-circuit shows it with a switch of two positions. In position 1 the battery drives the current through $R$ and $L$. In position 2 the battery is out of the loop, and the coil drives the current round through $R$. In this section we find the current in both cases, and see why breaking the current of a coil makes a spark.

::: figure fig:lac-lr-circuit {fig=e1-11-lr-circuit width=0.55}
An LR circuit. A battery $\mathcal{E}$, a resistor $R$ and a coil $L$ in series, with a switch $S$. In position 1 the battery is in the loop. In position 2 the battery is out of the loop, and $R$ and $L$ form a loop of their own.
:::

## The current grows

::: derivation der:lac-lr-rise (The current after the switch closes)
For a long time the switch has been in position 2 with no current. At $t = 0$ it moves to position 1. Go round the loop in the direction of $I$. The battery raises the potential by $\mathcal{E}$, the resistor lowers it by $IR$ (Chapter 6), and the coil lowers it by $L\,\mathrm{d}I/\mathrm{d}t$ (@eq:lac-inductor-voltage). By [Kirchhoff's rule of loops]{.idx key="Kirchhoff's rules!loop rule"} the sum is zero:
$$ L\frac{\mathrm{d}I}{\mathrm{d}t} + RI = \mathcal{E} . $$ {#eq:lac-lr-ode}
After a long time the current stops changing, and $I_\mathrm{f} = \mathcal{E}/R$. Write $\Delta I = I_\mathrm{f} - I$ for the part of the final current that is still missing. Then $\mathrm{d}I/\mathrm{d}t = -\mathrm{d}(\Delta I)/\mathrm{d}t$, and @eq:lac-lr-ode becomes $L\,\mathrm{d}(\Delta I)/\mathrm{d}t = -R\,\Delta I$. A function whose rate of change is a fixed negative multiple of itself is an exponential (math3:N4, Chapter 1), so $\Delta I$ falls as $e^{-t/\tau}$, with
$$ \tau = \frac{L}{R} . $$ {#eq:lac-tau}
The current of a coil cannot jump (@sec:lac-inductance), so $I = 0$ at $t = 0$, and $\Delta I = I_\mathrm{f}$ at $t = 0$. So
$$ I(t) = \frac{\mathcal{E}}{R}\left(1 - e^{-t/\tau}\right) . $$ {#eq:lac-lr-rise}
:::

::: lean der:lac-lr-rise
Lean checks this derivation for $R \ne 0$ and $L \ne 0$. It shows that @eq:lac-lr-rise gives $I(0) = 0$ and solves @eq:lac-lr-ode at each time. It also shows that this is the only solution: a current that has a derivative at each time, solves @eq:lac-lr-ode and is zero at $t = 0$ is @eq:lac-lr-rise. That the current of a coil cannot jump is an assumption in Lean: it is the condition $I(0) = 0$.
:::

Check the unit of $\tau$: $\mathrm{H}/\Omega = (\mathrm{V\,s/A})/(\mathrm{V/A}) = \mathrm{s}$. Check the two ends of the curve. At $t = 0$ the current is zero, and all of the battery voltage is across the coil: the current starts to grow at the rate $\mathcal{E}/L$. After a long time the exponential is zero, $I = \mathcal{E}/R$, and the coil is a plain wire. @fig:lac-lr-curves (a) shows the curve. It has the shape of the charge of a capacitor in the RC circuit of Chapter 6, with $L/R$ in place of $RC$.

::: figure fig:lac-lr-curves {fig=e1-11-lr-curves width=1}
The current of the LR circuit of @fig:lac-lr-circuit. (a) After the switch moves to position 1: the current grows toward $I_\mathrm{f} = \mathcal{E}/R$. It reaches 0.632 of $I_\mathrm{f}$ at $t = \tau$ and 0.900 at $t = \tau\ln 10$. The dashed tangent at $t = 0$ reaches $I_\mathrm{f}$ at $t = \tau$. (b) After the switch moves to position 2: the current falls from $I_0$, to 0.368 of $I_0$ at $t = \tau$.
:::

The [time constant]{.idx sub="of an LR circuit"} sets the pace. After $\tau$, $2\tau$, $3\tau$ and $5\tau$ the current has reached $1 - e^{-1} = 0.632$, $1 - e^{-2} = 0.865$, $1 - e^{-3} = 0.950$ and $1 - e^{-5} = 0.993$ of its final value. The tangent of the curve at $t = 0$ reaches $I_\mathrm{f}$ at $t = \tau$: if the current kept its first rate, it would get there in one time constant.

## The current dies away

Now let the current reach $I_0$, and at a new $t = 0$ move the switch to position 2. The loop has $R$ and $L$ and no battery, so @eq:lac-lr-ode holds with $\mathcal{E} = 0$. Its solution with $I = I_0$ at $t = 0$ is
$$ I(t) = I_0\,e^{-t/\tau} , $$ {#eq:lac-lr-fall}
with the same $\tau = L/R$, @fig:lac-lr-curves (b). With no battery, the coil keeps the current going for a time of the order of $\tau$, as the trolley rolls on. The energy for it comes from the magnetic field of the coil, @sec:lac-energy.

::: example ex:lac-lr-90 (The time to 90 percent)
A coil of $L = \qty{0.50}{H}$ is in series with a battery of $\mathcal{E} = \qty{9.0}{V}$. The wire of the coil and a resistor have together $R = \qty{20}{\Omega}$. After the switch closes, how long does the current take to reach 90 percent of its final value?

Estimate first: $\tau$ is $0.5/20$ of a second, $\qty{25}{ms}$. Ninety percent is between $2\tau$ (86 percent) and $3\tau$ (95 percent), so the time is about $\qty{55}{ms}$.

The time constant is
$$ \tau = \frac{L}{R} = \qty{25}{ms} , $$
and the final current is
$$ I_\mathrm{f} = \frac{\mathcal{E}}{R} = \qty{0.45}{A} . $$
The current reaches $0.90\,I_\mathrm{f}$ when the exponential of @eq:lac-lr-rise has fallen to 0.10, that is when $t/\tau = \ln 10$:
$$ t_{90} = \tau\ln 10 = \qty{57.6}{ms} . $$
At the start the current grows at the rate $\mathcal{E}/L = \qty{18}{A/s}$. The unit: $\mathrm{V/H} = \mathrm{V}/(\mathrm{V\,s/A}) = \mathrm{A/s}$.
:::

## Henry's two lamps

Now we can answer the Predict question of the opening of the chapter.

::: example ex:lac-two-lamps (The two lamps)
In @fig:lac-predict the battery gives $\mathcal{E} = \qty{9.0}{V}$. The coil has $L = \qty{15}{H}$ and its wire has $\qty{10}{\Omega}$. The resistor has $\qty{10}{\Omega}$, and each lamp has $\qty{20}{\Omega}$. We take $L$ as a constant, although its iron core makes it change a little with the current, and we neglect the internal resistance of the battery. Each branch has then the resistance $R = \qty{30}{\Omega}$ and the full battery voltage across it.

In branch B there is no coil, so its current jumps at once to
$$ I_\mathrm{f} = \frac{\mathcal{E}}{R} = \qty{0.30}{A} . $$
Branch A has the same final current, but it grows as @eq:lac-lr-rise, with
$$ \tau = \frac{L}{R} = \qty{0.50}{s} . $$
It reaches 90 percent of $I_\mathrm{f}$ after
$$ t_{90} = \tau\ln 10 = \qty{1.15}{s} , $$
@fig:lac-lamps. So lamp A lights up after lamp B, and it takes about a second to reach full brightness.
:::

::: figure fig:lac-lamps {fig=e1-11-lamps width=0.7}
The currents in the two branches of @fig:lac-predict after the switch closes. Branch B, with no coil, jumps at once to $\qty{0.30}{A}$ (dashed). Branch A, with the coil, grows with $\tau = \qty{0.50}{s}$ (solid) and reaches 90 percent of $\qty{0.30}{A}$ at $t = \qty{1.15}{s}$.
:::

## The spark at switch-off

Now open the switch of a coil that carries a current, with no second loop for the current. The current of the coil cannot stop at once, but its path is cut. So it flows on for a short time and charges the small capacitance of the open switch and the wires. The voltage across the gap grows until the air breaks down and a [spark]{.idx sub="when a coil is switched off"} carries the current, @fig:lac-flyback (a).

::: estimate est:lac-spark (The voltage of the spark)
Take the coil of @ex:lac-lr-90, with $L = \qty{0.50}{H}$ and $I = \qty{0.45}{A}$. Let the open switch and its wires have a capacitance of about $C = \qty{100}{pF}$. In @sec:lac-energy we show that the coil stores the energy $\tfrac12 LI^2$. If this energy all goes into the capacitance, $\tfrac12 LI^2 = \tfrac12 CV^2$, and
$$ V = I\sqrt{\frac{L}{C}} \approx \qty{3e4}{V} . $$
Air breaks down in a field of about $E_\mathrm{b} = \qty{3e6}{V/m}$ (Chapter 4). So the voltage can jump a gap of about $V/E_\mathrm{b} \approx \qty{1}{cm}$, much wider than the first gap of a switch as it opens. The spark comes long before the voltage reaches its largest value.
:::

::: figure fig:lac-flyback {fig=e1-11-flyback width=1}
(a) The switch opens in a circuit with a coil. The current of the coil cannot stop at once, and it crosses the gap of the switch as a spark. (b) A diode across the coil and its resistance. It blocks the current of the battery, but when the switch opens it gives the current of the coil a path round the loop, so the current dies away with no spark.
:::

A battery of a few volts can make a spark of thousands of volts this way. The [ignition coil]{.idx} of a petrol engine works like this. In electronics the spark is a danger: the switch is often a transistor, and a few hundred volts destroy it. The cure is a [diode]{.idx sub="across a coil"} across the coil, @fig:lac-flyback (b) [@horowitz2015]. While the switch is closed, the diode blocks the current. When the switch opens, the current of the coil goes round through the diode and dies away as in @eq:lac-lr-fall, and the voltage stays small.

::: check chk:lac-lr
1. A coil of $\qty{2.0}{mH}$ with a resistance of $\qty{100}{\Omega}$ is joined to a battery. Find the time constant.
2. After how many time constants does the current reach 95 percent of its final value?
3. A switch that breaks the current of a large coil sparks, and the same switch on a lamp with the same current does not. Why?
:::
