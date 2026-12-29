---
title: "Lab: the dispersion of a water prism"
---

How well can a kitchen measure the index of water at four colours? This lab fills a hollow prism of microscope slides with water and puts it between the collimator of Chapter 12 and a phone. The phone reads the directions of the lines of mercury, with and without the prism. Their difference is the angle of minimum deviation, and @eq:rfr-min-deviation turns it into the index. The fit of @eq:lim-straight then gives the strength and the resonance of water.

## The design

A hollow prism with an apex angle $A = 60°$ needs three walls. Three microscope slides of $75 \times \qty{25}{mm}$ stand on their long edges and form an equilateral triangle (@fig:lim-lab-setup). Water at \qty{20}{°C} then has $\delta_\mathrm{m} = 23.71°$ at \qty{546.07}{nm} and $24.35°$ at \qty{404.66}{nm}. Filled \qty{20}{mm} deep, the prism holds \qty{49}{mL}. Each wall is a flat plate with parallel faces, so it shifts a ray sideways but does not turn it. Only the water bends the light. A wall whose faces meet at an angle of one minute of arc would turn the ray by half a minute, $0.009°$, which is small next to the other errors.

The collimator is the outer tube of the lab of Chapter 12, with its lens of reading glasses and the slit in its focal plane (@lab:grt-dvd-spectrometer). Here it has no DVD. A card with a round hole \qty{12}{mm} across closes the lens end, so that the beam fits into the water below its curved surface. Each line of the lamp leaves the lens as a parallel beam. The phone, focused at infinity, photographs the slit as a thin line, and its pixel gives the direction of the beam by $\tan\psi = (x - x_0)/f$.

The colours spread little. From \qty{435.83}{nm} to \qty{579.07}{nm} the deviation changes by $0.532°$, or 28 pixels of the phone of Chapter 4. The slit, \qty{0.1}{mm} wide at \qty{333}{mm}, has an image 0.9 pixels wide. The two yellow lines of mercury lie only 0.3 pixels apart, so they merge into one line. Read it at their mean, \qty{578.0}{nm}. The error of this is less than $0.003°$.

Where does the uncertainty come from? A change of $\delta_\mathrm{m}$ by $1°$ changes $n$ by 0.0130. A change of $A$ by $1°$ changes it by $-0.0072$. So each source of error can be put in units of the index.

- The apex angle. A photo of the prism from above, with a ruler, gives $A$ to about $\pm 0.2°$. That is $\pm 0.0014$ in $n$, the largest error. It moves every colour by almost the same amount.
- The focal length $f$ in pixels. A metre rule \qty{3.000}{m} away gives $f$ to about \qty{0.3}{\%}, so $\delta_\mathrm{m}$ to $0.07°$. That is $\pm 0.0009$ in $n$, again almost the same for every colour.
- The temperature. Water loses $1.0 \times 10^{-4}$ in its index for each kelvin, from the fits of Daimon and Masumura at four temperatures [@daimon2007]. Read the temperature of the water to \qty{1}{K}.
- The pixel. A reading to 0.3 pixels in each of two photos gives $\pm 0.0001$.
- Minimum deviation. A prism turned $1°$ away from it raises $\delta_\mathrm{m}$ by $0.009°$, or $1.2 \times 10^{-4}$ in $n$. A prism set for the green line is within $0.001°$ of the minimum for the other lines too.

Together these give about $\pm 0.0017$ for the index at one colour. The difference of two colours is far better, because the first two errors cancel in it.

::: figure fig:lim-lab-setup {fig=e3-13-lab-setup width=1}
The water prism lab seen from above, not to scale. The slit at the far end of the tube lies in the focal plane of the lens, \qty{333}{mm} away, and a card with a hole \qty{12}{mm} across closes the lens end. The hollow prism of three slides stands on a thin book, with the beam in the middle of the water. The phone stands at position 1 for the photo of the slit without the prism. For the photo through the prism it slides along the ruler to position 2, without turning. The deviation $\delta_\mathrm{m}$ is the angle between the two beams. The phone points about $12°$ off the axis of the tube, so that both beams fall inside its field.
:::

## The lab

::: lab lab:lim-prism-dispersion (The dispersion of a water prism) {kind=home kit=phone}
*Goal.* Measure the index of water at four lines of mercury with a hollow prism and a phone, and find the strength and the resonance of the one-term model.

*Kit.* The outer tube of Chapter 12 with its lens and slit, or a new one made the same way. Three new microscope slides, $75 \times \qty{25}{mm}$, and a flat piece of clear plastic about $10 \times \qty{10}{cm}$ from a food box. Clear aquarium silicone or a hot glue gun. A card, a ruler of \qty{30}{cm}, a metre rule and a tape measure. A compact fluorescent lamp in its fitting. A kitchen thermometer, a measuring jug and tap water that has stood for an hour. A thin book or a stack of cards, and some card to fold. A phone whose camera app can lock the focus, a photo editor that shows the pointer in pixels, and a spreadsheet.

