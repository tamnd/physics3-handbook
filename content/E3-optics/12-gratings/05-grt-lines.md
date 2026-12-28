---
title: Reading lines
---

A calibrated spectrometer turns a photo into a list of wavelengths. Each atom gives light only at its own wavelengths, the lines of A1 (@sec:spc-lines). So the list tells which atoms are in a lamp, or in the outer layers of the Sun. But a line in the photo is not the line that the atoms give. This section asks what the instrument does to a line, bright or dark. It reads the lines of four lamps, the two D lines and the dark D lines of the Sun. It ends with a question that every table of lines must answer: are its wavelengths in air or in vacuum?

## Lamps and their lines

How wide is a line of a lamp? The atoms of a lamp move at some hundreds of metres per second. A speed of \qty{400}{m/s} shifts a wavelength by the Doppler effect, by the fraction $v/c = 1.3 \times 10^{-6}$. At \qty{589}{nm} that is \qty{0.0008}{nm}. So the lines of a low-pressure lamp are about a thousandth of a nanometre wide. The spectrometer of @sec:grt-spectrometer blurs each line over about \qty{0.3}{nm}. Every bright line in its photo is therefore a picture of the instrument, not of the atoms. Its shape is the image of the slit, blurred by the pupil and cut into pixels. Only its centre and its area belong to the atoms.

@fig:grt-lamp-lines shows the lines of four lamps from the NIST database [@kramida2026]. Hydrogen gives the Balmer lines H$\alpha$ at \qty{656.279}{nm}, H$\beta$ at \qty{486.135}{nm} and two more in the violet. Helium gives a yellow line at \qty{587.562}{nm}, a red one at \qty{667.815}{nm}, and others in the green and the blue. Sodium gives the two D lines. Mercury gives the violet, blue, green and yellow lines of a fluorescent lamp.

::: figure fig:grt-lamp-lines {fig=e3-12-lamp-lines width=1}
The lines of hydrogen, helium, sodium and mercury from \qty{380}{nm} to \qty{700}{nm} in air, from the NIST database [@kramida2026]. Each line is a stick whose height is its intensity, relative within each lamp only. The insets show three close pairs, each recorded with lines \qty{1}{nm} wide and with lines \qty{0.25}{nm} wide: the yellow pair of mercury, the D lines, and the helium line beside D2.
:::

The close pairs show which lines need the better instrument. The yellow lines of mercury lie \qty{2.106}{nm} apart, so even lines \qty{1}{nm} wide show them as two. The helium line lies \qty{1.433}{nm} below D2. So both instruments tell a helium lamp from a sodium lamp. The D lines, \qty{0.597}{nm} apart, need the narrower lines of @sec:grt-spectrometer.

A fluorescent lamp shows the lines of mercury on top of broad bands. The mercury inside the tube gives most of its light in the ultraviolet. A coat of phosphor on the inside of the glass turns this into visible light, with bands many nanometres wide. The lines of mercury pass through the coat, so they show as sharp peaks on the bands (@sec:spc-dvd-lab). Only the sharp peaks serve as known lines for a calibration. The centre of a broad band depends on the phosphor, so it is not a fixed mark.

## The two D lines

Why does sodium give two lines and not one? Its outer electron jumps from the level 3p to the level 3s. The level 3p is split in two by a small magnetic energy, between the spin of the electron and its motion about the nucleus. Volume Q2 derives it. The two upper levels lie \qty{2.13e-3}{eV} apart, so the D lines differ in $1/\lambda$ by \qty{17.2}{cm^{-1}}. D2 comes from the upper level, with four states, and D1 from the lower one, with two. In a hot lamp each state is about equally filled. That is why D2 is about twice as bright as D1, as NIST lists them [@kramida2026].

Not every yellow lamp shows the two lines. A low-pressure sodium lamp gives a deep yellow light and narrow D lines. They are now rare in streets. A high-pressure sodium lamp gives a golden white light with a broad band. The pressure widens the D lines over many nanometres, and the cooler sodium near the wall of the lamp absorbs their middle [@nijdam2022]. Such a lamp shows a dark gap near \qty{589}{nm} and no doublet (@sec:spc-dvd-lab). A pinch of salt in a gas flame gives the D lines too, but faint and flickering. The lab of @sec:grt-dvd-lab uses the dark D lines of sunlight instead.

## Dark lines through an instrument

What does the spectrometer do to a dark line? A dark line of the Sun is a dip in a bright band, not a narrow peak. In the Kitt Peak atlas the core of D2 falls to 0.045 of the continuum, and that of D1 to 0.053 [@kurucz2005]. That atlas was measured with a resolving power above $300\,000$. Through a spectrometer each wavelength is spread over the width of the instrument. So the photo shows the true spectrum convolved with the shape of a line of the instrument (@sec:fop-convolution).

