---
title: Summary
---

- Monte Carlo propagation draws a value of every input from its distribution, computes the output, and repeats that $M$ times. The mean $\tilde{y}$ of the outputs is the estimate and their standard deviation $u(\tilde{y})$ its standard uncertainty. By the law of large numbers they tend to the expectation and the standard deviation of the output, with a numerical scatter of $u/\sqrt{M}$. For two resistors in series, $10^6$ simulated pairs give the triangle of their sum and the interval $\pm 1.552$ Ω, against the law's $\pm 1.600$ Ω.
- JCGM 101 fixes the steps: the model, a distribution for each input, the number of trials, the draws, the outputs and the sorted list. A rectangle needs one uniform random number, a triangle two, and two normal draws two, by the rule of Box and Muller. The numerical tolerance is half a unit of the last reported digit of $u$. The ends of a 95 percent interval scatter by about $2.7\,u/\sqrt{M}$ for a normal output, so they need the most trials. The adaptive procedure runs batches until $2s_\mathrm{b} \le \delta$ for all four results: for the tower at 80 degrees, 56 batches of $10^4$.
- A coverage interval contains the value of the measurand with a stated coverage probability. From the sorted outputs, the probabilistically symmetric interval runs from $y_{(r)}$ to $y_{(r+q)}$ with $q = pM$ and $r = (M - q)/2$. The shortest interval is the narrowest window that holds $q$ outputs. They coincide for a symmetric output. For the intensity $10^{\Delta L/10}$ with $u(\Delta L) = 3.0$ dB, the symmetric interval runs from 0.256 to 3.847 and the shortest from 0.116 to 3.113. The law gives a negative lower end.
- The law of propagation fails where a model bends across the spread of an input, or a denominator comes near zero. It also fails where a slope vanishes, or a non-Gaussian input dominates. The tower at 80 degrees gives a simulated interval 1.85 m and 2.68 m above the law's ends. The speed $s/t$ with $u(t)/t = 0.2$ has stable interval ends but a mean and a standard deviation that wander from seed to seed. Report the median and an interval.
- Six wrong ideas turn up often. A Monte Carlo result is not exact, and more trials do not make the uncertainty of the measurand smaller. The method needs a judgement for every input, and its interval can be shorter than the law's. A poor generator puts its numbers on lines or planes. When the two methods disagree, the simulation of a correct program is the better guide.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M$ | the number of trials of a Monte Carlo propagation | @sec:mcp-idea |
| $y_r$ | the output of trial $r$ | @sec:mcp-idea |
| $\tilde{y}$ | the estimate of the output by Monte Carlo, the mean of the trials | @sec:mcp-idea |
| $u(\tilde{y})$ | the standard uncertainty by Monte Carlo, the standard deviation of the trials | @sec:mcp-idea |
| $U$ | a uniform random number between 0 and 1 | @sec:mcp-method |
| $z$ | a standard normal random draw | @sec:mcp-method |
| $G$ | the distribution function of a quantity | @sec:mcp-method |
| $n_\mathrm{dig}$ | the number of significant digits reported for $u$ | @sec:mcp-method |
| $\kappa$ | the power of ten of the last reported digit of $u$ | @sec:mcp-method |
| $\delta$ | the numerical tolerance of a Monte Carlo result | @sec:mcp-method |
| $n_\mathrm{b}$ | the number of batches of the adaptive procedure | @sec:mcp-method |
| $s_\mathrm{b}$ | the standard deviation of the mean of a result over the batches | @sec:mcp-method |
| $p$ | the coverage probability | @sec:mcp-coverage |
| $r$ | the place of an output in the list of trials or in the sorted list | @sec:mcp-coverage |
| $y_{(r)}$ | the output in place $r$ of the sorted list | @sec:mcp-coverage |
| $q$ | the number of sorted outputs that a coverage interval holds, $pM$ | @sec:mcp-coverage |
