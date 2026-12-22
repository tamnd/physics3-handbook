---
title: The glow of hot bodies
---

What does the colour of a star tell us? A ring of an electric stove, a lamp filament, the Sun and the stars all glow for one reason: they are hot. The colour of the glow tells how hot. So we can read the temperature of a hot body from its spectrum, first from its peak and then from its total power. The section ends with the temperature of the surface of the Sun.

## The colour of a stove and of a star

Turn on an electric stove in a dark kitchen. At first the ring gives no light that you can see, but your hand feels its warmth from a distance: it sends out infrared light. At about $\qty{800}{K}$ it glows dull red, and a lamp filament at $\qty{2800}{K}$ glows yellow-white. A hotter body glows white, and a hotter one still, bluish white.

The stars show the same range. In Orion, Betelgeuse is orange-red and Rigel is bluish white. Chapter 4 measured this difference with the colour index: Betelgeuse has $B - V = 1.85$ and Rigel $B - V = -0.03$ [@hoffleit1991]. So Betelgeuse, like the dull red ring, is the cooler of the two. @fig:spc-colour-temperature shows the colour of a glowing body against its temperature. The colours of hot bodies run the other way from the marks on a tap, where red means hot and blue means cold, @sec:spc-misconceptions.

::: figure fig:spc-colour-temperature {fig=a1-05-colour-temperature width=1}
The colour of the light of a black body against its temperature, from 1000 K to 12 000 K. The colours are computed from Planck's law and the colour matching functions of the eye (CIE 1931), with the brightness set equal along the strip. The marks show a lamp filament (2800 K), Betelgeuse (3650 K), the Sun (5772 K) and Rigel (12 000 K). Printed colours are close to the true ones, not exact.
:::

Look through a grating at a lamp filament, or at sunlight on a sheet of white paper. The colours run from violet to red with no gaps. Never look at the Sun itself, not even through a grating. A spectrum with light at all wavelengths over a wide band, with no gaps and no sharp lines, is a **continuous spectrum**. A hot solid, a hot liquid and a hot dense gas give continuous spectra. A thin gas gives lines instead, the subject of @sec:spc-lines.

## The black body

To read a temperature from a glow, we need a body whose glow does not depend on what it is made of. A surface that absorbs all the light that falls on it, at every wavelength, is a [[blackbody>]]. No real surface does this, but soot comes close, and a small hole in the wall of a closed hot oven comes closer still. Light that enters the hole bounces about inside and is absorbed before it finds the way out. Volume Q1 shows why such a body is special. The light that it sends out depends on its temperature and on nothing else: not on its material, its shape or its size.

A black body is black only when it is cold. Heated, it glows, and at $\qty{6000}{K}$ it is dazzling white. Why does this matter for the stars? The surface of a star is a dense hot gas, which absorbs nearly all the light that falls on it. So its spectrum is close to that of a black body.