*Set-up.*

1. Clean the slides. Stand them on their long edges on the plastic, as an equilateral triangle, with their ends touching. Seal the three corners and the bottom edges on the outside with silicone or hot glue. Let silicone set for a day.
2. Photograph the empty prism from straight above, with the ruler beside it. In the photo, read the corners of the inner faces of the two walls that the light will cross, and find the angle $A$ between them. Do it three times, and take the mean.
3. Close the lens end of the tube with a card with a hole \qty{12}{mm} across. Lay the tube on the table and tape it down. Aim the slit at the lamp, about \qty{0.3}{m} away.
4. Tape the ruler to the table across the end of the tube, \qty{15}{cm} from the lens. Turn it so that it lies square to a line $12°$ off the axis of the tube, towards the side to which the prism bends the light. Stand the phone on its edge with its screen against a small box, so that its camera looks along that line. The box slides along the ruler and keeps the phone at the same angle.
5. Bring the beam, the water and the camera to one height. Measure the height of the middle of the lens above the table: for a tube that fits a lens \qty{5}{cm} wide it is about \qty{2.5}{cm}. The middle of the beam must lie \qty{10}{mm} above the floor of the prism, so that \qty{4}{mm} of water lie above and below the beam of \qty{12}{mm}. So the prism needs a thin book or a stack of cards that lifts its floor to about \qty{1.4}{cm}. Stand the phone on the long edge nearer its camera, which puts the camera about \qty{1}{cm} up. Raise it on a pad of folded card that slides with the box, until the camera is as high as the middle of the lens.
6. Lock the focus at infinity, as in Chapter 12. Turn off the flash and HDR, and set the zoom to 1×.
7. Calibrate $f$ in pixels. Stand the metre rule \qty{3.000}{m} in front of the phone, square to its axis, and take a photo. Divide 3.000 by 1.000, and multiply by the number of pixels between the ends of the rule. The pixel of the axis $x_0$ is the middle of the row.

*Steps.*

1. Slide the phone to position 1, where the beam from the lens enters its camera. Take three photos of the slit. Read the pixel $x_\mathrm{s}$ of the slit with @eq:grt-lab-top.
2. Pour \qty{49}{mL} of water into the prism. Set it on its thin book between the tube and the ruler, so that the beam passes through the middle of the water. Read the temperature of the water.
3. Slide the phone to position 2, where the bent beam enters its camera. The lamp shows more lines than the five of mercury, among them the red line of its phosphor near \qty{611}{nm}. Measure only the lines of mercury, whose wavelengths are known to a few thousandths of a nanometre [@kramida2026]. Find the green line at \qty{546.07}{nm} on the screen.
4. Watch the green line on the screen of the phone, from behind the phone. Turn the prism slowly on its book with one finger on a corner of its base, your hand at the side, out of the beam and clear of the camera. The line moves, stops, and turns back. Leave the prism where it stops. That is minimum deviation.
5. Take three photos. Read the pixels of the violet line at \qty{404.66}{nm}, the blue line at \qty{435.83}{nm}, the green line, and the merged yellow line at \qty{578.0}{nm}.
6. Read the temperature again. Then lift the prism away, slide the phone back to position 1, and photograph the slit. If it moved by more than half a pixel, the phone turned, and you must start again.

*Analysis.*

1. Find $\psi_\mathrm{s}$ of the slit and $\psi$ of each line from $\tan\psi = (x - x_0)/f$. The deviation is $\delta_\mathrm{m} = \psi - \psi_\mathrm{s}$.
2. Find $n$ from @eq:rfr-min-deviation with your $A$. This is the index relative to air, as is every index of glass in a catalogue.
3. For a reference, divide the index of water at \qty{20}{°C} [@daimon2007] by 1.00027, the index of air. Subtract $1.0 \times 10^{-4}$ for each kelvin above \qty{20}{°C}.
4. Plot $1/(n^2 - 1)$ against $1/\lambda^2$, with $\lambda$ in vacuum, which is $1.00028$ times the wavelength in air. Fit a straight line, and find $B$ and $\lambda_0$ as in @ex:lim-bk7-resonance.

*A sample record.* The readings below are simulated, not measured. They come from a prism with $A = 60.20°$ and water at \qty{22}{°C}, set $0.3°$ from minimum deviation for the green line. The phone of Chapter 4 has $f = 3014$ and $x_0 = 2016$. Its axis points $12.10°$ off the axis of the tube. Noise of 0.2 pixels was added to each line. The photo from above gave $A = 60.3°$, and the metre rule spanned 1004.6 pixels, so $f = 3013.8$. The slit stood at $x_\mathrm{s} = 1370.2$, so $\psi_\mathrm{s} = -12.094°$.

