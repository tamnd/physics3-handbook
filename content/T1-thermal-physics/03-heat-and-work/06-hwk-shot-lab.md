---
title: "Lab: the warming of falling shot"
---

Joule needed falling weights, a paddle wheel and thermometers that read to a few thousandths of a kelvin (@sec:hwk-joule). This lab finds the same physics in a cardboard tube with half a kilogram of steel shot. Turn the tube over, and the shot falls about a metre onto the cap below. There it stops in a heap, and the energy of the fall stays behind as internal energy. One fall warms the shot by only \qty{0.02}{K}. A hundred falls warm it by about \qty{2}{K}, which the probe of @lab:tem-jar-zero reads with ease (@fig:hwk-lab-setup).

::: figure fig:hwk-lab-setup {fig=t1-03-lab-setup width=1}
The tube of @lab:hwk-shot-tube, not to scale. (a) A closed tube of inner length $L$ holds the steel shot, which fills a length $\ell$ at the bottom. Each time the tube is turned over, the shot falls a height $h = L - \ell$. (b) To read its temperature, the shot is poured into a foam cup around a DS18B20 probe, which is joined to an Arduino.
:::

::: lab lab:hwk-shot-tube (The warming of falling shot) {kind=home kit=maker}
*Goal.* Turn a closed tube with steel shot over 100 times, and read the temperature of the shot every 25 turns. Compare its warming with the work of the falls. Find what share of that work stays in the shot.

*Kit.* You need a cardboard or plastic tube about \qty{1}{m} long and about \qty{5}{cm} wide inside, with two caps that fit tight. A tube for posting posters will do. Add \qty{0.50}{kg} of steel shot of 2 to \qty{5}{mm}, sold for shot blasting or as airgun balls, and strong tape. To read the temperature you need the DS18B20 probe and the Arduino of @lab:tem-jar-zero. You also need a foam cup with a lid of card, a tape measure and a magnet.

*Steps.*

1. Measure the inner length $L$ of the tube. Stand it on its bottom cap, pour in the shot and shake it level. Measure the depth from the rim to the shot, and take off the depth that the top cap reaches into the tube. This is the fall $h$. Pour the shot back out.
2. Load the sketch of @lab:tem-jar-zero that prints the temperature every \qty{2}{s}, at the full resolution of the probe. Push the probe through the middle of the lid, so that its tip reaches near the bottom of the cup. Read the room with the probe in the air.
3. Cool the shot a little before the run. Leave it in its bag in a cool spot, or for a few minutes in the fridge, until it is about \qty{1}{K} below the room.
4. Pour the shot into the cup and put the lid on, so that the probe sits in the middle of the shot. Wait until the reading stops changing, about \qty{30}{s}. Write it down as the reading at $N = 0$ turns.
5. Pour the shot into the tube, put the cap back and tape it. Turn the tube over 25 times. Turn it briskly, end over end, in about half a second, and count the turns aloud.
6. Pour the shot back into the cup, and read it as in step 4. Repeat steps 5 and 6 until the shot has made 100 falls.

Why pour the shot out at each stop? A probe inside the tube would be struck by the shot at each fall. In the cup the probe touches many balls at once, and the foam keeps the heat in. The run starts below the room for a reason too. The shot then spends half the run below the room and half above it. What it gains from the air in the first half, it gives back in the second. This is the loss that Joule measured with his radiation trials.

::: safety
A cap that comes off throws half a kilogram of shot across the room. Tape both caps hard, and turn the tube away from faces and windows. Spilled shot rolls far and makes the floor slippery: sweep it up with the magnet. Keep the shot away from small children, who may swallow it. Use steel shot, never lead. Lead would warm more, but its dust is poison, and it rubs off on the hands.
:::
:::

## The analysis

*The expected warming.* Each turn of the tube lifts the shot by $h$, and your hands do the work $mgh$. Then the shot falls, lands on the cap below and stops. It ends at rest, at the height where it began. So the work of your hands has gone into internal energy. Suppose that all of it stays in the shot, and that no heat crosses the boundary of the shot. After $N$ turns the first law (@eq:hwk-first-law) gives $\Delta U = W = N m g h$.

