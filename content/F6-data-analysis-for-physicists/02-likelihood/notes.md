---
title: Notes
---

## History

::: note {for=history}
Least squares is older than the likelihood. Adrien-Marie Legendre published it in 1805 as a convenient rule for the orbits of comets [@stigler1986]. Carl Friedrich Gauss gave it a reason in 1809. He asked which law of errors makes the mean of several readings the most probable value, and found the Gaussian. Then the most probable values of any parameters are those of least squares. That is the argument of @eq:lik-chi2, read in the other direction.
:::

::: note {for=history}
Ronald Fisher proposed the method of this chapter as a student, in a paper of 1912 on fitting curves to frequencies [@aldrich1997]. He then spoke of the most probable values of the parameters. Over ten years he came to see that this was wrong, for the reason of @sec:lik-function. In 1921 he gave the quantity a name of its own, likelihood, because it is not a probability. His paper of 1922 built a general method on it [@fisher1922foundations]. That paper also set out the properties that make an estimate good, which Chapter 3 meets.
:::

::: note {for=history}
Karl Pearson introduced his chi-square in 1900, to test how well counts agree with a theory [@pearson1900]. The two rules for the variance of a bin, from the count or from the model, were long used side by side. In 1984 Steve Baker and Robert Cousins showed physicists how both go wrong for bins with few counts [@baker1984]. They proposed the Poisson likelihood of @sec:lik-least-squares in a form that can also judge the fit. Most fits to histograms in particle physics now follow them.
:::

## Where it goes

The rest of this chapter fits a peak on a background from the events themselves and reads an interval from the shape of $\ln L$. Chapter 3 fits models that are not linear in their parameters and asks how good an estimate can be. Chapter 4 adds a prior to the likelihood and gives a probability for the parameter, which the likelihood cannot give (@sec:lik-function). Chapter 7 turns the ratio of two likelihoods into a test. Chapter 8 handles parameters that the question does not ask about, such as the level of the background, through the profile likelihood.

Maximum likelihood, the score and the properties of estimators are treated as mathematics in math3:P2. The convergence of Newton's method is treated in math3:C1.

## Other books

Cowan [@cowan1998] gives maximum likelihood and least squares a chapter each, with examples from particle physics. His treatment of binned fits is close to this chapter. Sivia and Skilling [@sivia2006] reach the same estimates from the Bayesian side and explain why the two sides so often agree. Behnke and his coauthors [@behnke2013] show the fits that the LHC experiments run every day. The statistics review of the Particle Data Group [@navas2024] lists the main results on a few pages.
