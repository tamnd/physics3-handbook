---
title: Validating the law
---

The law of propagation is quick, and it gives a sensitivity coefficient and a share for every input, which a simulation does not. So it is worth knowing when the law can be trusted for a given model. JCGM 101 answers with a test against a Monte Carlo run, at a stated numerical tolerance [@jcgm2008mc].

## The test

Run the simulation with enough trials that its results are good to a fifth of the tolerance $\delta$ of @eq:mcp-tolerance. Find the law's estimate $y$ and its 95 percent interval $y \pm U_p$, where $U_p = 1.96\,u(y)$ for a normal output. Find also the symmetric interval of the simulation, from $y_\mathrm{low}$ to $y_\mathrm{high}$. Then compare the two pairs of ends:
$$ d_\mathrm{low} = \lvert y - U_p - y_\mathrm{low} \rvert , \qquad d_\mathrm{high} = \lvert y + U_p - y_\mathrm{high} \rvert . $$ {#eq:mcp-validation}
The law is validated when both differences are at most $\delta$, taken from $u(y)$ with the number of digits that will be reported. It is then fit for this model, these inputs and this tolerance, and for nothing more. A change of an input uncertainty, or of the tolerance, needs a new test.

Why compare intervals rather than standard uncertainties? An interval depends on the shape as well as the spread. The resistors of @ex:mcp-resistors have the right $u$ by the law, but $d_\mathrm{low} = \qty{0.048}{\ohm}$ and $d_\mathrm{high} = \qty{0.049}{\ohm}$. With $u = \qty{0.82}{\ohm}$ to two digits, $\delta = \qty{0.005}{\ohm}$, and the law fails. To one digit, $u = \qty{0.8}{\ohm}$, $\delta = \qty{0.05}{\ohm}$, and it passes, narrowly.

## The examples of JCGM 101

JCGM 101 tests the law on the sum $Y = X_1 + X_2 + X_3 + X_4$ of four independent inputs of expectation zero [@jcgm2008mc]. With four Gaussian inputs of standard deviation 1, the law is exact, and both methods give the interval from $-3.92$ to $+3.92$. With four rectangles of standard deviation 1, the law gives $u(y) = 2.00$ and the same interval, while the simulation finds $-3.88$ to $+3.88$. The exact half-width is $2\sqrt{3}\,[2 - (3/5)^{1/4}] = 3.879$. At $\delta = 0.05$, the law passed in one adaptive run of JCGM 101, with $d$ of 0.04 and 0.03. It failed in another, where both are printed as 0.05 and so at least one was a little larger. That is a borderline case.

What happens when one input dominates? Make the fourth rectangle ten times wider, with a standard deviation of 10. The law gives $u(y) = 10.1$ and the interval from $-19.9$ to $+19.9$. The simulation puts the ends at $-17.0$ and $+17.0$, because the wide rectangle dominates and its shape passes to $Y$. Both differences are about 2.9, far above $\delta = 0.5$, so the law fails to two digits. To one digit, $\delta = 5$, and it passes.

A run of $10^6$ trials here reproduces both cases. The four equal rectangles give the interval from $-3.877$ to $+3.873$, so $d_\mathrm{low} = 0.043$ and $d_\mathrm{high} = 0.047$, inside $\delta = 0.05$ by a small margin. The wide one gives $-17.001$ to $+17.032$ against $\pm 19.891$, so $d = 2.89$ and 2.86.

A third example of JCGM 101 shows the worst case. In the calibration of a microwave power meter, a loss $\delta Y = X_1^2 + X_2^2$ depends on two parts of a reflection coefficient. Both are estimated as 0, each with $u = 0.005$. At zero both slopes vanish, so the law predicts $\delta y = 0$ with $u = 0$, a loss known exactly. The simulation returns the mean $50 \times 10^{-6}$, the standard uncertainty $50 \times 10^{-6}$ and the shortest interval from 0 to $150 \times 10^{-6}$ [@jcgm2008mc]. No tolerance can validate a law that gives zero.

## The tower and the pendulum

@fig:mcp-validation puts the cases of this chapter on one scale, as $d/\delta$ for the larger of the two ends. The tower fails to two digits even at 30 degrees, where $\delta = \qty{0.005}{m}$ and $d_\mathrm{low} = \qty{0.0094}{m}$. It passes to one digit at 30 degrees, but fails at 60 and 80 degrees at either number of digits. The pendulum of the lab passes to one digit and fails to two, as @sec:mcp-milestone-lab shows.

::: figure fig:mcp-validation {fig=f2-11-validation width=1}
The validation test of JCGM 101 for the cases of this chapter. (a) The sum of four rectangles, one of them ten times wider, from $10^6$ simulated trials. The histogram runs from $-30$ to $+30$, flat in the middle with sloping flanks, and the normal density of the law is a curve. Bars under it mark the law's interval, $\pm 19.89$, and the simulation's, from $-17.00$ to $+17.03$. (b) The larger of $d_\mathrm{low}$ and $d_\mathrm{high}$ in units of $\delta$ for two significant digits, on a logarithmic scale from 0.1 to 100. It shows seven cases. The two resistors give 9.7, four equal rectangles 0.93 and the wide rectangle 5.8. The tower reaches 1.9 at 30 degrees, 16 at 60 degrees and 54 at 80 degrees, and the pendulum 1.8. A dashed line at 1 separates validated from not validated.
:::

## The NIST Uncertainty Machine

A program of your own can hide a mistake. The NIST Uncertainty Machine is a free web application that takes a model and a distribution for each input [@lafarge2015]. It runs both the law of propagation and a Monte Carlo simulation, and reports both. Enter the tower with $d$ normal, of mean 10.00 and standard deviation 0.02. Make $\theta$ normal in degrees, of mean 80.0 and standard deviation 1.0, and enter the model $d \tan(\pi\theta/180)$. Its intervals should agree with @tbl:mcp-tower within their numerical scatter. Its results are simulated too, so they change a little from run to run.

::: check chk:mcp-validation
1. The law gives $y = 5.000$ with $u = 0.100$ and a normal output. A simulation gives the interval from 4.810 to 5.205. Find $d_\mathrm{low}$ and $d_\mathrm{high}$, and validate the law to two digits.
2. Why does JCGM 101 compare intervals rather than standard uncertainties?
3. A law validated for the tower at 30 degrees and $u(\theta) = 1.0^\circ$ to one digit is used at 30 degrees with $u(\theta) = 3^\circ$. Is it still validated?
:::
