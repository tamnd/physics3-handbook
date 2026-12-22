---
title: Flux and luminosity
---

All that we know of the stars comes to us as light, so we must measure it. How much light arrives here, and how much does the star send out? The two measures are the flux and the luminosity, and the distance links them. The link is the inverse square that M2 found for the sound of a speaker.

## Light is a wave

To measure light we need to know what it is. Light is an electromagnetic wave. Like every harmonic wave of M2, it has a wavelength $\lambda$ and a frequency $\nu$, tied to its speed by @eq:weq-omega-vk. In a vacuum all light moves at the same speed, $c = \const{c}$, so
$$ c = \lambda \nu . $$ {#eq:tel-wave}
Astronomers write $\nu$ for the frequency where M2 writes $f$. The eye sees wavelengths from about $\qty{400}{nm}$, violet, to about $\qty{700}{nm}$, red. Green light of $\qty{550}{nm}$ has the frequency $\nu = c/\lambda = \qty{5.45e14}{Hz}$.

The visible band is a thin slice of a much wider spectrum, @fig:tel-spectrum. Shorter waves are ultraviolet light, X-rays and gamma rays; longer waves are infrared light and radio waves. All of them are the same kind of wave, and all move at $c$ in a vacuum. Only the wavelength differs, over 18 powers of ten in the figure, from 0.01 pm to 10 km.

::: figure fig:tel-spectrum {fig=a1-04-spectrum width=1}
The electromagnetic spectrum on a log scale of wavelength, from 0.01 pm to 10 km, with the frequency $\nu = c/\lambda$ on the scale along the top. The borders of the bands are round values of common use. Gamma rays lie below 0.01 nm; X-rays reach 10 nm, ultraviolet 400 nm, visible light 700 nm and infrared 1 mm; radio waves lie beyond. Below, the visible band is drawn out with the names of the colours, whose borders are round values too.
:::

The borders between the bands are round values that people chose, not edges in nature. Gamma rays are shorter than about 0.01 nm, and X-rays reach to about 10 nm. Ultraviolet light runs from there to 400 nm. Infrared light runs from 700 nm to about 1 mm, and radio waves are longer. So an X-ray of 9 nm and an ultraviolet wave of 11 nm differ little. @sec:tel-across-spectrum shows which bands pass through the air and which need a telescope in space.

## Flux

Hold a sheet of paper square on to the sunlight. Each square metre of it receives energy at some rate, and this rate for each unit of area is the **flux**:
$$ F = \frac{P}{A} , $$ {#eq:tel-flux}
the power $P$ that crosses the area $A$ held square on to the light. Its unit is the watt per square metre, $\mathrm{W/m^2}$. M2 calls the same quantity the intensity $I$ of a wave; astronomers call it the flux. Above the air, at the mean distance of the Earth from the Sun, the flux of sunlight is $F_\oplus = \qty{1361}{W/m^2}$. Radiometers on satellites measure it [@kopp2011]. Up there a solar panel of $\qty{2.0}{m^2}$, square on to the Sun, receives $\qty{2.7}{kW}$.

A phone measures light too, but not in watts. Its light sensor reads the illuminance in lux, which weighs each wavelength by the response of the eye. But the reading in lux is proportional to the flux when the colour of the light stays fixed. So a ratio of two readings is a ratio of two fluxes, and the Predict uses only such ratios.

## The inverse square

How does the flux change with the distance from a source? The answer needs one idea: the power of the source is not lost on the way, so it spreads over larger and larger spheres.

::: derivation der:tel-inverse-square (The flux of a point source)
A small source sends out the power $L$ evenly in all directions, into space that absorbs nothing. Draw a sphere of radius $r$ about it, @fig:tel-spheres. In each second the whole power crosses the sphere. Its area is $4\pi r^2$, and the light is the same at each point of it, so the flux at the distance $r$ is
$$ F = \frac{L}{4\pi r^2} . $$ {#eq:tel-inverse-square}
In the figure, a cone of light crosses the area $A$ on the sphere of radius $r$. On the sphere of radius $2r$ it crosses the area $4A$, because each side of the patch doubles. The same power crosses both patches, so the flux at $2r$ is a quarter of the flux at $r$.
:::

::: figure fig:tel-spheres {fig=a1-04-spheres width=0.8 interactive=tel-lamp}
The inverse square. Light from a point source S crosses two spheres about it, of radius $r$ and $2r$ (left, side view). The cone over the area $A$ on the inner sphere covers $4A$ on the outer one. This is because each side of the patch doubles (right, face on). The same power spreads over four times the area.
:::

This is the inverse-square law of intensity of M2 (@eq:wsp-inverse-square), with $L$ in the place of $P$ and $F$ in the place of $I$. It holds under three conditions. The source is small next to $r$; it shines the same in all directions; and nothing on the way absorbs or scatters the light. A star seen from far away meets the first condition well. A torch fails the second (@exr:tel-torch). Dust between the stars fails the third, and dims distant stars more than the inverse square predicts (Chapter 10).

## Luminosity

The flux depends on the distance as well as on the star, so it does not describe the star itself. What belongs to the star is the total power that it sends out as light, its **luminosity** $L$, in watts. @eq:tel-inverse-square turns the one into the other. With the flux and the distance measured, the luminosity is
$$ L = 4\pi r^2 F . $$ {#eq:tel-luminosity}
For the Sun, the flux at the mean distance $r = \const[4]{au}$ is $F_\oplus = \qty{1361}{W/m^2}$, so
$$ L_\odot = 4\pi \times (\const[4]{au})^2 \times \qty{1361}{W/m^2} = \qty{3.83e26}{W} . $$
The IAU takes the nominal value $L_\odot = \qty{3.828e26}{W}$ [@prsa2016]. So one flux measured at the Earth and one distance from Chapter 3 give the power of a star. Chapter 6 does the same for other stars, once their distances are known. The flux of the Sun at 1 au is often called the solar constant, and Chapter 7 returns to it.

::: example ex:tel-sun-mars-neptune (The Sun at Mars and at Neptune)
Mars goes round the Sun at the mean distance $a = \qty{1.524}{au}$, and Neptune at $a = \qty{30.07}{au}$ [@standish1992]. Find the flux of the Sun at each, and compare it with $F_\oplus = \qty{1361}{W/m^2}$ at 1 au.

By @eq:tel-inverse-square the flux goes as $1/r^2$, and the luminosity cancels in the ratio of two fluxes:
$$ F = F_\oplus \left( \frac{\qty{1}{au}}{r} \right)^2 . $$
At Mars, $F = \qty{1361}{W/m^2} / 1.524^2 = \qty{586}{W/m^2}$, 43 percent of the flux at the Earth. At Neptune, $F = \qty{1361}{W/m^2} / 30.07^2 = \qty{1.505}{W/m^2}$, about one nine-hundredth of the flux at the Earth. Solar panels that give $\qty{400}{W}$ at the Earth give $\qty{172}{W}$ at Mars and $\qty{0.44}{W}$ at Neptune.
:::

@fig:tel-planet-flux shows the flux at all eight planets. On log axes the inverse square is a straight line of slope $-2$. Each factor of 10 in distance is a factor of 100 in flux. From Mercury to Neptune the distance grows about 78 times, and the flux falls about 6000 times. The bars show how the flux changes along each orbit; the bar of Mercury is the longest (@exr:tel-mercury). The Earth gets 7 percent more sunlight in January than in July, as Chapter 1 found (@fig:sky-sun-distance).

::: figure fig:tel-planet-flux {fig=a1-04-planet-flux width=0.8}
The flux of the Sun at the eight planets against the distance from the Sun, on log axes. The line is @eq:tel-inverse-square through $\qty{1361}{W/m^2}$ at 1 au. Each planet sits at its mean distance, with a bar from its perihelion to its aphelion; the orbits are from JPL [@standish1992].
:::

## Back to the Predict

A small lamp in a dark room is a point source, so the reading of the phone falls as $1/r^2$. From $\qty{100}{lx}$ at 1 m it falls to $100/2^2 = 25$ lx at 2 m and $100/3^2 = 11.1$ lx at 3 m, @fig:tel-lamp-model. If the light fell as $1/r$, the phone would read 50 lx and 33 lx.

::: figure fig:tel-lamp-model {fig=a1-04-lamp-model width=0.8}
A model of the readings of the Predict, for a small lamp in a dark room with black walls. The solid curve falls as $1/r^2$, from 100 lx at 1 m to 25 lx at 2 m and 11.1 lx at 3 m. The dashed curve falls as $1/r$. A model, not a measurement.
:::

But a real room adds light, because the walls reflect some of it. So the far readings come out higher than the model, and white walls add more than dark ones. A lamp with a shade or a reflector does not shine the same in all directions. A large lamp close to the phone is not a point. To test the inverse square at home, keep the phone at least ten times as far from the lamp as the lamp is wide.

::: check chk:tel-flux-and-luminosity
1. A planet of another star receives $\qty{100}{W/m^2}$ from it, and the star has the luminosity of the Sun. How far is the planet from its star, in astronomical units?
2. A star like the Sun is a million times as far from us as the Sun. What flux does it give at the Earth?
3. A phone reads $\qty{40}{lx}$ at $\qty{1.5}{m}$ from a small lamp in a dark room. What does it read at $\qty{3.0}{m}$?
4. A fluorescent tube $\qty{1.2}{m}$ long hangs $\qty{30}{cm}$ above a desk. Why does @eq:tel-inverse-square fail there? How does the light fall off with the distance close to a long tube?
:::