How much does this warm the shot? Let $c$ be the energy that warms one kilogram of it by one kelvin. Chapter 4 calls it the specific heat capacity. A warming $\Delta T$ then needs the energy $m c \, \Delta T$, so
$$ \Delta T = \frac{N m g h}{m c} = \frac{N g h}{c} . $$ {#eq:hwk-shot-warming}
The mass cancels, as for the water of Niagara in @ex:hwk-niagara. Only the height of the fall matters, not the amount of shot. For iron at room temperature $c = \qty{449}{J/(kg.K)}$ [@chase1998]. Steel is mostly iron, and most steels lie within a few per cent of this value. With $h = \qty{0.95}{m}$, one fall warms the shot by $gh/c = \qty{0.0208}{K}$, and 100 falls by \qty{2.08}{K}.

Lead needs only \qty{130}{J/(kg.K)} for the same warming [@chase1998]. So lead shot would warm 3.5 times as much, and older versions of this lab used it. Steel gives less warming, but it is safe to handle.

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from a room at \qty{21.2}{°C}, a tube with $L = \qty{1.00}{m}$ and $h = \qty{0.95}{m}$, and \qty{0.50}{kg} of steel shot. Each reading is rounded to the step of the probe, \qty{0.0625}{K} [@maxim2019ds18b20]. The last column is the warming of @eq:hwk-shot-warming, with no losses.

| $N$ | $\theta$ (°C) | warming (K) | no losses (K) |
| --- | --- | --- | --- |
| 0 | 20.5000 | 0 | 0 |
| 25 | 20.8750 | 0.375 | 0.52 |
| 50 | 21.2500 | 0.750 | 1.04 |
| 75 | 21.5625 | 1.063 | 1.56 |
| 100 | 21.9375 | 1.438 | 2.08 |

*The fit.* Fit a straight line to the five readings of $\theta$ against $N$ by least squares (@fig:hwk-lab-fit). Its slope is \qty{0.01425(25)}{K} per turn, and its intercept is \qty{20.51(2)}{°C}. The readings scatter about the line by \qty{0.02}{K}, less than one step of the probe. So the warming grows in proportion to the number of falls, as @eq:hwk-shot-warming says. Yet the slope is only \qty{69}{\%} of $gh/c = \qty{0.0208}{K}$ per turn.

::: figure fig:hwk-lab-fit {fig=t1-03-lab-fit width=0.9}
Simulated readings of @lab:hwk-shot-tube: the temperature of the shot against the number of turns $N$, read every 25 turns. The solid line is the least-squares fit, with a slope of \qty{0.01425}{K} per turn. The dashed line starts at the first reading and rises by $gh/c = \qty{0.0208}{K}$ per turn, the warming with no losses.
:::

*Where the rest went.* About a third of the work did not stay in the shot. The lab cannot measure each loss, but it can name them.

- *The falls are shorter than the tube.* The shot starts to slide while the tube is still tilted. It rubs along the wall and meets the cap slower than a free fall of $h$ would bring it. Part of the work warms the wall, not the shot.
- *The tube and the air warm.* The cap below takes part of each blow, and some of the energy stays in it. A little leaves as sound. The warm shot also gives heat to the air and the wall of the tube.
- *The shot cools while it is poured.* In a stream, thousands of balls meet the air with a large surface. So the shot reaches the cup a little cooler than it left the tube.
- *The cup and the probe warm with the shot.* A foam cup of about \qty{2}{g} and the steel of the probe need about \qty{4}{J/K}. The shot needs $m c = \qty{224}{J/K}$, so this loss is only \qty{2}{\%}.

Each of these losses repeats at each turn or at each stop. They lower the slope, but they keep the line straight. Exchange with the room would behave otherwise. If the room took heat from the warm shot, the warming would slow as the shot grew warmer. The readings would then bend below a straight line, and they do not. Starting \qty{0.7}{K} below the room kept this loss small. Try one run with slow turns: if the slope drops, the sliding is a large part of the loss.

*The errors.* The probe may be off by up to \qty{0.5}{K} [@maxim2019ds18b20]. The same offset sits in every reading, though, so it cancels from the warming. The fit gives the slope to \qty{1.8}{\%}. The fall $h$ is known to about \qty{1}{cm}, or \qty{1}{\%}. The value of $c$ for your steel is uncertain by perhaps \qty{5}{\%}. Added in quadrature, these give \qty{5.4}{\%}. So the share of the work that stays in the shot is \qty{69(4)}{\%}.

*What the lab shows.* A tube, a bag of shot and a probe of a few dollars repeat the idea of Joule on a table. The warming grows in a straight line with the number of falls, and the mass of the shot drops out. About two thirds of the work stays in the shot, and the rest warms the tube, the cap and the air. Joule made each loss small and measured it, and so came within \qty{0.7}{\%}. Here the losses are large, so the lab shows the law well but not its exact number.

::: check chk:hwk-shot-lab
1. A friend runs the lab with \qty{0.25}{kg} of the same shot in the same tube. What warming does @eq:hwk-shot-warming give for 100 turns?
2. The probe reads \qty{0.4}{K} too high at every temperature. How does this change the slope of the fit?
3. With lead shot and the same fall of \qty{0.95}{m}, what warming would 100 turns give with no losses? Take $c = \qty{129.5}{J/(kg.K)}$ for lead.
4. A student turns the tube 100 times without stops, and the shot warms by \qty{1.30}{K}. What share of the work stayed in the shot?
5. Suppose the shot started at room temperature, and the room took heat from it once it was warmer. How would the readings in @fig:hwk-lab-fit look?
:::
