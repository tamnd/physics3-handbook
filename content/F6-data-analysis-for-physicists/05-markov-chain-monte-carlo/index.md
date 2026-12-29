---
title: Markov chain Monte Carlo
---

::: figure fig:mcm-opening {fig=f6-05-opening width=1}
Two posteriors of the supernovae of DES-SN5YR below $z = 0.5$ [@sanchez2024; @des2024]. (a) The offset $\Delta$ and the deceleration $q_0$ of Chapter 4, on its grid of 128 by 120 cells. Every eighth cell along each axis is drawn as a dot, and only 29 of the 240 dots fall inside the curve that holds 95 percent. (b) Twenty offsets, one for each bin of 47 or 48 supernovae in redshift. The bars are the exact answer, the weighted mean of each bin with its standard deviation. The dots come from one chain of 100 000 steps that moved all twenty offsets at once. A grid of 100 cells along each axis would need $10^{40}$ cells.
:::

Chapter 4 computed every posterior on a grid. For the offset $\Delta$ of the moduli and the deceleration $q_0$, the grid had $128 \times 120 = 15\,360$ cells. The program evaluated the posterior in each one (@sec:bay-grid). Panel (a) of @fig:mcm-opening shows how little of that work counted. Of the 240 dots, 211 lie outside the curve that holds 95 percent of the posterior. The grid spends most of its time where the posterior is negligible.

In two dimensions this costs little, 15 360 sums over the 955 supernovae. In twenty dimensions it is hopeless. Panel (b) splits the 955 supernovae into 20 bins of redshift and gives each bin its own offset about the curve of Chapter 4. A grid of 100 cells along each axis needs $100^{20} = 10^{40}$ cells for this posterior. At one microsecond per cell that is $10^{34}$ seconds, far longer than the age of the universe, $4 \times 10^{17}$ seconds. The dots of panel (b) come from 100 000 evaluations of the posterior. They agree with the exact means to within 0.06 of a standard deviation.

The program behind those dots never builds a grid. It walks through the space of the parameters, one step at a time. Each step goes to a nearby point, and a rule of chance decides whether to move there or to stay. The rule is built so that the walk visits each region as often as the posterior asks. After many steps, the points of the walk are a sample of the posterior. Their histogram gives its shape, their mean its mean, their quantiles its intervals. Such a walk is a Markov chain, since each step depends only on the point where the walk stands. Sampling with it is Markov chain Monte Carlo, or MCMC.

F5 Chapter 13 uses the same algorithm in statistical mechanics, to sample the states of a spin model with the weights of Boltzmann. That is where Metropolis and his colleagues invented it, in 1953 [@metropolis1953]. Here the weights are a posterior, and the states are the values of the parameters. The physics differs, but the algorithm is the same.

@sec:mcm-metropolis-hastings builds the Metropolis algorithm and tests it on the posterior of a Poisson mean, whose formula is known. It shows why the algorithm works on a space of three states. It then adds the factor of Hastings for steps that are not symmetric, and runs the chain on the supernovae of Chapter 4. @sec:mcm-tuning chooses the length of the step and derives the acceptance rate on a Gaussian target. It also finds how long the chain takes to forget its start. @sec:mcm-ensemble lets the jerk $j_0$ go free, which turns the posterior into a long, thin valley. There the stretch move of Goodman and Weare walks with 32 walkers at once and needs no step size. @sec:mcm-hamiltonian gives each parameter a momentum and moves the chain along the trajectories of the leapfrog of F5 Chapter 7. @sec:mcm-convergence runs chains on a posterior with false peaks and asks when a chain has converged. The statistic $\hat R$ of Gelman and Rubin compares several chains, and the section shows what it can see and what it cannot. The lab of @sec:mcm-supernova-lab fits the density of matter, $H_0$ and the absolute magnitude to DES-SN5YR with its systematic errors. The code is the Go package `examples/F6/mcmc`, and the simulation `mcmc` writes the chains of the figures. The tests check each sampler on targets whose answers are known, then against the grid of Chapter 4.

## Goals

After this chapter you can:

- explain why a grid fails in many dimensions and a Markov chain does not;
- write the Metropolis algorithm for a posterior, and say why the evidence is never needed;
- show that a kernel with detailed balance keeps its target, and check it on a finite space;
- add the factor of Hastings for a proposal that is not symmetric, and say what goes wrong without it;
- choose the step of a chain from its acceptance rate and its jumps, and recognise a timid chain and a bold one;
- find the burn-in of a chain from its trace and from the log of the posterior;
- run an ensemble of walkers with the stretch move, and say when it beats the Metropolis algorithm;
- run Hamiltonian Monte Carlo with the leapfrog, and choose its step from the limit of stability;
- compute $\hat R$ from several chains, and say what it cannot detect;
- fit a model with a full covariance matrix by MCMC, and report the posterior with a test of convergence.

## Are you ready?

This chapter uses the posterior on a grid and the supernovae of Chapter 4 (@sec:bay-grid). It also uses the slice and the marginal of a correlated posterior (@sec:bay-marginal) and the change of variable of a density (@sec:prb-transform). Its later sections use the leapfrog of F5 Chapter 7 (@sec:ham-leapfrog) and the false minima of Chapter 3 (@sec:nlf-traps). Try the questions.

::: check chk:mcm-ready
1. With a flat prior, 12 counts give the posterior $\mu^{12} e^{-\mu}/12!$. What are its mean and its standard deviation? (@sec:bay-theorem)
2. A grid of 100 cells per axis takes one microsecond per cell. How long does it take for 6 parameters? (@sec:bay-grid)
3. A Gaussian posterior of two parameters has the standard deviations 1 and the correlation 0.9. What is the standard deviation of one of them on a slice at a fixed value of the other? (@sec:bay-marginal)
4. A variable $u$ is uniform on $[1, 2]$. What is the density of $z = u^2$? (@sec:prb-transform)
5. The leapfrog with the step $h$ follows an oscillator of angular frequency $\omega$. For which $h$ is it stable? (@sec:ham-energy)
:::

## Predict

Before you read on, write down your answers. (1) A chain accepts 93 percent of its proposed steps, and another accepts 21 percent. Which of the two explores the posterior faster? (2) A chain starts far from the posterior. Is its first point a sample of the posterior? (3) A posterior is a long, thin valley along a diagonal. Should the steps be as long as the valley, as wide as it, or somewhere between? (4) Four chains from the same start agree to three decimals. Have they found the posterior? @sec:mcm-tuning, @sec:mcm-ensemble and @sec:mcm-convergence give the answers, and @exr:mcm-predict-check asks you to check yours.
