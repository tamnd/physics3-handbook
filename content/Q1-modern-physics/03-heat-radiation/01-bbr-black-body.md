---
title: Black bodies and cavities
---

A stove plate at $\qty{800}{K}$ glows dull red, and a lamp filament at $\qty{2800}{K}$ glows yellow-white. Your hand glows too, but at room temperature its light is in the infrared, so you do not see it. Every body sends out light because it is warm. So what does this light depend on, the material or only the temperature? We start with the black body, the body that sends out the most light that a body at a given temperature can send. Then we show that the light in a closed hot cavity is the light of a black body. Last, we define the measure of that light, the spectral radiance.

## Absorption and emission

Light of the frequency $\nu$ falls on a surface. A part of it is absorbed, a part is reflected and a part goes through. The **absorptance** $\alpha_\nu$ is the part that is absorbed, a number from 0 to 1. It depends on the frequency. A sheet of window glass has $\alpha_\nu$ near 0 for visible light, so you see through it. For infrared light of $\qty{10}{\micro m}$ the same glass has an absorptance near 1, and it is dark.

A **black body** absorbs all the light that falls on it, at every frequency and from every direction: $\alpha_\nu = 1$ for all $\nu$. No real surface is a perfect black body. Soot and black paint come close, with $\alpha_\nu$ near 0.95 in the visible and the near infrared. A polished metal is far from it, with $\alpha_\nu$ near 0.05 in the infrared.

The body also sends out light of its own, its thermal emission. The emission at the frequency $\nu$ depends on the body and on its temperature. In 1859 Kirchhoff found that the emission and the absorption of a body are tied together. The experiment below shows how.

::: experiment xp:bbr-sodium-lines (The dark lines of sodium)
In 1859 Gustav Kirchhoff and Robert Bunsen worked in Heidelberg. They sent sunlight through the flame of a burner with salt in it, and then through a prism [@kirchhoff1860]. A flame with sodium sends out bright yellow light at two wavelengths near $\qty{589}{nm}$. The spectrum of the Sun has two dark lines at the same place. When the flame was in the path of the sunlight, the dark lines became darker. Then they sent the light of a hot lime cylinder through the flame. The lime was hotter than the flame, and its light by itself had no dark lines. After the flame, two dark lines appeared at the same place. The flame absorbs the same wavelengths that it emits.
:::

## Kirchhoff's law

Why does the flame absorb the same wavelengths that it emits? Kirchhoff found the answer in the second law of thermodynamics. Put a body inside a closed cavity whose walls are at the temperature $T$, @fig:bbr-kirchhoff. After some time the body and the radiation are in equilibrium at $T$. Chapter 1 showed that the radiation in the cavity then depends only on $T$, not on the walls (@sec:cri-cavity). Let this radiation fall on each part of the body with the spectral radiance $B_\nu(T)$. We define this measure of light later in this section.

::: figure fig:bbr-kirchhoff {fig=q1-03-kirchhoff width=0.8 alt="A rectangle with thick walls labelled walls at T encloses a grey disc labelled body. Three arrows touch the disc: one comes in from the upper left, labelled B nu; one goes out to the upper right, labelled 1 minus alpha nu, times B nu; one goes out to the right, labelled e nu."}
A body inside a cavity at the temperature $T$. At each frequency, the body absorbs the part $\alpha_\nu$ of the radiation $B_\nu$ that falls on it and reflects the rest. In equilibrium it must send out as much as it absorbs, so its emission $e_\nu$ is $\alpha_\nu B_\nu$.
:::

The body absorbs $\alpha_\nu B_\nu$ and reflects $(1 - \alpha_\nu)B_\nu$. In equilibrium the light that leaves the body must equal the light that falls on it, at each frequency. Suppose the body sent out more than it took in at some frequency. Then a filter that passes only that frequency could carry energy from the body to a second body at the same temperature, with no work. The second law forbids that. So the light that leaves the body, the reflected part plus the emitted part $e_\nu$, equals $B_\nu$, and

