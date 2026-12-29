---
title: The solved problems
---

Few problems of quantum mechanics have a solution that you can write down. This page collects those of the book. When you meet a new problem, look here first: often it is one of these, or one of these with a small change.

| Problem | Levels, or the result | States and conditions |
| --- | --- | --- |
| free particle | every $E = \hbar^2k^2/(2m)$ | @eq:wfn-plane |
| box with hard walls | $E_n = n^2h^2/(8ma^2)$ | @eq:sst-box |
| well of finite depth | from $\zeta = z\tan z$ or $\zeta = -z\cot z$, with $z^2 + \zeta^2 = z_0^2$ | @eq:sst-branches; their number @eq:sst-count |
| two states that are coupled | $E_0 \pm \sqrt{(\Delta/2)^2 + (d\mathcal{E})^2}$ | @eq:brk-ammonia-field, @eq:ptb-two-levels |
| step | $R = (k_1 - k_2)^2/(k_1 + k_2)^2$ | @eq:tnl-step-rt |
| barrier with straight walls | $T$ from $\sinh^2\kappa a$ below the top, from $\sin^2k_2a$ above it | @eq:tnl-barrier, @eq:tnl-over |
| oscillator | $E_n = (n + \frac12)\hbar\omega$ | @eq:qho-states; a hill that swings @eq:qho-coherent |
| box in three dimensions | the sum of three boxes | @eq:agm-box |
| ring | $E = \hbar^2m_l^2/(2mR^2)$ | @eq:agm-ring-levels |
| molecule that turns | $E_l = \hbar^2l(l + 1)/(2I)$ | @eq:agm-turning, with the harmonics of @sec:agm-harmonics |
| round box, $l = 0$ | $E = n^2h^2/(8mR^2)$ | @eq:agm-round-zero |
| hydrogen | $E_n = -E_\mathrm{R}/n^2$, with $n^2$ states | @eq:hyd-series, @eq:hyd-recursion |
| spin one half in a field | two levels, $\hbar\lvert\gamma\rvert B$ apart | @eq:spn-n-state, @eq:spn-larmor |
| two coupled spins | triplet $+\frac14\hbar^2$, singlet $-\frac34\hbar^2$ | @eq:spn-triplet, @eq:spn-scalar |
| two states in an oscillating field | $P_2$ swings with $\sqrt{\Omega^2 + \delta^2}$ | @eq:tdp-rabi |

: The problems with an exact solution. The last one is exact when only the part of the field that turns with the state is kept. {#tbl:q2-solved}

For all other problems you need a method. Start with a picture of $U(x)$ and a rough size from the uncertainty relation. Then ask these questions in turn.

| Ask | Then use | Where |
| --- | --- | --- |
| Is it a solved problem with a small change? | first order: the mean value of the change | @eq:ptb-first |
| Is the first order zero, or do you need more digits? | second order: the push of the other levels | @eq:ptb-second |
| Do several states share the level? | the table of the change among them | @eq:ptb-table |
| Do you want only the lowest level? | a trial function: its mean energy is never too low | @eq:vwk-bound |
| Does $U(x)$ change slowly over one wavelength? | the WKB rule for the levels | @eq:vwk-rule |
| Must the particle cross a barrier of any shape? | the integral of $\kappa$ | @eq:tnl-gamow, @eq:vwk-tunnel |
| Does something change in time, and is it weak? | first order in time | @eq:tdp-first |
| Does the state meet a dense band of others? | the golden rule | @eq:tdp-golden |
| Do you need numbers, for any $U(x)$? | a grid and a matrix | @eq:sst-grid |

: The methods for a problem without an exact solution. {#tbl:q2-methods}

Use two methods when you can. If a trial function and a grid agree, you can trust both. If they do not, you have found a mistake before anybody else did.
