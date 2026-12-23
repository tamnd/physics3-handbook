---
title: "Lab: colour in gelatine"
---

The opening drop of colour gave the square-root law as a picture. This lab measures it. A gel stops the liquid from flowing, so the dye moves only by diffusion. Its cloud stays a Gaussian, with $\sigma^2 = \sigma_0^2 + 2Dt$ in each direction (@eq:pde-width). A phone photographs the cloud against a white light for three days. The red channel of each photo gives the amount of dye along a line through the centre. A fit gives the width, and a straight line through $\sigma^2$ against $t$ gives $D$.

## The lab

::: lab lab:pde-dye-spread (The diffusivity of a food dye in gelatine) {kind=home kit=phone}
*Goal.* Photograph a drop of blue food colouring in set gelatine for three days. Find its width $\sigma$ at seven times from the absorbance of each photo. Fit a straight line to $\sigma^2$ against $t$ for the diffusivity $D$ and its uncertainty. Then compare $D$ with the width that the eye reads as the edge of the cloud.

*Kit.* A phone with its camera, and a stand that holds it at a fixed place. A tall glass or jar with flat or straight sides. Plain gelatine, enough for the glass at twice the strength on the packet. Blue food colouring and a plastic dropper or a drinking straw. A ruler marked in millimetres, and tape. A white light behind the glass, such as a tablet showing a white page or a sheet of paper in front of a window. A computer with a spreadsheet or a short program that reads the colour values of an image. Cling film.

*Set-up.* Make the gelatine and let it cool until it begins to thicken. Fill the glass half full and let it set in the fridge. Put one small drop of colour on the middle of the set surface. Pour the rest of the cool gelatine gently over it, and let it set again. Tape the ruler upright on the glass beside the drop (@fig:pde-lab-setup). Cover the glass with the film, so that the gel does not dry, and keep it at room temperature, away from the sun.

*Steps.*

1. Before you start, write down your prediction. The width $\sigma$ of the cloud is about \qty{2}{mm} after an hour. What will it be after a day, and after three days?
2. Put the phone on its stand at the height of the drop, about \qty{30}{cm} from the glass, with the white light behind. Turn off the automatic exposure, or lock it, so that all photos are taken alike.
3. Take a photo at 1, 3, 6, 12, 24, 48 and 72 hours after the second pour. Take one photo of the glass beside the drop as well, where there is no dye, for the background.
4. In each photo, read the red value $R(z)$ along the vertical line through the centre of the cloud. Read the background $R_0$ at the same height beside it. Measure along the vertical, because the round glass magnifies across but not along its axis. Use the ruler to turn pixels into millimetres.
5. Compute the absorbance $A(z) = -\ln\bigl(R(z)/R_0\bigr)$. Blue dye absorbs red light, and by the law of Beer and Lambert $A$ is in proportion to the dye on the line of sight. For a Gaussian cloud it is a Gaussian of the same $\sigma$.
6. For each photo fit the straight line $\ln A = \ln A_\mathrm{p} - z^2/(2\sigma^2)$ to the points with $0.05 < A < 1$, against $z^2$. Find $\sigma$ from the slope. Darker points saturate the camera, and fainter ones drown in the noise.
7. Fit the line $\sigma^2 = \sigma_0^2 + 2Dt$ by weighted least squares, as in F2. Find $D$ and its standard uncertainty.
8. In each photo, also mark the edge of the cloud by eye, and write down its radius $r_\mathrm{e}$.

::: safety
Hot gelatine can scald. Let it cool before you pour it, and handle the pan with a cloth. Use a plastic dropper or a straw, not a needle. Food colouring stains clothes and wood, so work over a tray. The gel has stood at room temperature for days: do not eat it. Keep the glass out of the sun and away from a heater. A change of a few degrees changes $D$, and warmth can melt the gel.
:::
:::

::: figure fig:pde-lab-setup {fig=f4-06-lab-setup width=1}
The set-up of the lab, seen from the side. A glass of gelatine, set in two layers with the drop of colour between them, stands in front of a white light. A ruler is taped upright beside the drop, and the phone on its stand looks at the glass from \qty{30}{cm}. The absorbance is read along the vertical line through the centre of the cloud, where the glass does not magnify.
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used the dye of the opening, with $\sigma_0 = \qty{1.0}{mm}$ and $D = \qty{4.0e-10}{m^2/s}$, and a peak absorbance of $0.60$ after a day. It added \qty{3}{\%} of noise and $0.008$ more to each absorbance. Each photo also got an error of \qty{1.5}{\%} in its scale, as when the phone is put back on its stand. @fig:pde-lab-photos shows the profiles at three times, and the straight line of $\ln A$ against $z^2$ at a day.