| line of mercury, in air (nm) | 404.66 | 435.83 | 546.07 | 578.0 |
| --- | --- | --- | --- | --- |
| pixel $x$ | 2675.5 | 2664.5 | 2640.5 | 2635.8 |
| $\delta_\mathrm{m}$ | $24.438°$ | $24.238°$ | $23.801°$ | $23.716°$ |
| $n$ | 1.34172 | 1.33916 | 1.33353 | 1.33243 |
| reference at \qty{20}{°C} | 1.34275 | 1.34022 | 1.33446 | 1.33334 |
| difference | $-0.00103$ | $-0.00106$ | $-0.00093$ | $-0.00092$ |

: The simulated record of the water prism. The reference is the index of Daimon and Masumura [@daimon2007] relative to air. For \qty{578.0}{nm} it is the mean of the two yellow lines. {#tbl:lim-lab-record}

Every index lies about 0.001 below the reference, within the uncertainty of $\pm 0.0017$. The difference is almost the same at every colour, so it has a common cause. The water was \qty{2}{K} warmer than \qty{20}{°C}, which explains $-0.0002$. The rest, $-0.0008$, is what an apex angle $0.1°$ too large would give. The photo from above cannot rule that out.

The colours themselves are measured far better. From violet to yellow the index falls by $1.34172 - 1.33243 = 0.00929$, against 0.00941 for the reference. The apex angle and $f$ change this difference by less than half a per cent. The noise of 0.2 pixels in each line gives $\pm 0.00007$, and the miss of 0.00012 lies within twice that.

The straight line through the four points gives $B = 0.7530$ and $\lambda_0 = \qty{98.3}{nm}$, with residuals below $4 \times 10^{-5}$. The same fit to the reference gives $B = 0.7551$ and $\lambda_0 = \qty{98.9}{nm}$ (@fig:lim-lab-fit). So the one resonance of water seen from the visible band lies near \qty{99}{nm}, in the far ultraviolet. The fit of Daimon and Masumura puts its resonances at 71, 135 and \qty{162}{nm} (@tbl:lim-resonances). One term stands for all three, as it did for glass.

::: figure fig:lim-lab-fit {fig=e3-13-lab-fit width=1}
The simulated record of the water prism, not a measurement. (a) The index against the wavelength in air. The dots are the record, with the bar of $\pm 0.0017$; the curve is the index of water at \qty{20}{°C} relative to air [@daimon2007]. All the dots lie about 0.001 low. (b) $1/(n^2 - 1)$ against $1/\lambda^2$. The straight line through the record gives $B = 0.7530$ and $\lambda_0 = \qty{98.3}{nm}$. The dashed line, fitted in the same way to the reference, gives $B = 0.7551$ and $\lambda_0 = \qty{98.9}{nm}$.
:::

*Your record.* Give $A$ with its spread, $f$ and $x_0$, the temperature of the water, and the pixel of the slit. Give the pixel, $\delta_\mathrm{m}$ and $n$ of each line, with the reference and the difference. Then give $B$ and $\lambda_0$ from your fit.

*Without a phone spectrometer.* A red laser pointer gives the index at one colour. Shine it through the prism onto a wall \qty{3.000}{m} away, and mark the spot. Remove the prism and mark the spot again. At \qty{650}{nm} the spots lie \qty{1.30}{m} apart. One millimetre on the wall is $0.016°$, or $2 \times 10^{-4}$ in $n$. An error of \qty{5}{mm} in the distance to the wall adds $\pm 0.0005$. A pointer marked \qty{650}{nm} may emit anywhere from 635 to \qty{660}{nm}, which moves the index by up to $4 \times 10^{-4}$.

*What the method cannot do.* The apex angle limits the index at one colour, so the method checks the shape of $n(\lambda)$ better than its level. Four lines from 405 to \qty{578}{nm} fix one term but not two. A second Sellmeier term, for the infrared resonance of water near \qty{3}{\mu m}, needs lines far into the red and the infrared, where the phone sees little. Dust on the water, or a meniscus that the beam touches, bends the light a little and blurs the lines.

::: safety
Spilled water near a lamp in its fitting is dangerous: keep the lamp on its own table, away from the prism, and wipe up spills at once. Never break the fluorescent lamp, because it holds a small amount of mercury. Silicone gives off acetic acid while it sets, so let it set by an open window. A hot glue gun burns: put it down on its stand. Never look into a laser pointer or point it at anyone. Use one of class 2, below \qty{1}{mW}. Keep the beam at the height of the table, below the eyes, because the faces of the prism reflect part of it.
:::
:::

::: check chk:lim-prism-lab
1. Why does an error in the apex angle change the measured indices of all colours by almost the same amount?
2. The water warms by \qty{3}{K} during the lab. By how much does its index change?
3. Why can the two yellow lines of mercury not be read apart in this lab, when the DVD spectrometer of Chapter 12 split them?
:::
