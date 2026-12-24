---
title: Blue sky and red sunset
---

On a clear day the sky away from the Sun is a dark blue, and it pales to almost white near the horizon. In the evening the same Sun sinks low, turns yellow, then orange, and touches the horizon as a red disc. The light comes from the same Sun all day, and the air is the same air. Why does the air look blue from the side, while the Sun seen through a long path of it looks red?

## Scattering by molecules

Light is a wave of electric field. When it passes a molecule of the air, its field pushes the electrons of the molecule to and fro at the frequency of the light. A charge that swings sends out light of its own, in all directions. So each molecule takes a little of the light out of the beam and throws it sideways. This is called [scattering]{.idx}. Without it the sky would be black in daytime, as it is on the Moon, with the Sun a white disc on it.

A molecule of nitrogen is about $\qty{0.3}{nm}$ across, more than a thousand times smaller than a wave of light. For a scatterer so small, Rayleigh found in 1871 that the scattered power grows as one over the fourth power of the wavelength [@rayleigh1871]. Here is why. For a given swing, the acceleration of the electron grows as the square of the frequency. The field it sends out grows with its acceleration. The power goes as the square of the field, so as $f^4$, which is $1/\lambda^4$. E4 derives the law in full. For two wavelengths, it gives the ratio of the scattered powers:
$$ \frac{P_\mathrm{s}(\lambda_1)}{P_\mathrm{s}(\lambda_2)} = \left(\frac{\lambda_2}{\lambda_1}\right)^4 . $$ {#eq:col-rayleigh}
@fig:col-scatter plots the law across the visible band, and the light of the sky that follows from it.

::: figure fig:col-scatter {fig=b1-10-scatter width=1}
(a) The power that a small molecule scatters against the wavelength, as $1/\lambda^4$, scaled to 1 at $\qty{550}{nm}$. It is 2.23 at $\qty{450}{nm}$ and 0.38 at $\qty{700}{nm}$. (b) The curve marked sunlight is the spectrum above the air, from the data set `solar-g173`. The curve marked scattered is the same spectrum times the scattering of panel (a). Both are scaled to 1 at $\qty{550}{nm}$. The scattered curve is a model of the light scattered once by clean air. It rises toward the violet end.
:::

::: example ex:col-blue-red (Blue against red)
By what factor does air scatter blue light at $\qty{450}{nm}$ more strongly than red light at $\qty{700}{nm}$?

*Estimate.* The ratio of the wavelengths is about 1.5. Its square is about 2.3, and the fourth power is the square of that, about 5.

*Solution.* By @eq:col-rayleigh,
$$ \frac{P_\mathrm{s}(\qty{450}{nm})}{P_\mathrm{s}(\qty{700}{nm})} = \left(\frac{700}{450}\right)^4 = 1.556^4 = 5.86 . $$

*Check.* The factor is larger than 1, so blue is scattered more, as it must be for the shorter wave. The square, 2.42, is close to the estimate of 2.3, and $2.42^2 = 5.86$.
:::

So the light of the sky away from the Sun is sunlight with its blue end raised almost six times against its red end. That is the blue of the sky. The scattered curve of @fig:col-scatter rises even further into the violet, so why is the sky not violet? The sunlight has less violet to start with, and the band of violet is narrow. The eye also responds weakly to it, as @fig:col-cones shows. The scattered mix excites all three kinds of cone, the S cones more than sunlight does, and the brain names it a pale blue.

## The path through the air

At noon the light of the Sun crosses the air almost straight down. At sunset it skims the ground and crosses far more air on the way. Each layer of air scatters out a small fraction of the beam, and the fractions build up as an exponential. A beam of power $P_0$ that crosses the air arrives with
$$ P = P_0\,e^{-\tau m} . $$ {#eq:col-extinction}
Here $\tau$ is the [optical depth]{.idx} of the air straight up, a number with no unit. The [air mass]{.idx} $m$ is the length of the path through the air, as a multiple of the path straight up. For clean, dry air, scattering by the molecules gives an optical depth close to 0.1 at $\qty{550}{nm}$ [@bodhaine1999]. It grows as $1/\lambda^4$ like the scattering, so
$$ \tau(\lambda) = 0.1 \times \left(\frac{\qty{550}{nm}}{\lambda}\right)^4 . $$ {#eq:col-tau}
That gives 0.22 at $\qty{450}{nm}$ and 0.038 at $\qty{700}{nm}$.

For a Sun high in the sky, at the angle $z$ from the point overhead, the path is longer than the vertical one by $m = 1/\cos z$. At $z = \qty{60}{°}$ the light crosses two air masses. Near the horizon this rule fails, since it would make the path endless. The Earth is round, so the path stays finite. Picture the air as a shell of even density and height $H = \qty{8}{km}$ on an Earth of radius $R = \const{R_E_mean}$. The geometry of the two circles gives
$$ m = \sqrt{\left(\frac{R}{H}\cos z\right)^2 + \frac{2R}{H} + 1} - \frac{R}{H}\cos z . $$ {#eq:col-air-mass}
For $z = 0$ this is 1. For the Sun on the horizon, $z = \qty{90}{°}$, it is $\sqrt{2R/H + 1} = 39.9$. The light then crosses $\qty{319}{km}$ of the shell, against $\qty{8}{km}$ at noon. @fig:col-paths draws the two paths. Real air thins gradually with height, and tables computed for a real atmosphere give 38 on the horizon [@kasten1989], close to the model.

::: figure fig:col-paths {fig=b1-10-paths width=1}
The path of sunlight through the air to an observer at noon and at sunset. The Earth is a circle of radius $\const{R_E_mean}$, and the air is a shell $\qty{8}{km}$ thick. The shell is drawn ten times thicker than to scale, so that it can be seen. The ray from the Sun overhead crosses the shell in $\qty{8}{km}$. The ray from the Sun on the horizon skims the ground and crosses $\qty{319}{km}$ of the shell, 39.9 times as far.
:::

::: example ex:col-sunset (The Sun on the horizon)
Take the optical depth of @eq:col-tau. Take the light of the Sun at $\qty{450}{nm}$, $\qty{550}{nm}$ and $\qty{700}{nm}$. What fraction of each reaches the ground at noon with the Sun overhead, and at sunset with $m = 40$?

*Estimate.* At noon $\tau m$ is well below 1 for all three, so most of the light gets through. At sunset $\tau m$ is about 4 for green, so green falls by $e^{-4}$, about a fiftieth.

*Solution.* By @eq:col-extinction the fraction is $e^{-\tau m}$. At noon, $m = 1$:
$$ e^{-0.223} = 0.80 , \qquad e^{-0.100} = 0.90 , \qquad e^{-0.038} = 0.96 . $$
At sunset, $m = 40$:
$$ e^{-8.93} = 1.3 \times 10^{-4} , \qquad e^{-4.00} = 0.018 , \qquad e^{-1.52} = 0.22 . $$

*Check.* At sunset the green light is 49 times dimmer than at noon, and the red light 4.4 times dimmer. The blue light is 6000 times dimmer. The red light now gets through 1600 times better than the blue, so the Sun looks red.
:::

@fig:col-airmass shows the whole spectrum of the Sun after one air mass and after forty, by the same model. After forty air masses almost nothing below $\qty{500}{nm}$ is left. The disc of the Sun is then lit only by the orange and red end. Real sunsets are dimmer still, since dust, smoke and water drops in the low air scatter too, and ozone absorbs some of the orange.

::: figure fig:col-airmass {fig=b1-10-airmass width=1 interactive=col-sunset}
The spectrum of the Sun above the air, from the data set `solar-g173`. Below it are the model spectra after one and after forty air masses, with the optical depth of @eq:col-tau. The vertical axis is logarithmic, in watts on each square metre for each nanometre. After one air mass the curve is a little lower than above the air, most at the violet end. After forty air masses it is far lower, and it falls steeply toward the blue. In the moving version a slider sets the height of the Sun above the horizon, and the lower curve follows the air mass of @eq:col-air-mass.
:::

## The polarised sky

Turn your back to the Sun, look at the sky through polarised sunglasses, and tilt your head from side to side. In one band of the sky the blue grows darker and lighter as you tilt. The band lies $\qty{90}{°}$ from the Sun. When the Sun is low in the west, it runs from north to south through the point overhead.

The reason is the swing of the electrons. Light from the Sun swings in all directions across its beam, so it pushes the electrons of a molecule in all those directions. A swinging charge sends no light along the line of its swing. So the light scattered at a right angle to the beam keeps only one direction of swing, and it is [polarised]{.idx}. E3 treats this in full (@sec:pol-nature). For light scattered once, its model gives the degree of polarisation $P = 1$ at $\qty{90}{°}$ from the Sun (@eq:pol-sky). The real sky reaches about 0.66 at $\qty{450}{nm}$ [@pust2008], and @fig:col-polar compares the model with this peak. Some light is scattered twice or more, by the air, by dust and by the ground, and each new scattering mixes the directions.

::: figure fig:col-polar {fig=b1-10-polar width=1}
The degree of polarisation of the light of the sky against the angle $\gamma$ from the Sun. The curve is the model of E3 for light scattered once, $\sin^2\gamma/(1 + \cos^2\gamma)$, with its peak of 1 at $\qty{90}{°}$. The point is the largest value measured in a clear sky, 0.66 at $\qty{450}{nm}$ and $\qty{90}{°}$ from the Sun.
:::

Polarised sunglasses use this. They pass the light that swings up and down and block the light that swings sideways. The lab at the end of the chapter finds the same effect in a glass of milky water.

## White clouds

A cloud is made of water drops, typically about $\qty{10}{µm}$ across. That is about twenty times the wavelength of green light. Drops so large are not small scatterers, and the rule of $1/\lambda^4$ does not hold for them. They scatter all visible wavelengths about equally. Sunlight scattered by a cloud keeps all its colours, so the cloud is white. A thick cloud scatters most of the light back up, and little gets through. So its base looks grey, and a storm cloud can look almost black from below.

@fig:col-drops compares the two kinds of scatterer. Between them lie fine particles of smoke and haze, a little smaller than the wavelength. They scatter blue more than red, but less steeply than the molecules. That is why smoke from a wood fire looks bluish against dark trees, while the Sun seen through it looks orange.

::: figure fig:col-drops {fig=b1-10-drops width=1}
How strongly small and large scatterers scatter blue, green and red light, scaled to 1 for green. (a) Molecules of air, far smaller than the wavelength. Against green at $\qty{550}{nm}$, blue at $\qty{450}{nm}$ is scattered 2.23 times as strongly, and red at $\qty{700}{nm}$ 0.38 times. (b) Cloud drops, about $\qty{10}{µm}$ across: the three bars are equal.
:::

The glass of milky water of the opening is a small sky. The drops of fat in milk are small, many well below a micrometre. Seen from the side, across the beam of the torch, the water scatters blue more than red and looks pale blue. The light that crosses the glass has lost some of its blue, so the spot on the card is yellow or orange. Add more milk, and more of the light is scattered many times. The glass then turns white, like a cloud.

::: check chk:col-scattering
1. By what factor does air scatter violet light at $\qty{400}{nm}$ more strongly than red light at $\qty{700}{nm}$?
2. Use @eq:col-tau and @eq:col-extinction. What fraction of the green light at $\qty{550}{nm}$ reaches the ground with the Sun $\qty{60}{°}$ from the point overhead?
3. Seen from an aircraft above it, a thick cloud is bright white. Seen from the ground below, its base is grey. Why?
:::