What does the spectrum of a black body look like? Max Planck found it in 1900 [@planck1901]. Volume Q1 derives it with the idea of the quantum, [[planck-law>]], and here we state it and use it. Take a black body at the temperature $T$. The power that it sends out per unit area of its surface, per unit wavelength and per unit solid angle is the spectral radiance
$$ B_\lambda(T) = \frac{2 h c^2}{\lambda^5} \, \frac{1}{e^{hc/(\lambda k_\mathrm{B} T)} - 1} , $$ {#eq:spc-planck}
with the Planck constant $h = \const{h}$, the speed of light $c$ and the Boltzmann constant $k_\mathrm{B} = \const{k_B}$. A flat surface sends $\pi B_\lambda$ per unit area and per unit wavelength into the half space in front of it. This is the measure of the curves below.

@fig:spc-planck-linear shows the curves for three temperatures. Each rises steeply from almost nothing at short wavelengths, reaches a peak and falls off slowly into the infrared. Heat the body, and two things happen: it sends out more at every wavelength, and its peak moves to a shorter wavelength. The rise is fast. At its peak, the body at $\qty{10000}{K}$ gives $(10000/3000)^5 = 412$ times as much as the body at $\qty{3000}{K}$ at its own peak.

::: figure fig:spc-planck-linear {fig=a1-05-planck-linear width=1 interactive=spc-planck}
The power that one square metre of a black body sends out per nanometre of wavelength, $\pi B_\lambda$, at 3000 K, 5800 K and 10 000 K, from @eq:spc-planck, on linear axes. The visible band is drawn as a strip of colour along the wavelength axis. The dots mark the peaks, at 966 nm, 500 nm and 290 nm. The curve of 10 000 K peaks 412 times higher than the curve of 3000 K, which is a thin line near the axis at this scale.
:::

So on linear axes the cool curve vanishes. A log scale on both axes shows all three at once, @fig:spc-planck-log. There the three curves have the same shape, shifted to the left and up as $T$ grows, and they never cross. On the long side each falls as $1/\lambda^4$, a straight line of slope $-4$.

::: figure fig:spc-planck-log {fig=a1-05-planck-log width=1}
The same three curves as @fig:spc-planck-linear, $\pi B_\lambda$ at 3000 K, 5800 K and 10 000 K, on log scales of both wavelength, from 100 nm to 100 µm, and power. The three curves have the same shape, shifted to shorter wavelengths and up as the temperature grows, and they never cross. The dots mark the peaks. The band of visible light is shaded.
:::

Why, then, does a cool body look orange and a hot one bluish? The eye sees only the visible slice of each curve. At $\qty{3000}{K}$ the curve rises across the slice, so red dominates and the light looks orange. At $\qty{5800}{K}$ the curve is nearly flat across the slice, and the light looks white. At $\qty{10000}{K}$ it falls across the slice, and the light looks bluish. This is the strip of @fig:spc-colour-temperature.

## Wien's law

The peak moves to shorter wavelengths as the temperature grows. Is there a rule for how far? Wilhelm Wien found one in 1893: the product of the wavelength of the peak and the temperature is the same for all black bodies [@wien1893]. Planck's law gives the value of this product.

::: derivation der:spc-wien (The peak of Planck's curve)
Write $x = hc/(\lambda k_\mathrm{B} T)$. Then $1/\lambda^5 = (k_\mathrm{B} T x / hc)^5$, and @eq:spc-planck becomes
$$ B_\lambda = \frac{2 k_\mathrm{B}^5 T^5}{h^4 c^3} \, \frac{x^5}{e^x - 1} . $$
At a fixed $T$ the peak is where $g(x) = x^5/(e^x - 1)$ is largest. Its derivative is zero where $5x^4(e^x - 1) = x^5 e^x$, that is where $x = 5(1 - e^{-x})$. Start with $x = 5$ and put each value back into the right side: the values settle at $x = 4.965$. The peak is thus at $hc/(\lambda_\mathrm{max} k_\mathrm{B} T) = 4.965$, and
$$ \lambda_\mathrm{max} T = \frac{hc}{4.965\,k_\mathrm{B}} = \const{b} . $$
:::

The result is Wien's displacement law, [[wien-displacement-law>]]:
$$ \lambda_\mathrm{max} T = b , \qquad b = \const{b} . $$ {#eq:spc-wien}
With $b$ in metre kelvin, a body at $\qty{1000}{K}$ peaks at $\qty{2.90}{\mu m}$, and a body at $\qty{10000}{K}$ at $\qty{290}{nm}$. Against $1/T$ the peak is a straight line through the origin, with the slope $b$, @fig:spc-wien-line. The law holds for a black body, and $\lambda_\mathrm{max}$ is the peak of the power per unit wavelength. A plot per unit frequency has its peak at another place, as Volume Q1 shows.

::: figure fig:spc-wien-line {fig=a1-05-wien-line width=0.8}
The wavelength of the peak, $\lambda_\mathrm{max}$, against $1/T$ for a black body, from @eq:spc-wien: a straight line through the origin with the slope $b$. The dots are a lamp filament at 2800 K, Betelgeuse at 3650 K, the Sun at 5772 K and Rigel at 12 000 K. The band of visible light is shaded; the peaks of Betelgeuse and of the filament lie in the infrared and that of Rigel in the ultraviolet.
:::

::: example ex:spc-sun-peak (The temperature of the Sun from its peak)
Take the surface of the Sun as a black body whose curve peaks at $\lambda_\mathrm{max} = \qty{502}{nm}$. Find its temperature.

By @eq:spc-wien,
$$ T = \frac{b}{\lambda_\mathrm{max}} = \frac{\const{b}}{\qty{502e-9}{m}} = \qty{5.77e3}{K} . $$
The peak lies in the green, in the middle of the visible band. Yet the Sun does not look green: its curve is nearly flat across the visible band, and the mixture of all colours looks white.
:::

::: example ex:spc-betelgeuse-rigel (Betelgeuse and Rigel)
Take the light of Betelgeuse to peak at $\qty{0.80}{\mu m}$ and that of Rigel at $\qty{0.24}{\mu m}$. These are round values, chosen to fit the temperatures that detailed studies of the two spectra give. Find the temperatures from Wien's law, and say where each peak lies.

By @eq:spc-wien, for Betelgeuse
$$ T = \frac{\const{b}}{\qty{0.80e-6}{m}} = \qty{3.6e3}{K} , $$
and for Rigel $T = \const{b}/\qty{0.24e-6}{m} = \qty{1.2e4}{K}$. Fits of the spectra to models of the outer layers of stars give $\qty{3650}{K}$ for Betelgeuse [@levesque2005] and $\qty{12000}{K}$ for Rigel [@przybilla2006]. The peak of Betelgeuse is in the near infrared, beyond the red end of the visible band. The peak of Rigel is in the ultraviolet, which the air absorbs (@sec:tel-across-spectrum), so it can only be measured from space.
:::

## The Stefan-Boltzmann law

Wien's law uses only the place of the peak, but the whole curve tells more. The area under a curve of $\pi B_\lambda$ is the total power that one square metre of the surface sends out, at all wavelengths. In @fig:spc-planck-linear this area grows fast with the temperature. How fast? Josef Stefan found in 1879, from measurements of hot bodies, that the power grows as the fourth power of the absolute temperature [@stefan1879]. Ludwig Boltzmann derived the law from thermodynamics in 1884 [@boltzmann1884]. The area under Planck's curve gives the same law with the constant, [[stefan-boltzmann-law>]]:
$$ M = \sigma T^4 , \qquad \sigma = \const{sigma} . $$ {#eq:spc-stefan}
Here $M$ is the power that one square metre of the surface of a black body at the temperature $T$ sends out. The law holds for a black body. A real surface sends out less, a fraction of $\sigma T^4$ that Volume Q1 calls its emissivity. @exr:spc-stefan-program checks the law by adding up the area under the curve with a short program.

On log scales the law is a straight line of slope 4, @fig:spc-stefan. Double the temperature, and the power per square metre grows $2^4 = 16$ times. Even a body at room temperature, $\qty{300}{K}$, sends out $\qty{459}{W}$ from each square metre, all of it in the infrared. At the other end, each square metre of Rigel sends out $(12000/3650)^4 = 117$ times as much as a square metre of Betelgeuse.

::: figure fig:spc-stefan {fig=a1-05-stefan width=0.8}
The power that one square metre of a black body sends out, $M = \sigma T^4$ from @eq:spc-stefan, against the temperature, on log scales of both. The line has the slope 4: ten times the temperature gives $10^4$ times the power. The dots mark a body at room temperature (300 K), a stove ring (800 K), a lamp filament (2800 K), Betelgeuse (3650 K), the Sun (5772 K) and Rigel (12 000 K).
:::

::: example ex:spc-sun-power (The power of one square metre of the Sun)
Find the power that one square metre of the surface of the Sun sends out, taken as a black body at $\qty{5772}{K}$. Multiply by the area of the surface, with the radius $R_\odot = \const{R_sun}$, and compare with the luminosity of the Sun.

By @eq:spc-stefan,
$$ M = \sigma T^4 = \const{sigma} \times (\qty{5772}{K})^4 = \qty{6.294e7}{W/m^2} . $$
Each square metre sends out about 63 megawatts. The surface has the area $4\pi R_\odot^2 = \qty{6.082e18}{m^2}$, so the whole Sun sends out $\qty{6.294e7}{W/m^2} \times \qty{6.082e18}{m^2} = \qty{3.828e26}{W}$. This is the luminosity of the Sun of Chapter 4, $\qty{3.828e26}{W}$ [@prsa2016]. The two agree to four figures because the value $\qty{5772}{K}$ is defined from the luminosity and the radius, as the next part shows.
:::

## The temperature of the surface of the Sun

Is the Sun a black body? It is close to one, but not equal to one. @fig:spc-sun-am0 sets the measured spectrum of sunlight above the air against the curve of a black body. That body is at $\qty{5772}{K}$, has the size of the Sun and is seen from $\qty{1}{au}$. The two agree well in the red and the infrared. In the ultraviolet, though, the Sun sends out less, and in the blue more. Many dark lines cut into the measured curve, most of them in the blue and violet, and @sec:spc-sun-lines reads them.

::: figure fig:spc-sun-am0 {fig=a1-05-sun-am0 width=1}
The spectrum of sunlight above the air at 1 au, per micrometre of wavelength, from 0.2 µm to 2.5 µm, from the standard table ASTM E-490 [@astm2000]. The dashed curve is the spectrum of a black body at 5772 K of the radius of the Sun, at the same distance. The visible band is drawn as a strip of colour along the wavelength axis. The measured curve is jagged with dark lines and has its highest point at 0.4505 µm. The black body peaks at 0.502 µm.
:::

So can its peak give its temperature? The highest point of the measured spectrum is at $\qty{0.4505}{\mu m}$ [@astm2000]. Wien's law turns it into $\const{b}/\qty{0.4505e-6}{m} = \qty{6432}{K}$, far above $\qty{5772}{K}$. The peak falls where the dark lines and the layers of the Sun at different depths change the curve most. For a real star, a peak is a rough thermometer.

The total power is a better one. Above the air, sunlight brings $F = \qty{1361}{W/m^2}$ to the Earth [@kopp2011], and from it Chapter 4 found the luminosity of the Sun (@eq:tel-luminosity). Divide the luminosity by the area of the surface of the Sun, and it gives $M$. Then @eq:spc-stefan gives $T = \qty{5772}{K}$, @exr:spc-sun-from-flux. The temperature of the black body that sends out the same power per square metre as a star is the [[effective-temperature>]] of the star. For the Sun it is $\qty{5772}{K}$, the value that the IAU fixed in 2015 [@prsa2016].

::: check chk:spc-blackbody
1. One hot body glows dull red, and another yellow-white. Which is hotter?
2. A black body has its peak at $\qty{1.0}{\mu m}$. Find its temperature.
3. The temperature of a black body doubles. By what factor does the power from each square metre grow, and by what factor does the wavelength of the peak change?
4. Can a telescope on the ground measure the peak of the spectrum of Rigel? Why?
5. Why is the effective temperature of the Sun found from its total power, and not from the highest point of its measured spectrum?
:::
