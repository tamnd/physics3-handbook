---
title: Leaving the main sequence
---

On an evening between April and July, look high in the east after dark, or overhead later. The brightest star there is Arcturus, and its colour is a soft orange. Arcturus has $1.08 \pm 0.06$ times the mass of the Sun, so it began its life much like the Sun. But its radius is 25.4 times that of the Sun, and its surface is cooler, $\qty{4286}{K}$ against $\qty{5772}{K}$ [@ramirez2011]. Its age is about 7 billion years [@ramirez2011], older than the Sun. So Arcturus shows us a star like the Sun at a later stage. How does a star like the Sun grow into a star like this?

::: example ex:die-arcturus (The luminosity of Arcturus)
Find the luminosity of Arcturus from its radius and its temperature, in units of the Sun.

By @eq:str-luminosity-radius, $L \propto R^2 T_\mathrm{eff}^4$. In units of the Sun,
$$ \frac{L}{L_\odot} = \left( \frac{R}{R_\odot} \right)^2 \left( \frac{T_\mathrm{eff}}{T_\odot} \right)^4 = 25.4^2 \times \left( \frac{\qty{4286}{K}}{\qty{5772}{K}} \right)^4 = 645 \times 0.304 = 196 . $$
Arcturus gives about 200 times the light of the Sun. Its cooler surface sends out a third as much from each square metre, but it has 645 times the area.
:::

A star with the mass of the Sun, 25 times as large and 200 times as bright, is a **red giant**. Its name comes from its colour and its size; Arcturus is more orange than red, and the reddest giants are cooler still. You can see several with the eye.

::: lab lab:die-red-giants (Red giants with the eye) {kind=home kit=phone}
*What you need.* A clear night, your eyes, and a sky map, on paper or in a phone app.

*What to do.* Find the four red giants and red supergiants of the table. Compare the colour of each with a white or blue star nearby. Look at both with your eyes, not through a camera, which changes colours.

| Star | Months, in the evening | Constellation | Compare with |
| --- | --- | --- | --- |
| Arcturus | April to July | Boötes | Spica, in Virgo |
| Aldebaran | December to March | Taurus | the Pleiades |
| Betelgeuse | December to March | Orion | Rigel, in Orion |
| Antares | June to August | Scorpius | the stars of its tail |

All four rise high enough from Hanoi, Ho Chi Minh City and Sydney, in the same months. From Sydney, Arcturus, Aldebaran and Betelgeuse stand in the north, and Antares passes nearly overhead.

*What you see.* The giants look orange or red; the stars beside them look white or blue-white. Arcturus and Aldebaran have masses near that of the Sun. Betelgeuse and Antares are far heavier, and @sec:die-massive-stars returns to them.

::: safety
Go out with another person, to a safe open place that you know in daylight. Do not climb onto a roof, a wall or a water tank. Keep away from roads and from the edge of water in the dark. Use a red torch and watch your step. Never look at the Sun, with or without an instrument.
:::
:::

## The core runs out of hydrogen

The Sun burns hydrogen into helium in its core, as @sec:str-fusion showed, and @ex:str-lifetime gave it about ten billion years. What happens when the hydrogen of the core is gone? Here we follow a model of a star of one solar mass, from the MIST tracks [@choi2016; @dotter2016]. The model solves the same equations as the model of the Sun in @sec:str-interior, and steps them forward in time.

@fig:die-core-history shows the hydrogen at the centre of the model and its luminosity against its age. The hydrogen at the centre falls slowly and steadily, and the luminosity rises slowly. By 7.9 billion years less than 1 percent of the centre is hydrogen, so the core is nearly pure helium. Hydrogen still burns in a thick layer around this core, and for two billion more years the star changes little.

::: figure fig:die-core-history {fig=a1-09-core-history width=1}
The model of a star of one solar mass [@choi2016]. (a) The fraction of the mass at the centre that is hydrogen, against the age. (b) The luminosity, on a log scale, against the age. The dashed line marks 7.9 billion years, when less than 1 percent of the centre is hydrogen. After about 10.5 billion years the luminosity climbs. The age counts from the start of the model, 42 million years before the main sequence.
:::

A core of helium makes no energy, because helium needs a far higher temperature to fuse. But the core still loses heat to the layers around it. With nothing to replace that heat, it shrinks under its own weight, and the squeeze heats it, as in @sec:str-energy-source. The hydrogen around the core now gets hot enough to burn. So fusion moves out of the centre into a thin shell around the core. The shell adds helium to the core, and the core grows heavier and shrinks further.

## The star swells

While the core shrinks, the outer layers do the opposite. The shell burns faster as the core under it grows heavier and hotter, and the luminosity rises. The envelope above it swells to hundreds of times its size, and its surface cools. In the model the star at the top of this climb has $R = 173\,R_\odot$, $L = 2400\,L_\odot$ and $T_\mathrm{eff} = \qty{3070}{K}$.

Why does the envelope swell while the core shrinks? Every model of a star does it, from the same equations, but there is no short argument that all astronomers accept. The energy from the shell must get out, and the layers above it arrange themselves into a large, cool envelope that carries it. Explanations differ on which step is the cause.

@fig:die-track-sun draws the life of the star on the HR diagram of Chapter 8. The track leaves the main sequence to the right, as the star swells and cools, and then climbs as it brightens. This climb is the red giant branch.

