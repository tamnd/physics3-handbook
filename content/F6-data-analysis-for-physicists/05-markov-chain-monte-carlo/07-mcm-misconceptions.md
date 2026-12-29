---
title: Misconceptions
---

Four wrong ideas about Markov chains, each with the evidence of this chapter against it.

::: misconception mis:mcm-start (Every point of a chain is a sample of the posterior)
A chain is a sample of the posterior only after it has forgotten its start. Before that, its points describe the start. From two starts far outside the posterior of the supernovae, the chains arrive at steps 94 and 66 (@sec:mcm-tuning). On the damped sine, the chain from 4.5 Hz drifts for about 650 steps before it settles near 4.18 Hz (@sec:mcm-convergence). Those early points must be dropped. The split $\hat R$ is built to catch them: after 50 steps it is 1.85, against 1.25 for $\hat R$ on the same steps without the split.
:::

::: misconception mis:mcm-high-acceptance (A high acceptance rate means a good chain)
A chain that accepts nearly every step is taking steps too short to matter. On the supernovae the timid chain accepts 92.7 percent of its steps, and the tuned chain 21.4 percent. Yet the tuned chain jumps 36 times as far in the mean square (@sec:mcm-tuning). On a Gaussian target the jump is largest near the rate 0.44 in one dimension and 0.234 in many. Hamiltonian Monte Carlo is the exception that shows the rule. It accepts 96.5 percent of its trajectories because each one is long and nearly keeps the energy, not because its steps are short (@sec:mcm-hamiltonian). The measure of a chain is how far it moves, not how often.
:::

::: misconception mis:mcm-one-chain (If the trace of a chain looks steady, the chain has converged)
A trace shows whether a chain has settled, not where. On the damped sine, the chain from 3.5 Hz wanders evenly about 3.47 Hz for 20 000 steps. Its split $\hat R$ is 1.038, and nothing in its trace looks wrong. But its $\chi^2$ is 2419 against 64 at the true peak, and $\ln p$ is lower by about 1170 (@sec:mcm-convergence). Several chains from starts spread over the prior expose such a chain: $\hat R$ is 33 for $f$. Several chains that start in the same false peak do not. They give $\hat R = 1.0035$, and all four are wrong. No test on the chains can certify convergence. A test can only fail to find a problem.
:::

::: misconception mis:mcm-independent (The points of a chain are independent draws from the posterior)
Each point of a chain comes from the one before. A refused step repeats the point, so on the correlated Gaussian of @sec:mcm-hamiltonian the Metropolis chain stays put at 83 percent of its steps. An accepted step lands near the old point. The points are a correct sample of the posterior in the long run, but they are correlated. A mean over $N$ such points has a larger error than $\sigma/\sqrt{N}$. Chapter 6 measures the correlation of a chain and gives the error of its mean. Until then, compare the means of several chains, as $\hat R$ does.
:::
