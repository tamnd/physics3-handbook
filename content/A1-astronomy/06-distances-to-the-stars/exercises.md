---
title: Problems
---

## Lab: parallax with a phone

::: exercise exr:dst-lab-calib (A goal as a ruler) {level=2 kind=data}
A reader calibrates a phone on the posts of a football goal, which the tape gives as $\qty{7.32}{m}$ apart. The reader stands square on to the goal, in line with its middle, takes a photo from each distance $d_\mathrm{c}$ below and reads the pixels $n_\mathrm{c}$ between the posts. The record is simulated, @fig:dst-exr-lab-calib.

| $d_\mathrm{c}$ (m) | 14.0 | 18.0 | 22.0 | 26.0 | 30.0 | 34.0 |
| --- | --- | --- | --- | --- | --- | --- |
| $n_\mathrm{c}$ | 1645 | 1285 | 1048 | 888 | 768 | 679 |

(a) Find $\theta_\mathrm{px}$ from the photo at $\qty{22.0}{m}$, in radians and in degrees a pixel. (b) Plot $n_\mathrm{c}$ against $\ell/d_\mathrm{c}$ and fit a line through the origin. What does its slope give? Compare with (a). (c) With this phone the reader takes five pairs of photos of a tower on a baseline of $\qty{4.00}{m}$. The mean shift is 52.0 pixels, to 1.0 pixel, against a mountain $\qty{25}{km}$ away. Find the distance of the tower and the uncertainty from the shift. Is the correction for the mountain needed? (d) Suppose the photos of the tower in (c) were taken at 2× zoom, which halves the angle of each pixel. How far is the tower then, and what would the scale at 1× give?
:::

::: figure fig:dst-exr-lab-calib {fig=a1-06-exr-lab-calib width=0.9}
The simulated record of @exr:dst-lab-calib: the pixels $n_\mathrm{c}$ between the posts of a goal, $\ell = \qty{7.32}{m}$ apart, against $\ell/d_\mathrm{c}$, for photos from $\qty{14}{m}$ to $\qty{34}{m}$.
:::

::: exercise exr:dst-lab-baseline (How long a baseline?) {level=1 kind=computation}
The sample phone of @lab:dst-phone-parallax has $\theta_\mathrm{px} = \qty{3.342e-4}{rad}$, known to 0.509 percent, and its shifts scatter by 2.30 pixels from pair to pair. A reader wants the distance of a radio mast about $\qty{1.2}{km}$ away, against a hill so far that it needs no correction. (a) How long a baseline makes the scatter of one pair 3 percent of the shift? (b) How long a baseline does the same for the mean of five pairs? (c) On a baseline of $\qty{20}{m}$, measured to 2 cm, how many pairs bring the uncertainty of the distance below 1 percent? (d) Can any number of pairs bring it below 0.5 percent?
:::

::: exercise exr:dst-lab-two-towers (Two towers, one phone) {level=3 kind=computation}
A reader with no calibration takes the scale from the field of view of the phone, $\theta_\mathrm{px} = \qty{3.325e-4}{rad}$, which may be off by 3 percent. From one baseline $b = \qty{6.00}{m}$, measured to 2 cm, the reader photographs two towers that stand in one line with the baseline, one behind the other. The mean shifts are $\Delta n_1 = 60.0$ and $\Delta n_2 = 24.0$ pixels, each to 0.6 pixel. Leave out the hill. (a) Find both distances with their uncertainties. (b) Find the ratio $d_2/d_1$ and its uncertainty. Why does it not need the scale? (c) Find the distance from one tower to the other, $d_2 - d_1$, and its uncertainty. What would you get if you took the errors of $d_1$ and $d_2$ as independent?
:::