Convolution keeps the area of a dip, because the shape it smooths with has the area 1. The area of a dip, counted in units of the continuum, is called its equivalent width. It is the width of a black line that would take out the same light. From \qty{588.0}{nm} to \qty{590.6}{nm}, over both D lines, it is \qty{0.236}{nm} in the atlas (@fig:grt-solar-d). That window also holds the wide wings of the D lines and weak lines beside them, so the two lines by themselves have less. The spectrometer of @sec:grt-spectrometer keeps the area, at \qty{0.233}{nm}. But D2 now dips only to 0.71 of the continuum, D1 to 0.76, and the middle between them stays at 0.92. A spectrometer with lines \qty{1}{nm} wide merges the two into one shallow dip, near 0.84.

::: figure fig:grt-solar-d {fig=e3-12-solar-d width=1}
The D lines of the Sun from \qty{588.5}{nm} to \qty{590.2}{nm} in air. (a) The Kitt Peak atlas at its full step [@kurucz2005], with the NIST wavelengths of D2 and D1 [@kramida2026]. (b) The same light, computed through a spectrometer with lines about \qty{0.24}{nm} wide, as in @ex:grt-phone-dispersion: two shallow dips. (c) Through lines about \qty{1}{nm} wide, as in A1: one dip. The shaded area, the equivalent width, is nearly the same in all three.
:::

So a dark line never looks as dark through a small instrument as it is. A shallow dip does not mean that the Sun has little sodium. Only the area carries that, and only a model of the outer layers of the Sun turns it into a count of atoms (@sec:spc-sun-lines).

The centres of the dips also agree with the laboratory. In the atlas, the cores of K, H, H$\delta$, H$\beta$, b, E, D and H$\alpha$ lie within \qty{0.006}{nm} of their NIST wavelengths [@kurucz2005; @kramida2026]. The band B near \qty{687}{nm} is different. It comes from the oxygen of the Earth's air, not from the Sun.

## Air and vacuum

Which wavelength does the grating measure? The phase step of @eq:grt-phase-step counts the path between two slits in wavelengths. The path runs through the air around the grating, so the wavelength is the one in air. A spectrometer calibrated on wavelengths in air therefore gives wavelengths in air. This is why NIST lists the visible lines in air, and so does this chapter. The energy of a photon needs the wavelength in vacuum, which is the wavelength in air times the refractive index of air (@sec:spc-lines).

The index of air depends on the wavelength. Edlén fitted it for standard dry air at \qty{15}{°C} [@edlen1966], and Q1 gives his fit (@eq:bhr-edlen). It also depends on the density of the air. On a warm day $n_\mathrm{air} - 1$ is a few percent smaller, which moves the D lines by less than \qty{0.01}{nm}. A phone spectrometer reads \qty{0.15}{nm} per pixel. So for it the air of the room and standard air are the same.

::: example ex:grt-balmer-vacuum (H-alpha and H-beta in vacuum)
NIST gives H$\alpha$ at \qty{656.279}{nm} and H$\beta$ at \qty{486.135}{nm} in standard air [@kramida2026]. Find their wavelengths in vacuum with @eq:bhr-edlen. Check the ratio of the two against Balmer's formula.

*Estimate.* In the visible $n_\mathrm{air} - 1$ is about $2.8 \times 10^{-4}$. So each line is longer in vacuum by about \qty{0.18}{nm} and \qty{0.14}{nm}.

*Solution.* @eq:bhr-edlen needs $\sigma = 1/\lambda_\mathrm{vac}$, which is what we seek. So start with $\sigma$ from the wavelength in air, and repeat once. For H$\alpha$, $\sigma^2 = \qty{2.3218}{\micro m^{-2}}$ gives $(n_\mathrm{air} - 1) \times 10^8 = 8342.13 + 18844.48 + 437.34 = 27623.95$. So $\lambda_\mathrm{vac} = 1.00027624 \times \qty{656.279}{nm} = \qty{656.460}{nm}$. The second round, with $\sigma^2 = \qty{2.3205}{\micro m^{-2}}$, gives 27623.75. That changes $\lambda_\mathrm{vac}$ by less than \qty{0.0001}{nm}. For H$\beta$ the same steps give $n_\mathrm{air} - 1 = 2.7934 \times 10^{-4}$ and $\lambda_\mathrm{vac} = \qty{486.271}{nm}$. The air shortens the two lines by \qty{0.181}{nm} and \qty{0.136}{nm}.

*Check.* Balmer's formula gives the ratio of the wavelengths $(1/4 - 1/9)/(1/4 - 1/16) = 20/27 = 0.740741$, for wavelengths in vacuum. The results give $486.271/656.460 = 0.740747$. The difference is $6 \times 10^{-6}$, or \qty{0.004}{nm} at H$\beta$, inside the uncertainty of \qty{0.005}{nm} that NIST gives for H$\beta$.
:::

::: check chk:grt-lines
1. The lines of a low-pressure lamp are about \qty{0.001}{nm} wide. Why does a phone spectrometer show them about \qty{0.24}{nm} wide?
2. Can a spectrometer with lines \qty{1}{nm} wide tell the helium line at \qty{587.562}{nm} from D2? And one with lines \qty{0.25}{nm} wide?
3. Why does a high-pressure sodium lamp not show the two D lines?
4. Through a spectrometer the dip of D2 falls only to 0.71 of the continuum. What stays the same as in the atlas?
:::
