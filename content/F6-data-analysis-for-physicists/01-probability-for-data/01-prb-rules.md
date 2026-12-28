---
title: What a probability is
---

A muon passes through the detector, and a program decides whether the track it left is a muon. The makers of the program say it identifies real muons with the probability 0.95. What does that number claim, and how could you test it?

## Two readings

The first reading is a frequency. Send many real muons through the detector and count how many the program accepts. The fraction that pass wanders at first and then settles. The probability is the number it settles toward. @fig:prb-frequency shows simulated trials of this kind, each passing with the probability 0.94. After 10 trials the fraction can be anywhere from 0.8 to 1. After 10 000 it lies within a few thousandths of 0.94.

::: figure fig:prb-frequency {fig=f6-01-frequency width=1}
Simulated data. The fraction of passes after $n$ trials, each passing with the probability $\varepsilon = 0.94$, for $n$ from 10 to 10 000 on a logarithmic axis. The dashed line is 0.94, and the shaded band is $0.94 \pm \sqrt{0.94 \times 0.06/n}$, which narrows as $n$ grows. The fraction swings widely at first and then stays close to the line.
:::

The second reading is a degree of belief. Ask instead for the probability that the mass of the Higgs boson lies between 124 and 126 GeV. There is one Higgs boson and one true mass. No repeated trial can make the statement true in a fraction of cases. Here a probability is a number from 0 to 1 that measures how strongly the data and what else we know support the statement [@sivia2006; @gregory2005]. A probability of 0.95 then says that we would bet 19 to 1 on it.

The two readings answer different questions, and statisticians argue about which to use where. For the work of this book the main fact is that both obey the same rules. The frequency reading is natural for a detector, which sees millions of muons. The degree of belief is natural for a parameter of nature, and Chapter 4 builds inference on it. Each chapter says which reading it uses.

## The sum and product rules

Write $P(A)$ for the probability of a statement $A$, such as "the candidate passes", and $\bar{A}$ for its negation. Two rules hold in both readings. The sum rule says that a statement and its negation share the whole:
$$ P(A) + P(\bar{A}) = 1 . $$ {#eq:prb-sum}
The product rule gives the probability that two statements are both true. It needs the conditional probability $P(A \mid B)$, the probability of $A$ when $B$ is known to be true:
$$ P(A \text{ and } B) = P(A \mid B)\,P(B) . $$ {#eq:prb-product}
Read it as a count. Of all candidates, the fraction $P(B)$ are real muons. Of those, the fraction $P(A \mid B)$ pass. So the fraction that are real and pass is the product. The rule is also the definition of a conditional probability, $P(A \mid B) = P(A \text{ and } B)/P(B)$ when $P(B) > 0$.

Two statements are independent when knowing one does not change the probability of the other: $P(A \mid B) = P(A)$. Then the product rule becomes $P(A \text{ and } B) = P(A)\,P(B)$. The next section uses this for the four leptons of one event. For two statements that cannot both be true, the sum rule extends to $P(A \text{ or } B) = P(A) + P(B)$. In general the overlap counts twice, and $P(A \text{ or } B) = P(A) + P(B) - P(A \text{ and } B)$.

## Bayes' theorem

The product rule can be written in two orders, since "$A$ and $B$" is the same statement as "$B$ and $A$". Setting the two equal gives
$$ P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)} . $$ {#eq:prb-bayes}
This is **Bayes' theorem**. It turns a probability of $B$ given $A$ into a probability of $A$ given $B$. The denominator comes from the sum rule over the two cases $A$ and $\bar{A}$:
$$ P(B) = P(B \mid A)\,P(A) + P(B \mid \bar{A})\,P(\bar{A}) . $$ {#eq:prb-total}
A detector gives probabilities of the first kind: how often a real lepton passes. An analysis wants the second kind: how likely a candidate that passed is to be real.

::: figure fig:prb-tree {fig=f6-01-tree width=1}
The tree of one lepton candidate. It is real with the probability 0.1 and fake with 0.9. A real lepton passes the identification with the probability 0.95, and a fake one with 0.01. Each leaf carries the product of the probabilities along its branches: 0.095, 0.005, 0.009 and 0.891. The two leaves where the candidate passes are in the accent.
:::

::: example ex:prb-lepton-id (Is the candidate real?)
Of the tracks that look like an electron, one in ten is a real electron. The rest are fakes, mostly pions and photons that convert in the material. The identification accepts a real electron with the probability $\varepsilon = 0.95$ and a fake with the probability 0.01. A candidate passes. What is the probability that it is a real electron?

*Estimate.* The test is good, so the answer should be high. But fakes outnumber real electrons nine to one, so it cannot be as high as 0.95.

*Solve.* @fig:prb-tree follows one candidate. By the product rule the probability that it is real and passes is $0.95 \times 0.1 = 0.095$. The probability that it is fake and passes is $0.01 \times 0.9 = 0.009$. By @eq:prb-total a candidate passes with $P(\text{pass}) = 0.095 + 0.009 = 0.104$. Bayes' theorem gives
$$ P(\text{real} \mid \text{pass}) = \frac{0.095}{0.104} = 0.913 . $$
About one passing candidate in eleven is a fake.

*Check.* The four leaves of the tree add up to $0.095 + 0.005 + 0.009 + 0.891 = 1$, as the sum rule demands. A test with no fakes at all would give 1. A test that passes fakes as often as real electrons would give back the base rate 0.1.
:::

The answer depends on the fraction of real electrons before the test, $P(\text{real}) = 0.1$ here. This fraction is called the base rate. In a sample where only one candidate in a hundred is real, the same test gives $P(\text{real} \mid \text{pass}) = 0.0095/(0.0095 + 0.0099) = 0.49$. Half the passing candidates are then fakes, though the test has not changed. A test that seems good can be useless on a sample where what it seeks is rare.

## Where the rules fail

The rules are exact. What fails is the numbers put into them. The fake rate 0.01 is measured on one sample of pions and photons, and it may differ on another, with other momenta or another mix. Independence fails when two tests share a cause: two identifications that both use the same calorimeter will tend to pass the same fakes. And $P(B \mid A)$ is not $P(A \mid B)$. A real electron passes with the probability 0.95, but a passing candidate is real with 0.913, or with 0.49 in the second sample. Confusing the two is common enough to have a name, the transposed conditional. Chapter 4 meets it again in the claim that a small probability of the data is a small probability of the hypothesis.

::: check chk:prb-rules
1. A die is fair. Use the sum rule to find the probability that one throw does not give a six.
2. In @ex:prb-lepton-id, what is the probability that a candidate fails the identification?
3. A candidate fails the identification. Use Bayes' theorem to find the probability that it is nevertheless real.
:::