$$
e_\nu = \alpha_\nu B_\nu(T).
$$ {#eq:bbr-kirchhoff}

This result is **Kirchhoff's law of thermal radiation**.

::: law law:bbr-kirchhoff (Kirchhoff's law of thermal radiation) {evidence=xp:bbr-sodium-lines lean="none: a law of thermodynamics with an empirical test; the Lean list of Q1 does not include it"}
Let the matter of a body be in thermal equilibrium at the temperature $T$. Then at each frequency, direction and polarization the body sends out the radiance $e_\nu = \alpha_\nu B_\nu(T)$. Here $\alpha_\nu$ is its absorptance at the same frequency, direction and polarization, and $B_\nu(T)$ is the radiance of a black body at $T$. The law holds for the thermal emission of the body also when its surroundings are not at $T$. It does not hold for light that is not thermal, as the light of a laser, of an LED or of a fluorescent material.
:::

Three facts follow. First, a black body, $\alpha_\nu = 1$, sends out $B_\nu(T)$, the most that any body at $T$ can send out at any frequency. Second, the ratio $e_\nu/B_\nu$ of a real surface is its **emissivity** $\varepsilon_\nu$, and it equals its absorptance. So a good absorber is a good emitter, and a good mirror is a poor emitter. Third, $B_\nu(T)$ is one function of $\nu$ and $T$, the same for every black body. To find this function is the problem of this chapter.

::: example ex:bbr-leslie-cube (Two faces of one hot can)
A metal can full of hot water has one face painted black, with $\varepsilon = 0.95$ in the infrared, and one face polished, with $\varepsilon = 0.05$. Both faces are at the same temperature. Which face sends out more heat radiation, and by what factor?

By Kirchhoff's law each face sends out $\varepsilon$ times the radiation of a black body at the same temperature. The ratio is $0.95/0.05 = 19$. A hand held near the black face feels warmer. This is the experiment of John Leslie in 1804, with a cube of hot water and faces of different surfaces. The rule assumes that $\varepsilon$ is about the same over the infrared band in which the can radiates.
:::

## A hole in a cavity

No paint is perfectly black, but a hole comes close. A small hole in the wall of a closed cavity is the best black body that we can make. Light that enters the hole hits the inside wall, @fig:bbr-cavity-hole. At each hit the wall absorbs the part $\alpha$ and reflects the rest to another part of the wall. Only a small part of the reflected light finds the hole again.

::: figure fig:bbr-cavity-hole {fig=q1-03-cavity-hole width=0.8 alt="A circle with a small gap on its left side is a cavity with a hole. A ray comes in from the left through the hole and goes from wall to wall inside as a chain of five straight segments, with a dot at each of the four reflections. The first two segments are thick and red, the third is thin and red, and the last two are thin and grey. A label says: at each reflection, the wall absorbs a part. A second label at the hole says hole."}
A ray enters a cavity through a small hole. At each reflection the wall absorbs a part of the light, so little of the light finds the hole again.
:::

::: derivation der:bbr-hole (The absorptance of a hole)
Let the walls absorb the part $\alpha$ at each hit and reflect the rest in all directions. Let the hole take up the part $f$ of the inside surface. Then reflected light reaches the hole with the probability $f$ and the wall with the probability $1 - f$. Light that enters is reflected for the first time with the probability $1 - \alpha$. To leave after the $n$th reflection, it is reflected $n$ times and misses the hole $n - 1$ times. So it leaves then with the probability $(1 - \alpha)^n(1 - f)^{n-1}f$. The sum over $n$ is a geometric series, and the part that leaves is

$$
P_\mathrm{out} = \frac{(1 - \alpha)f}{1 - (1 - \alpha)(1 - f)}.
$$ {#eq:bbr-hole}

The absorptance of the hole is $1 - P_\mathrm{out}$.
:::

With walls of $\alpha = 0.5$, a grey paint, and a hole of $f = 0.01$, @eq:bbr-hole gives $P_\mathrm{out} = 0.0099$. So the hole has the absorptance $0.990$, much blacker than the paint. With $f = 0.001$ it is $0.999$. With bright metal walls, $\alpha = 0.1$, and $f = 0.01$, it is still $0.917$. The formula assumes that the walls reflect light in all directions. A polished cavity can send a ray straight back through the hole.

By Kirchhoff's law the hole then also sends out nearly $B_\nu(T)$, the light of a black body at the temperature of the walls. In 1895 Otto Lummer and Wilhelm Wien proposed a black body for measurements. It was a closed hollow body with a uniform temperature and a small hole [@lummer1895]. All the measurements of 1900 in this chapter used such cavities, and the standards of radiation in laboratories today are of the same kind. The hole of a kiln, a pupil of an eye and the opening of a long cave look black for the same reason.

## Spectral radiance

Kirchhoff's law needs a measure of light at one frequency and in one direction. But the light that leaves a surface goes into many directions and covers many frequencies. So we fix all of them at once. Take a small part $\mathrm{d}A$ of the surface and a direction at the angle $\theta$ from its normal. Around this direction take a small cone of directions with the solid angle $\mathrm{d}\Omega$. Then take a band of frequencies of the width $\mathrm{d}\nu$, @fig:bbr-radiance. The power that leaves $\mathrm{d}A$ into the cone and the band is

$$
\mathrm{d}P = B_\nu \cos\theta\,\mathrm{d}A\,\mathrm{d}\Omega\,\mathrm{d}\nu.
$$ {#eq:bbr-radiance}

::: figure fig:bbr-radiance {fig=q1-03-radiance width=0.8 alt="A short thick horizontal segment labelled d A lies on a grey band, the surface. A vertical arrow from its middle is the normal n. A thin cone, two red lines, leaves the middle of the segment toward the upper right, labelled d Omega; an arc labelled theta marks the angle between the normal and the cone. A dashed segment crosses the cone at a right angle to it, labelled d A cos theta: the area seen along the cone."}
The geometry of the spectral radiance. The surface $\mathrm{d}A$ sends light into the small cone $\mathrm{d}\Omega$ at the angle $\theta$ from the normal $\boldsymbol{n}$. Seen along the cone, the surface has the area $\mathrm{d}A\cos\theta$.
:::

The function $B_\nu$ is the **spectral radiance** per unit frequency, in $\unit{W m^-2 sr^-1 Hz^-1}$. The factor $\cos\theta$ is the area of $\mathrm{d}A$ as seen from the direction $\theta$. For a black body $B_\nu$ does not depend on the direction. So a hot black ball looks like a flat disc, equally bright to the edge. The Sun nearly does this, but its edge is somewhat darker than its centre.

Two other measures follow from $B_\nu$. The first is the power per unit area and per unit frequency that a black surface sends into the whole half space above it. It is the integral of $B_\nu\cos\theta$ over the half space. With $\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$, the integral of $\cos\theta$ is $\pi$, so the spectral **exitance** is $M_\nu = \pi B_\nu$.

The second links the radiance to the energy inside a cavity. The radiation there has the energy $u_\nu$ per unit volume per unit frequency (@eq:cri-rayleigh-jeans). It moves with the speed $c$, equally in all directions, so the part $\mathrm{d}\Omega/(4\pi)$ of it moves inside the cone $\mathrm{d}\Omega$. Take the energy that crosses $\mathrm{d}A$ in the cone in the time $\mathrm{d}t$. It fills a slanted cylinder of the base $\mathrm{d}A$ and the length $c\,\mathrm{d}t$, whose volume is $c\,\mathrm{d}t\cos\theta\,\mathrm{d}A$. This energy, $u_\nu(\mathrm{d}\Omega/4\pi)\,c\,\mathrm{d}t\cos\theta\,\mathrm{d}A\,\mathrm{d}\nu$, equals $\mathrm{d}P\,\mathrm{d}t$ from @eq:bbr-radiance, and

$$
B_\nu = \frac{c}{4\pi}\,u_\nu.
$$ {#eq:bbr-b-u}

This is the relation that Chapter 1 used for @eq:cri-rj-radiance. It holds for radiation that is the same in all directions, as the radiation in a closed cavity in equilibrium.

## Per unit wavelength

Many instruments spread light by its wavelength, so many tables give the radiance per unit wavelength, $B_\lambda$, in $\unit{W m^-2 sr^-1 m^-1}$. The two functions describe the same light. The power in a band is the same whether you give the band by its frequencies or by its wavelengths, so $B_\lambda\,|\mathrm{d}\lambda| = B_\nu\,|\mathrm{d}\nu|$. With $\nu = c/\lambda$, $|\mathrm{d}\nu/\mathrm{d}\lambda| = c/\lambda^2$, and

$$
B_\lambda = \frac{c}{\lambda^2}\,B_\nu.
$$ {#eq:bbr-jacobian}

The factor $c/\lambda^2$ is the Jacobian of the change of variable. It is not a constant: a band of $\qty{50}{THz}$ is $\qty{168}{nm}$ wide near $\qty{1000}{nm}$ and only $\qty{36}{nm}$ wide near $\qty{460}{nm}$, @fig:bbr-jacobian. So $B_\lambda$ and $B_\nu$ are not the same curve with a new axis. They have different shapes, and the next section shows that they have their peaks at different places.

::: figure fig:bbr-jacobian {fig=q1-03-jacobian width=0.8 alt="A plot of wavelength in nm, from 300 to 1200, against frequency in THz, from 250 to 800, with the falling curve lambda equals c over nu. Two vertical strips of the same width, 50 THz, stand at 300 and 650 THz. Horizontal bands carry each strip to the wavelength axis: the strip at 300 THz becomes a band about 168 nm wide, near 1000 nm, and the strip at 650 THz a band about 36 nm wide, near 460 nm."}
Two bands of the same width in frequency, $\qty{50}{THz}$, carried to the wavelength axis by $\lambda = c/\nu$. The band at $\qty{300}{THz}$ becomes a band about 4.7 times wider than the band at $\qty{650}{THz}$, because $|\mathrm{d}\lambda/\mathrm{d}\nu| = c/\nu^2$.
:::

::: example ex:bbr-e490-per-hz (Sunlight per hertz)
The standard spectrum of sunlight above the air, ASTM E-490, gives the irradiance $E_\lambda = \qty{1857}{W m^-2 \micro m^-1}$ at $\lambda = \qty{500.5}{nm}$ [@astm2000]. Find the irradiance per unit frequency, $E_\nu$, at the same point.

The irradiance is the power per unit area on a surface, and it changes with the variable as $B$ does. In SI units, $E_\lambda = \qty{1.857e9}{W/m^3}$. By @eq:bbr-jacobian, $E_\nu = E_\lambda\lambda^2/c = \qty{1.857e9}{W/m^3} \times (\qty{500.5e-9}{m})^2/\const{c} = \qty{1.552e-12}{W m^-2 Hz^-1}$. The number is small because a hertz is a narrow band. Near $\qty{500}{nm}$ a band of $\qty{1}{\micro m}$ would hold $\qty{1.2e15}{Hz}$, if the factor stayed the same.
:::

::: check chk:bbr-black-body
1. A surface reflects 30 percent of the light of a given frequency and lets none through. What is its emissivity at that frequency?
2. Why does a small hole in a box painted grey inside look blacker than the paint?
3. A spectrum per unit wavelength has the value $B_\lambda$ at $\qty{1}{\micro m}$. What is $B_\nu$ at the same point?
:::
