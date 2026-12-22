---
title: Allometry
---

A male fiddler crab waves one huge claw to court the females. A young male has a small claw, in proportion to its small body. So when does the claw become huge? It grows faster than the rest of the body, all the time. This section measures such growth with one number.

## A power law of growth

In 1932 Julian Huxley weighed 401 male fiddler crabs of the species *Uca pugnax* [@huxley1932]. He sorted them by the mass $x$ of the body without the large claw. For each group he gave the mean of $x$ and the mean mass $y$ of the large claw. @fig:bio-crab shows the 15 groups of the young crabs, up to a body of about 1 g, on log axes.

::: figure fig:bio-crab {fig=f1-08-crab width=0.8}
The mean mass of the large claw of young male fiddler crabs against the mean mass of the rest of the body, on log axes. The line in the accent is the fit by least squares to the logarithms. The dashed line has the slope 1 of a claw that keeps its share of the body.
:::

The points lie on a straight line, so the claw follows a power law,
$$ y = C x^{\alpha} , $$ {#eq:bio-allometric}
with a constant $C$ and an exponent $\alpha$. Take the logarithm of both sides: $\log y = \log C + \alpha \log x$. On log axes this is a line with the slope $\alpha$. The fit by least squares to the logarithms gives $\alpha = 1.626 \pm 0.015$. Huxley gave 1.62. When the body of a young crab doubles, its claw grows by the factor $2^{1.63} = 3.1$.

What does the slope mean? A claw that kept its share of the body would grow as the body, with $\alpha = 1$. That is the dashed line. Growth with $\alpha \ne 1$ changes the shape, and it is called **allometric scaling**, or allometry. Growth with $\alpha = 1$ for masses is isometric scaling, the case of Chapter 7. The crab is allometric: its claw gets a larger and larger share of its body.

Huxley's law needs care at its ends. It fits the means of groups, not each crab, and it holds over one stage of life. Above a body of about 1 g the claw of *Uca pugnax* still grows faster than the body, but with a smaller exponent. @exr:bio-crab-phase2 finds it.

## Two kinds of comparison

The crab compares one animal with itself as it grows. Most of this chapter compares grown animals of different species, from a shrew to an elephant. The same law, @eq:bio-allometric, describes both, with the mass $m$ of the animal in place of $x$. The exponents of the two kinds of comparison need not agree, and the data of one kind say nothing about the other.

With masses, the exponents of Chapter 7 change by a factor of three. For animals of one shape, a length grows as $m^{1/3}$ and an area as $m^{2/3}$. A measured exponent that differs from these shows how the shape changes with size.

## The bones of large animals

Galileo argued that a large animal needs bones thicker for their length, and Chapter 7 found the rule for the same stress, $d \propto L^{3/2}$. Do real animals follow it? In 1979 Alexander and three colleagues measured the leg bones of 37 species of mammals, from shrews to the elephant [@alexander1979]. Across all of them, the length grows about as $m^{0.35}$ and the diameter as $m^{0.36}$.

These exponents are close to the $1/3$ of one shape. So the bones of mammals keep almost the same shape over a large range of size. @fig:bio-bones draws what this means for an animal a million times heavier than a small one. Each bone is drawn to the same length, so only its thickness for its length shows.

::: figure fig:bio-bones {fig=f1-08-bones width=1}
A leg bone of a small animal and three bones of an animal a million times heavier, all drawn to one length. The measured bone has the exponents of Alexander and colleagues. Elastic similarity is the model of @sec:bio-models. The bone of the same stress is the rule of Galileo.
:::

The bone of the same stress would be 10 times thicker for its length. The real bone is only 15 % thicker. So large animals must keep their bones whole in another way, and Chapter 7 gave it: they stand and run with straighter legs, so the muscles and the bones carry less force. The shape of the bone hardly changes, but the posture does.

The fit hides differences between groups of animals. In one family, the Bovidae of cattle and antelopes, the exponents of the length are much nearer 1/4, the value of elastic similarity [@alexander1979]. A single exponent for all mammals is an average over such groups.

::: check chk:bio-allometry
1. A claw grows as $y \propto x^{1.6}$. The body grows by the factor 3. By what factor does the claw grow?
2. A part of a growing animal has a mass that grows as $m^{0.5}$, where $m$ is the mass of the animal. Is this isometric or allometric growth? Does the part get a larger or a smaller share of the body?
3. The length of a bone grows as $m^{0.35}$ and its diameter as $m^{0.36}$. By what factor does the diameter over the length change, for an animal 1000 times heavier?
:::