::: figure fig:die-track-sun {fig=a1-09-track-sun width=1 interactive=die-life}
The track of a star of one solar mass on the HR diagram, in the MIST model [@choi2016]: the luminosity on a log scale against the surface temperature, hot on the left. The stages are named: the main sequence, the red giant branch, the helium flash, the burning of helium in the core, the asymptotic giant branch, and the white dwarf. The Sun today and Arcturus are marked; Arcturus lies left of the track because it holds fewer heavy elements than the model [@ramirez2011]. In the moving version you choose the mass and play the track.
:::

## Helium burns

The core of helium keeps shrinking and heating. At the top of the red giant branch it holds 0.47 solar masses, and its centre reaches about $\qty{1e8}{K}$. Then helium fuses. Three nuclei of helium 4 join to make one of carbon 12, @fig:die-triple-alpha. On the way they pass through beryllium 8, an unstable nucleus that breaks apart again in about $\qty{1e-16}{s}$ [@kondev2021].

::: figure fig:die-triple-alpha {fig=a1-09-triple-alpha width=0.9}
The triple alpha process. Two nuclei of helium 4 join into beryllium 8, which breaks apart again almost at once. In the hot, dense core a third helium nucleus sometimes strikes it first, and carbon 12 forms. Some carbon takes up a fourth helium nucleus and becomes oxygen 16.
:::

The mass of carbon 12 is $\qty{12.0000}{u}$, against $3 \times \qty{4.0026}{u} = \qty{12.0078}{u}$ for three helium atoms. So each new carbon nucleus gives $\qty{0.0078}{u}$, or $\qty{7.27}{MeV}$, by $E = mc^2$. That is 0.065 percent of the mass, ten times less than the 0.7 percent of hydrogen. @sec:die-massive-stars uses this to explain why later fuels last so short a time.

In a star like the Sun the helium ignites with a jolt. The core is so dense that its electrons, not its heat, hold it up; @sec:die-white-dwarfs shows how. Then a rise in temperature does not make the core expand and cool, as it would in an ordinary gas. The burning heats the core, the heat speeds the burning, and the helium burns in a runaway called the helium flash. For a few seconds the core may make about $10^{11}\,L_\odot$ [@carroll2007], but this energy goes into the core and never reaches the surface. Then the core expands, and the star settles to burn helium quietly in its core and hydrogen in a shell. In the model this lasts 110 million years, at 50 to 100 times the luminosity of the Sun.

## The second climb

When the helium of the core runs out, the story repeats with one more layer. The core is now carbon and oxygen. It shrinks, helium burns in a shell around it, and hydrogen in a shell further out. The star swells and brightens a second time, along the asymptotic giant branch of @fig:die-track-sun. In the model it reaches $R = 350\,R_\odot$ and $L = 5700\,L_\odot$.

A star this large holds its outer layers weakly. They escape in a slow wind, and the star loses mass faster and faster. In the model the star of one solar mass ends with 0.54 solar masses; the rest is blown into space. @fig:die-sizes compares the sizes.

::: figure fig:die-sizes {fig=a1-09-sizes width=1}
Sizes to scale: the Sun today, Arcturus [@ramirez2011], and the model Sun at the top of the red giant branch and of the asymptotic giant branch [@choi2016]. The orbits of Mercury, Venus and the Earth today are drawn as circles. On the asymptotic giant branch the star pulses, and its largest size lasts only a short time.
:::

What happens to the Earth? The Sun at its largest reaches past the present orbit of the Earth. But the Sun loses mass first, and its weaker pull lets the orbits of the planets grow.

::: example ex:die-earth-orbit (The orbit of the Earth as the Sun loses mass)
When the Sun loses mass slowly, over many orbits, the angular momentum of the Earth stays the same. On a circle of radius $a$ about a mass $M$, the angular momentum of the Earth is $m \sqrt{G M a}$. In the model the Sun keeps 0.954 of its mass at the top of the red giant branch and 0.738 at its largest on the asymptotic giant branch. Find the radius of the orbit of the Earth at each time, and compare it with the radius of the Sun then.

The angular momentum stays the same, so $M a$ stays the same, and
$$ a = \frac{M_\odot}{M} \times \qty{1}{au} . $$
At the top of the red giant branch $a = \qty{1}{au} / 0.954 = \qty{1.05}{au}$. The Sun then has $173\,R_\odot$, which is $\qty{0.80}{au}$, since $\qty{1}{au} = 215\,R_\odot$. The Earth stays outside, by a quarter of an astronomical unit. On the asymptotic giant branch $a = \qty{1}{au} / 0.738 = \qty{1.36}{au}$, but the Sun reaches $352\,R_\odot = \qty{1.64}{au}$. By this rule the Earth is swallowed then.
:::

This rule leaves out the tides. The swollen Sun raises a tide on the side that faces the Earth, and the tide pulls the Earth back and slows it. Schröder and Smith followed both effects in their own model of the Sun. They found that the Earth is probably swallowed near the top of the red giant branch [@schroder2008]. The answer depends on how fast the Sun loses mass, which is not well known, so the fate of the Earth is still open. Venus and Mercury will be swallowed in any case. The next section follows what is left of the Sun.

::: check chk:die-giants
1. Why does the core of a star shrink when its hydrogen runs out, although it no longer makes energy?
2. Where does the hydrogen burn in a red giant?
3. A red giant has 40 times the radius of the Sun and a surface at $\qty{4000}{K}$. Estimate its luminosity in units of the Sun.
4. Why does a rise in temperature make the burning run away in the core of a red giant, but not in the core of the Sun today?
5. By @ex:die-earth-orbit, how large is the orbit of Mars, 1.52 au today, when the Sun has half its mass?
:::
