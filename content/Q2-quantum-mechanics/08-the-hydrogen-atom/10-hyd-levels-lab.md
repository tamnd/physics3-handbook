---
title: "Lab: test the levels on real lines"
---

Every formula of this chapter hangs on one result, $E_n = -E_\mathrm{R}/n^2$. You derived it from an equation. Nature may not know this equation. In Q1 you tested the formula on the wavelengths of single lines (@lab:bhr-milestone). Now test the levels themselves, one after the other, and look closely. Something will be left over.

::: lab lab:hyd-levels (What is left over) {kind=data data=nist-h-lines}
*Goal.* Find from measured lines how deep the first three levels of hydrogen lie, and compare with $1/n^2$. Do the same for deuterium. Then decide what kind of error the theory has.

*Where the numbers come from.* The lines were measured in many laboratories, and NIST collects them [@kramida2026]. @tbl:hyd-lines gives some of them, for the vacuum. Each line is a narrow group, and the table has its middle. Only the first line of deuterium is an exception, and we come back to it. For the lines in air we have multiplied by the refractive index of air [@edlen1966].

| Step | Hydrogen: $\lambda$ (nm) | Step | Deuterium: $\lambda$ (nm) |
| --- | --- | --- | --- |
| 1 to 2 | 121.5670 | 1 to 2 | 121.53379 |
| 2 to 5 | 434.1692 | 2 to 4 | 486.1359 |
| 2 to 6 | 410.2892 | 2 to 5 | 434.0503 |
| 2 to 7 | 397.1198 | 2 to 6 | 410.1776 |
| 2 to 9 | 383.6485 | 2 to 7 | 397.0115 |
| 3 to 5 | 1282.1578 | | |
| 3 to 14 | 860.0752 | | |
| 3 to 17 | 846.9587 | | |

