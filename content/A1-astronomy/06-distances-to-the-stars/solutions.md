---
title: Solutions
---

## Lab: parallax with a phone

::: answer exr:dst-lab-calib
(a) $\qty{3.175e-4}{rad}$, $\qty{0.01819}{°}$ a pixel. (b) 3151 pixels a radian, so $\theta_\mathrm{px} = \qty{3.173e-4}{rad}$, 0.05 percent below (a). (c) $\qty{240}{m} \pm \qty{5}{m}$; the correction is 1 percent. (d) $\qty{476}{m}$; the scale at 1× gives half of it.
:::

::: solution exr:dst-lab-calib
(a) By @eq:dst-lab-scale
$$ \theta_\mathrm{px} = \frac{\qty{7.32}{m}}{\qty{22.0}{m} \times 1048} = \qty{3.175e-4}{rad} = \qty{0.01819}{°} . $$
(b) The points lie on a line through the origin, $n_\mathrm{c} = (\ell/d_\mathrm{c})/\theta_\mathrm{px}$, so the slope is $1/\theta_\mathrm{px}$, the focal length of the camera in pixels. The fit through the origin gives the slope $\sum x n / \sum x^2 = 2314.9/0.73462 = 3151.2$ pixels a radian, with $x = \ell/d_\mathrm{c}$. So $\theta_\mathrm{px} = 1/3151.2 = \qty{3.173e-4}{rad}$, 0.05 percent below (a). The fit uses all six photos, and a wrong distance in one of them shows as a point off the line. (c) By @eq:dst-lab-pixels
$$ d_0 = \frac{\qty{4.00}{m}}{\qty{3.173e-4}{rad} \times 52.0} = \qty{242.4}{m} , $$
with the uncertainty $1.0/52.0 = 1.9$ percent, $\qty{4.7}{m}$, from the shift. By @eq:dst-lab-hill, $1/d = 1/\qty{242.4}{m} + 1/\qty{25000}{m}$ gives $d = \qty{240.1}{m}$. The correction, 1 percent, is half the uncertainty. It costs nothing, so apply it, but an error in the distance of the mountain hardly matters. (d) At 2× each pixel covers half the angle, so $d_0 = 2 \times \qty{242.4}{m} = \qty{484.8}{m}$ and $d = \qty{475.6}{m}$, about $\qty{476}{m}$. The scale at 1× takes each pixel as twice its true angle and gives half the distance.
:::

::: answer exr:dst-lab-baseline
(a) $\qty{30.7}{m}$. (b) $\qty{13.8}{m}$. (c) 30 pairs. (d) No: the scale by itself is 0.509 percent.
:::

::: solution exr:dst-lab-baseline
(a) The shift must be $2.30/0.03 = 76.67$ pixels, the angle $76.67 \times \qty{3.342e-4}{rad} = \qty{0.02562}{rad}$. By @eq:dst-lab-distance, $b = \qty{1200}{m} \times \qty{0.02562}{rad} = \qty{30.7}{m}$. (b) The mean of five pairs scatters by $2.30/\sqrt{5} = 1.029$ pixels, so the shift must be $1.029/0.03 = 34.3$ pixels and $b = \qty{1200}{m} \times 34.3 \times \qty{3.342e-4}{rad} = \qty{13.8}{m}$. (c) The shift is $\qty{20}{m}/(\qty{1200}{m} \times \qty{3.342e-4}{rad}) = 49.9$ pixels. The scale and the baseline, 0.509 and 0.10 percent, are common to all pairs and give $\sqrt{0.509^2 + 0.10^2} = 0.519$ percent, whatever the number of pairs. The mean shift may then add $\sqrt{1 - 0.519^2} = 0.855$ percent, 0.426 pixel. The scatter of 2.30 pixels falls to 0.426 pixel with $(2.30/0.426)^2 = 29.1$ pairs, so 30 pairs. (d) No. The common part of 0.519 percent stays, however many pairs you take. Only a better calibration lowers it.
:::

::: answer exr:dst-lab-two-towers
(a) $d_1 = \qty{301}{m} \pm \qty{10}{m}$ and $d_2 = \qty{752}{m} \pm \qty{29}{m}$. (b) $2.500 \pm 0.067$. (c) $\qty{451}{m} \pm \qty{23}{m}$; as independent, $\pm \qty{31}{m}$.
:::

::: hint exr:dst-lab-two-towers
Split each relative uncertainty into the part of the scale and the baseline, the same for both towers, and the part of the shift, which is not. A common relative error moves both distances, and their difference, by the same fraction.
:::

::: solution exr:dst-lab-two-towers
(a) By @eq:dst-lab-pixels
$$ d_1 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 60.0} = \qty{300.8}{m} , \qquad d_2 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 24.0} = \qty{751.9}{m} . $$
The baseline adds 0.33 percent and the scale 3 percent to both. The shifts add $0.6/60.0 = 1.0$ percent and $0.6/24.0 = 2.5$ percent. In quadrature, $d_1$ has 3.18 percent, $\qty{9.6}{m}$, and $d_2$ has 3.92 percent, $\qty{29.5}{m}$. (b) $d_2/d_1 = \Delta n_1/\Delta n_2 = 2.500$: the scale and the baseline cancel, and with them their errors. Only the shifts remain, $\sqrt{1.0^2 + 2.5^2} = 2.69$ percent, so the ratio is $2.500 \pm 0.067$. (c) The difference is $\qty{451.1}{m}$. The common part, $\sqrt{0.33^2 + 3^2} = 3.02$ percent, moves both distances by the same fraction, so it moves the difference by 3.02 percent of itself, $\qty{13.6}{m}$. The shifts are independent and add $\sqrt{(\qty{3.0}{m})^2 + (\qty{18.8}{m})^2} = \qty{19.0}{m}$. Together, $\sqrt{13.6^2 + 19.0^2} = 23.4$, so $d_2 - d_1 = \qty{451}{m} \pm \qty{23}{m}$. Taken as independent, $\sqrt{9.6^2 + 29.5^2} = 31.0$ gives $\pm\qty{31}{m}$, too large: it lets the common error of the scale push $d_1$ and $d_2$ in opposite ways, which it cannot do.
:::
