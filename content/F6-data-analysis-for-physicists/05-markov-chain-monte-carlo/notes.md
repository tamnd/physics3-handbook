---
title: Notes
---

## History

::: note {for=history}
The algorithm of @sec:mcm-metropolis-hastings was born in Los Alamos. In 1953 Nicholas Metropolis and four colleagues computed the equation of state of a liquid of hard disks on the MANIAC computer [@metropolis1953]. The four were Arianna and Marshall Rosenbluth and Augusta and Edward Teller. They moved one particle at a time and accepted the move with the weight of Boltzmann. F5 Chapter 13 uses the same rule for spin models. Marshall Rosenbluth later recalled that he and Arianna did most of the work. The name of the method comes from its first author.
:::

::: note {for=history}
W. Keith Hastings, a statistician at the University of Toronto, generalised the rule in 1970 to proposals that are not symmetric [@hastings1970]. He also set it in the language of statistics. For twenty years few statisticians used it. The change came around 1990, when fast computers met the Gibbs sampler and Bayesian models with many parameters. Roberts, Gelman and Gilks found the step that gives 23.4 percent in 1997 [@roberts1997].
:::

::: note {for=history}
Jonathan Goodman and Jonathan Weare, at the Courant Institute in New York, proposed ensemble samplers that do not change under linear maps in 2010 [@goodman2010]. Daniel Foreman-Mackey and colleagues released `emcee`, a short Python package of the stretch move, in 2013 [@foremanmackey2013]. It spread through astronomy within a few years.
:::

## Where it goes

Part 2 of this chapter gives each parameter a momentum and moves the chain with the leapfrog steps of F5 Chapter 7. This is Hamiltonian Monte Carlo. It tests whether several chains agree, and its lab fits $H_0$ and the density of matter from DES-SN5YR with the full covariance of the supernovae. Chapter 6 gives the error of a mean from a chain whose points are correlated. F5 Chapter 13 uses the Metropolis algorithm to sample the states of a spin model at a temperature. Chapter 10 needs the evidence, which a chain does not give, and computes it in other ways.

Markov chains and their convergence are treated as mathematics in math3:C13.

## Other books

Gelman and colleagues [@gelman2013] treat the Metropolis algorithm, its tuning and its tests for working statisticians. MacKay [@mackay2003] explains Monte Carlo methods for physicists in a few clear chapters, with the costs of a random walk worked out.