: Measured lines, as wavelengths in vacuum. The step 2 to 5 means that the levels $n = 2$ and $n = 5$ are joined. {#tbl:hyd-lines}

*What the theory says.* The depth of the level $n$, as a wave number, is $T_n = R_\mathrm{H}/n^2$. The constants of nature and the mass of the proton give $R_\mathrm{H} = \qty{109677.583}{cm^{-1}}$. For deuterium it is $R_\mathrm{D} = \qty{109707.427}{cm^{-1}}$.

*Steps of the work.* You need a calculator that shows at least eight digits.

1. Take a line that joins the lower level $m$ with the upper level $n$. Its wave number is $1/\lambda = T_m - T_n$. The upper level is small, so take $T_n$ from the theory. Then the line measures the lower level: $T_m = 1/\lambda + R_\mathrm{H}/n^2$. Note that $1/\lambda$ in $\mathrm{cm^{-1}}$ is $10^7$ divided by $\lambda$ in nanometres.
2. Do this for the four lines with $m = 2$. Do they give one and the same $T_2$? Take the mean.
3. Compare with $R_\mathrm{H}/4$. The difference is the gap $G_2$.
4. Find $T_3$ and $G_3$ in the same way from three lines.
5. For $T_1$ use the first line, and add the $T_2$ that you have measured.
6. Divide each gap by its level. Give the results in millionths.
7. Repeat the steps 1 to 6 for deuterium with $R_\mathrm{D}$.
8. Now look for the cause. If $R_\mathrm{H}$ were wrong, how would the three numbers of step 6 have to look? Do they look like this?
:::

Try it before you read on. The calculation takes about half an hour.

## What you should see

Look first at the whole. If you plot $1/\lambda$ against $1/m^2 - 1/n^2$, all lines lie on one straight line through the origin, @fig:hyd-lab-line. No eye can see a fault. The theory of this chapter passes the test.

::: figure fig:hyd-lab-line {fig=q2-08-lab-line width=1}
Every measured line of hydrogen with the lower level 1, 2 or 3 in the tables of NIST. The straight line has the slope $R_\mathrm{H}$ and is not fitted.
:::

Now look at the levels. For $m = 2$ the four lines give 27419.60, 27419.65, 27419.64 and $\qty{27419.57}{cm^{-1}}$. The wavelengths lie between 384 and $\qty{434}{nm}$, and yet the lines agree about the level to three parts in a million. But the theory says 27419.40. The level is deeper by $\qty{0.22}{cm^{-1}}$.

| Level | Measured depth | Theory | Gap | Gap in millionths |
| --- | --- | --- | --- | --- |
| hydrogen, 1 | 109678.78 | 109677.58 | 1.20 | 10.9 |
| hydrogen, 2 | 27419.61 | 27419.40 | 0.22 | 8.0 |
| hydrogen, 3 | 12186.46 | 12186.40 | 0.06 | 5.2 |
| deuterium, 1 | 109708.75 | 109707.43 | 1.32 | 12.1 |
| deuterium, 2 | 27427.10 | 27426.86 | 0.25 | 9.1 |

: The levels as wave numbers in $\mathrm{cm^{-1}}$. All of them lie deeper than the theory says. {#tbl:hyd-lab-result}

The first level of deuterium seems to lie deeper than that of hydrogen, by $\qty{0.12}{cm^{-1}}$. This is not the work of the nucleus. The first line of deuterium is a pair, and its wavelength was measured so sharply that it belongs to the stronger member. By the levels in the NIST tables, this member lies $\qty{0.12}{cm^{-1}}$ above the middle of the pair. With the middle, the gap of deuterium falls to about 1.2, as for hydrogen.

With all the lines of the tables the gaps are $0.215 \pm 0.010$ for $n = 2$ and $0.060 \pm 0.004$ for $n = 3$, @fig:hyd-lab-gaps. So the gaps are real. The theory is right to one part in $10^5$, and at the next digit it fails.

::: figure fig:hyd-lab-gaps {fig=q2-08-lab-gaps width=1}
The gap between the measured and the calculated depth of the levels $n = 2$ and $n = 3$. Each point is one line with an error below $\qty{0.1}{cm^{-1}}$, and the bar is this error. The bands show the means of all lines. Without a fault in the theory all points would scatter about zero.
:::

## Searching for the cause

A small rest is worth more than a perfect fit, because it tells you something. Go through the suspects.

*A wrong constant?* If $R_\mathrm{H}$ were too small, each level would be wrong by the same share. The shares are 10.9, 8.0 and 5.2 millionths. So it is not the constant. And deuterium shows the same with another constant.

*The size of the proton?* Inside the proton the attraction is weaker than $1/r$ says. This makes the levels less deep, and ours are deeper. It is also far too small, by more than a factor of ten thousand (@ex:hyd-muon).

*Something close to the proton?* Compare the gaps with the quantum defect of @eq:hyd-defect. A small defect makes a level deeper by $2R_\mathrm{H}\,\delta/n^3$. From the gaps you get $\delta = 5.5$, 8.0 and 7.8 millionths for $n = 1$, 2 and 3. It is not constant, but it changes little while the gap itself falls by a factor of 20. So hydrogen behaves like sodium with a tiny core. The extra attraction must sit where the electron is close to the proton.

*The speed.* Close to the proton the electron is fastest. In Section 7 you found that $(v/c)^2$ is about $5.3 \times 10^{-5}$ in the ground state. The gap of the ground state is about a fifth of this. The ion He⁺ supports the suspicion. There the speed is twice as high, so $(v/c)^2$ is four times as large. In Q1 the gap of its ground state came out four times as large as well (@sec:bhr-limits).

So the evidence points to the theory of relativity. We took the kinetic energy of Newton, and the electron is a little too fast for it. This is not yet the whole answer. A precise instrument shows each line as a group of several lines, and the spin has a hand in it too. Chapter 11 calculates all of this, and then the gaps close.

::: check chk:hyd-lab
1. A friend forgets that the wavelengths of the Balmer lines were measured in air and gets $T_2$ too large. By about how many millionths? The refractive index of air is 1.00028.
2. Why does it do little harm that we take the upper level $T_n$ from the theory? Estimate its gap for $n = 7$.
3. The gaps of hydrogen and deuterium are nearly equal, although the nuclei differ in size and mass. What does this say about the cause?
:::
