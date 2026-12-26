---
title: Notes
---

## History

::: note {for=history}
Robert Griesemer, Rob Pike and Ken Thompson began to design Go at Google in 2007. The language was made public in 2009 [@donovan2015]. Version 1.0 came in 2012 with a promise that programs written for it would keep compiling. The tool `gofmt` was there from the start, so that no team would argue about layout. The test tool, with its `Test` functions and its tables, followed the same aim of one plain way to do each job.
:::

::: note {for=history}
The board that studied the loss of the Mars Climate Orbiter reported on 10 November 1999 [@mcomib1999]. It named the root cause as the failure to use metric units in a ground software file of small forces. The interface documents required metric units there. The firings that cleared the momentum of the reaction wheels came 10 to 14 times more often than the navigators expected. So the small errors added up. The board also named the processes that should have caught the fault. The ground software was not checked well enough, and the doubts of the navigators about their solutions were reported only informally and never resolved. The second finding is the one this chapter takes up. A check that nobody runs does not exist.
:::

::: note {for=history}
Linus Torvalds wrote git in 2005, when the Linux kernel lost the free use of the tool that had kept its history [@chacon2014]. He aimed at speed, a simple design and many branches growing at once, for a project as large as the kernel. The search by halving is far older: it is the bisection method of root finding, which Chapter 3 builds. Git applies it to a history, where each run of the test is costly and the number of runs is what matters.
:::

## Where it goes

Chapter 2 opens the `float64` and shows where its 16 digits come from and when they run out. Chapter 6 returns to the Euler loop of this chapter and builds methods of higher order, tested by the convergence test of @sec:gop-tests. Chapter 7 shows why a method can have a small error at each step and still drift over a long run. The order of a method and the error of Euler's method are treated as mathematics in math3:C1. Taylor's theorem with its remainder, on which @eq:gop-bound and the order rest, is in math3:N1.

The floor that rounding puts under a short step is the subject of Chapter 2. Chapter 3 finds roots by the same halving that `git bisect` uses on a history. Chapter 12 draws random numbers from a seeded generator, so that its runs can be repeated as @sec:gop-version-control asks. The benchmark of @sec:gop-debugging returns whenever a method of higher order claims to be cheaper for the same error.

## Other books

Donovan and Kernighan [@donovan2015] is the standard book on Go. Its Chapter 11 covers tests, tables of cases and coverage. Newman [@newman2013] teaches computational physics in Python and covers most of the methods of this volume with worked programs; his Chapter 8 steps ordinary differential equations. Press and his coauthors [@press2007] give the methods with code and much advice on when they fail. Chacon and Straub [@chacon2014] teach git and are free to read; their Chapter 7 covers the search by bisection.
