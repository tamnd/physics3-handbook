---
title: Notes
---

## History

::: note {for=history}
The algorithm of @sec:mcm-metropolis-hastings was born in Los Alamos. In 1953 Nicholas Metropolis and four colleagues computed the equation of state of a liquid of hard disks on the MANIAC computer [@metropolis1953]. The four were Arianna and Marshall Rosenbluth and Augusta and Edward Teller. They moved one particle at a time and accepted the move with the weight of Boltzmann. F5 Chapter 13 uses the same rule for spin models. The name of the method comes from its first author.
:::

::: note {for=history}
W. Keith Hastings, a statistician at the University of Toronto, generalised the rule in 1970 to proposals that are not symmetric [@hastings1970]. He also set it in the language of statistics. For twenty years few statisticians used it. The change came around 1990, when fast computers met the Gibbs sampler and Bayesian models with many parameters. Roberts, Gelman and Gilks found the step that gives 23.4 percent in 1997 [@roberts1997].
:::

::: note {for=history}
Jonathan Goodman and Jonathan Weare, at the Courant Institute in New York, proposed ensemble samplers that do not change under linear maps in 2010 [@goodman2010]. Daniel Foreman-Mackey and colleagues released `emcee`, a short Python package of the stretch move, in 2013 [@foremanmackey2013]. It spread through astronomy within a few years.
:::

::: note {for=history}
Hamiltonian Monte Carlo came from lattice field theory. In 1987 Simon Duane, Anthony Kennedy, Brian Pendleton and Duncan Roweth needed to sample the fields of quantum chromodynamics on a lattice [@duane1987]. They joined the molecular dynamics of the fields to an accept step of Metropolis, and called the result hybrid Monte Carlo. Radford Neal brought it to statistics in the 1990s, and his review of 2011 is still the standard account [@neal2011]. The program Stan, released in 2012, made it the default sampler for many statisticians.
:::

::: note {for=history}
Andrew Gelman and Donald Rubin proposed in 1992 to run several chains from scattered starts and to compare them [@gelman1992]. Their potential scale reduction became a standard test of convergence. In 2021 Aki Vehtari and colleagues refined it with split chains and ranks, and asked for the stricter threshold 1.01 [@vehtari2021].
:::

::: note {for=history}
Marc Betoule and colleagues introduced the compression of a Hubble diagram into nodes in 2014 [@betoule2014]. Their joint analysis of light curves held 740 supernovae from SDSS-II, SNLS and other surveys. They showed that the moduli at a few dozen nodes in $\ln z$, with their covariance, keep the cosmology of the full diagram for smooth models.
:::

## Where it goes

@sec:mcm-hamiltonian borrowed the leapfrog of F5 Chapter 7, and its stability limit (@sec:ham-energy). Chapter 6 gives the error of a mean from a chain whose points are correlated. It also gives the number of independent points that a chain is worth. F5 Chapter 13 uses the Metropolis algorithm to sample the states of a spin model at a temperature. Chapter 10 needs the evidence, which a chain does not give, and computes it in other ways. Chapter 13 combines values of $H_0$ that disagree, such as those of the labs of Chapters 4 and 5 and of Planck.

Markov chains and their convergence are treated as mathematics in math3:C13.

## Other books

Gelman and colleagues [@gelman2013] treat the Metropolis algorithm, its tuning and its tests for working statisticians. MacKay [@mackay2003] explains Monte Carlo methods for physicists in a few clear chapters, with the costs of a random walk worked out.
