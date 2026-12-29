---
title: "Lab: the Balmer lines, corrected"
---

In Q1 you tested Bohr's formula on the lines of hydrogen, and a gap was left (@tbl:bhr-milestone). In Chapter 8 you found the gap in the levels too. You had a suspicion, but no calculation (@lab:hyd-levels). Now you have formulas for the speed and for the spin. This lab is the milestone of the volume: put them in one after the other, and see whether the gaps close.

::: lab lab:ptb-balmer (Three steps to the measured line) {kind=data data=nist-levels}
*Goal.* Calculate six lines of hydrogen in three steps, and compare each step with the measurement.

*Where the numbers come from.* @tbl:ptb-lines gives six lines that belong to one pair of levels each. In a lamp they overlap. Physicists separate them with lasers and cold atoms. NIST joins the best measurements into one list of levels [@kramida2026]. The wavelengths in the table come from this list. They are for the vacuum.

| Line | Colour | Lower level | Upper level | Measured $\lambda$ (nm) |
| --- | --- | --- | --- | --- |
| A | red | $2\mathrm{p}_{3/2}$ | $3\mathrm{d}_{5/2}$ | 656.46647 |
| B | red | $2\mathrm{p}_{1/2}$ | $3\mathrm{d}_{3/2}$ | 656.45226 |
| C | blue-green | $2\mathrm{p}_{3/2}$ | $4\mathrm{d}_{5/2}$ | 486.27195 |
| D | violet | $2\mathrm{p}_{1/2}$ | $5\mathrm{d}_{3/2}$ | 434.16472 |
| E | red | $2\mathrm{s}_{1/2}$ | $3\mathrm{p}_{3/2}$ | 656.45377 |
| F | blue-green | $2\mathrm{s}_{1/2}$ | $4\mathrm{p}_{3/2}$ | 486.26449 |

: Six single lines of the Balmer series, in vacuum. {#tbl:ptb-lines}

*The formula.* The depth of a level as a wave number is
$$ T = \frac{R_\mathrm{H}}{n^2} + \frac{A}{n^3}\left(X - \frac{3}{4n}\right) , \qquad R_\mathrm{H} = \qty{109677.5834}{cm^{-1}} , \qquad A = \alpha^2R_\mathrm{H} = \qty{5.8405}{cm^{-1}} . $$ {#eq:ptb-depth}
In the first step you leave out the term with $A$. In the second step you put in the speed, with $X = 1/(l + \frac12)$ from @eq:ptb-speed. In the third step you add the spin, and $X = 1/(j + \frac12)$ as in @eq:ptb-fine.

*Steps of the work.* You need a calculator that shows ten digits, or a spreadsheet.

1. Turn each measured wavelength into a wave number: $10^7$ divided by $\lambda$ in nanometres gives $\mathrm{cm^{-1}}$. Keep four digits after the point.
2. First step. Calculate $T_\mathrm{low} - T_\mathrm{up}$ with $R_\mathrm{H}/n^2$ only. Subtract it from the measured wave number.
3. Multiply the rest by 29.979. This turns $\mathrm{cm^{-1}}$ into gigahertz. Note it with its sign.
4. Second step. For each level calculate the term with $A$ and $X = 1/(l + \frac12)$. Correct your line, and note the new rest.
5. Third step. The same with $X = 1/(j + \frac12)$.
6. Draw the rests of each line in the order of the three steps.
7. Look at the third column. Which lines still have a rest that is larger than your rounding errors? What do these lines have in common?
:::

Do the line A by hand. For the others a spreadsheet saves you an evening.

## What you should see

| Line | Step 1: levels of Chapter 8 | Step 2: with the speed | Step 3: with speed and spin |
| --- | --- | --- | --- |
| A | 2.19 | $-3.23$ | $-0.01$ |
| B | 12.07 | 6.66 | 0.01 |
| C | 2.33 | $-3.48$ | $-0.01$ |
| D | 13.20 | 7.17 | 0.01 |
| E | 11.02 | $-21.85$ | $-1.04$ |
| F | 11.78 | $-22.47$ | $-1.04$ |

: The rests in GHz: measured frequency minus calculated frequency. {#tbl:ptb-rests}

Start with the size. The red line has the frequency $\qty{457000}{GHz}$. The first column is a few parts in 100 000 of it, the gap that you know.

The second step does not close the gap. It makes some lines better and others worse, and for the lines E and F it goes far beyond the goal. A 2s electron comes close to the proton, so the speed changes its level most. If you stopped here, you would say that relativity is not the answer. This is a good lesson about half a correction.

With the third step the lines A to D fall into place. The rest is $\qty{0.01}{GHz}$ of $\qty{457000}{GHz}$, or two to three parts in a hundred million. Two constants of nature and no fit give more than seven right digits, @fig:ptb-lab-rests.

::: figure fig:ptb-lab-rests {fig=q2-11-lab-rests width=1}
The rests of the six lines after each step of the calculation. (a) All three steps. (b) Only the third step, on a scale that is ten times finer. The red dots are the lines that start in 2s.
:::

## The last gigahertz

Two lines keep a rest of $-\qty{1.04}{GHz}$. Both have the lower level 2s. The rest is the same for the red and for the blue-green line, so the upper level cannot be the cause. The level 2s lies *higher* than our formula says, by about one gigahertz.

By @eq:ptb-fine the states $2\mathrm{s}_{1/2}$ and $2\mathrm{p}_{1/2}$ have exactly the same energy. Your table shows that they do not. This is the shift that Lamb and Retherford found with microwaves [@lamb1947]. You see it here in light.

And the ground state? In the lab of Chapter 8 it lay $\qty{1.20}{cm^{-1}}$ deeper than $R_\mathrm{H}$. Our formula gives $A(1 - \frac34) = \qty{1.46}{cm^{-1}}$. So now it lies too deep by a quarter of a wave number, which is $\qty{8}{GHz}$. This is the same effect once more. It is eight times as large as in 2s, because the chance to be at the proton goes like $1/n^3$.

What is the cause? The electric field in empty space is not perfectly quiet. It has a zero-point motion like the spring of Chapter 4, and it shakes the electron a little. An electron that is shaken feels the attraction of the proton less sharply. Volume Q4 calculates this. For now you have an honest balance: the theory of this chapter is right to two or three parts in a million for every line of the table. Beyond this, something new begins.

*What the lab does not show.* You did not measure these lines. The list of NIST uses theory in some places to join the measurements. For the levels in the table the lasers have measured the frequencies themselves, far better than you need here.

*What can go wrong.* If the rests of the first step are above $\qty{100}{GHz}$, you took wavelengths in air. If a rest is wrong by $\qty{0.7}{GHz}$ in the red, look at the third digit after the point of the wavelength.

::: check chk:ptb-lab
1. Calculate the term with $A$ in @eq:ptb-depth for $3\mathrm{d}_{5/2}$, with the speed only and with speed and spin.
2. A friend has the rest $\qty{0.30}{GHz}$ for the line A in the third step. By how much is the wavelength wrong that they used?
3. The line from $2\mathrm{s}_{1/2}$ to $5\mathrm{p}_{3/2}$ was not in the table. Which rest do you expect after the third step?
:::