| $t$ (h) | 1 | 3 | 6 | 12 | 24 | 48 | 72 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\sigma$ (mm) | 2.018 | 3.040 | 4.271 | 6.154 | 8.190 | 11.771 | 14.535 |
| $u(\sigma)$ (mm) | 0.035 | 0.052 | 0.069 | 0.096 | 0.127 | 0.191 | 0.256 |
| $r_\mathrm{e}$ (mm) | 6.4 | 8.8 | 11.4 | 15.3 | 18.4 | 22.7 | 24.8 |

Each uncertainty $u(\sigma)$ joins the scatter of the fit in one photo with the error of its scale. The weighted fit of $\sigma^2$ against $t$ gives the slope $2D = \qty{2.860}{mm^2/h}$ with the standard uncertainty \qty{0.046}{mm^2/h}, and the intercept $\sigma_0^2 = \qty{1.14}{mm^2}$ with \qty{0.15}{mm^2} (@fig:pde-lab-fit). The sum of the squared weighted residuals is $\chi^2 = 8.76$ for 5 degrees of freedom. So
$$ D = \frac{\qty{2.860e-6}{m^2}}{2\times\qty{3600}{s}} = \qty{3.972e-10}{m^2/s} , \quad u(D) = \qty{0.063e-10}{m^2/s} . $$

::: figure fig:pde-lab-photos {fig=f4-06-lab-photos width=1}
The simulated photos read along the vertical through the centre. (a) The absorbance $A$ against the height $z$ at \qty{12}{h}, \qty{24}{h} (accent) and \qty{72}{h}, with the fitted Gaussians. The peak falls as $1/\sigma^2$, since the dye spreads in three directions. (b) $\ln A$ against $z^2$ at \qty{24}{h}, for the points with $0.05 < A < 1$. They lie on a straight line of slope $-1/(2\sigma^2)$, which gives $\sigma = \qty{8.19}{mm}$.
:::

::: figure fig:pde-lab-fit {fig=f4-06-lab-fit width=1}
The diffusivity from the widths. (a) $\sigma^2$ against $t$ for the seven photos, with bars of $\pm 2\sigma\,u(\sigma)$ and the weighted line $\sigma_0^2 + 2Dt$, $D = \qty{3.97e-10}{m^2/s}$ (accent). (b) The square of the edge radius read by eye, $r_\mathrm{e}^2$, against $t$. It rises fast at first and then bends over, so it is no straight line. The curve is $2\sigma^2\ln(A_\mathrm{p}/A_*)$ for the faintest visible absorbance $A_* = 0.047$.
:::

## What the lab shows

The widths follow the square-root law. The seven points lie on one straight line in $\sigma^2$, and $\chi^2 = 8.76$ for 5 degrees of freedom is a fair fit. The fitted $D$ lies $0.44$ standard uncertainties from the value used to make the data. The intercept gives the starting width $\sigma_0 = \qty{1.07}{mm}$, the size of a small drop.

The edge read by eye tells another story. The eye sees the dye where the absorbance passes a fixed faint level $A_*$, so the edge lies where $A_\mathrm{p}\,e^{-r^2/(2\sigma^2)} = A_*$:
$$ r_\mathrm{e}^2 = 2\sigma^2\ln\frac{A_\mathrm{p}}{A_*} . $$
The peak $A_\mathrm{p}$ falls as $1/\sigma^2$, so the logarithm shrinks as the cloud grows. A line through the first three edges gives $D = \qty{2.5e-9}{m^2/s}$, and one through the last three $\qty{8.0e-10}{m^2/s}$. Neither is right. Later still the edge stops growing, and after about five days it shrinks, while the dye goes on spreading. A visible edge measures the eye as much as the dye, and a fit of the whole profile does not.

::: check chk:pde-dye-lab
1. Why is the line of $\ln A$ against $z^2$ straight for a Gaussian cloud?
2. The photo at \qty{48}{h} is taken at \qty{46}{h} by mistake, with the label left at 48. By how much does its $\sigma^2$ fall below the line?
3. Why must the photos be read along the vertical, and not across the glass?
:::
