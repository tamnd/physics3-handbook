---
title: Why 3/4?
---

The surface law gave a reason but the wrong exponent. Kleiber's law gives a better exponent but no reason. A physicist wants both. This section looks at three models (@fig:bio-models), each with its assumptions, and tests each against the data.

::: figure fig:bio-models {fig=f1-08-models width=1}
The three models of this section. Left: heat leaves through the surface. Middle: a column and a column four times as tall that bend in the same way under their weight. Right: a branching network of tubes that ends in small units of one size.
:::

## Heat through the surface

The first model is that of Rubner. It assumes that an animal makes as much heat as leaves through its skin. It also assumes one shape for all animals, with skin that is equally warm and equally covered. Then the power grows as the surface, as $m^{2/3}$.

The model works best for small animals, where the heat lost is a large part of the budget. The mammals below 10 kg do give an exponent near 2/3 (@sec:bio-kleiber). But over the whole range the exponent is larger. The model also leans hard on its conditions. Animals differ in fur, fat and the warmth of the skin, so they do not lose the same heat from each square metre. And a resting animal in warm air makes its heat even when it does not need it. So the surface sets how much heat a warm body needs in the cold. It does not say why its cells use the power that they do.

## Elastic similarity

In 1973 Thomas McMahon looked at the bodies of animals as columns and beams [@mcmahon1973]. A tall thin column bends or buckles under its own weight. McMahon assumed that the limbs and the trunk of animals of every size bend by the same fraction of their length. For a column of length $l$ and diameter $d$, this needs
$$ l \propto d^{2/3} . $$ {#eq:bio-elastic}
This is elastic similarity, in the sense of McMahon. The mass grows as $l d^{2}$, so as $d^{8/3}$. Then $d \propto m^{3/8}$, and the cross-section of a limb grows as $d^{2} \propto m^{3/4}$.

The relation is the same as the rule $d \propto L^{3/2}$ of Galileo in Chapter 7, but the two models differ in the mass. Galileo's animal keeps the shape of its body, so $m \propto L^{3}$ and $d/L \propto m^{1/6}$. In McMahon's animal the trunk and the limbs thicken together, so $m \propto l d^{2}$ and $d/l \propto m^{1/8}$. A million times the mass makes the bone 10 times thicker for its length in the first model and 5.6 times in the second (@fig:bio-bones).

The second assumption joins the shape to the power. The force of a muscle grows as its cross-section, and McMahon took the power of the muscles to grow as the cross-section too. So the power grows as $m^{3/4}$. The model also predicts that times, such as the period of a step, grow as $m^{1/4}$.

How does it fare? The bones of most mammals grow in length as about $m^{0.35}$, not as the $m^{1/4}$ of the model (@sec:bio-allometry). Only the cattle and the antelopes come near it. So the shape that the model assumes is not the shape of most mammals, even though their power follows something close to $m^{3/4}$. And the basal rate is mostly the power of the inner organs at rest, not of the muscles.

## Networks that branch

In 1997 Geoffrey West, James Brown and Brian Enquist built a model on the network that carries blood [@west1997]. Blood brings the oxygen that each cell burns, so the power can be no more than the network delivers. The model has three assumptions:

1. The network branches through the whole body and fills its space: each smallest tube feeds a small region of cells around it.
2. The smallest tubes, the capillaries, are the same in a mouse and in a whale, and each delivers the same flow.
3. The network wastes as little energy as possible in pumping the blood.

Take a network that splits each tube into $n$ tubes at each level $k$ (@fig:bio-network). Each tube of level $k + 1$ has the radius $r_{k+1} = \beta r_k$ and the length $l_{k+1} = \gamma l_k$.

::: figure fig:bio-network {fig=f1-08-network width=0.8 interactive=bio-network}
A network of tubes that splits each tube into two at each level. The radius and the length shrink by fixed factors from one level to the next. Only the first levels are drawn.
:::

The assumptions fix $\beta$ and $\gamma$. A network that fills space gives each tube a region of size about $l_k$ around it. The $n^{k}$ tubes of level $k$ fill the same volume at each level, so $n^{k} l_k^{3}$ is the same for all $k$, and $\gamma = n^{-1/3}$. In the large arteries, the least loss of energy needs that the total cross-section stays the same at a branch. Otherwise the pulse of the heart reflects at each branch. So $n r_{k+1}^{2} = r_k^{2}$, and $\beta = n^{-1/2}$.

Now count the blood. The tubes of level $k$ hold the volume $n^{k} \pi r_k^{2} l_k$. From one level to the next this changes by the factor $n \beta^{2} \gamma = n^{-1/3}$, so the largest tubes hold the most. The levels are counted from $k = 0$, the largest tube, to $k = N$, the capillaries. So there are $N_\mathrm{c} = n^{N}$ capillaries, and the radius and length of the largest tube are $r_0 = r_N \beta^{-N}$ and $l_0 = l_N \gamma^{-N}$. The volume of the largest tube is then $\pi r_N^{2} l_N\, n^{N} n^{N/3}$. The sum over all the levels is a fixed multiple of it, so the volume of the blood is
$$ V_\mathrm{b} \propto N_\mathrm{c}^{4/3} . $$ {#eq:bio-network}
The model takes the volume of the blood to grow as the mass, as it does in mammals [@west1997]. So $N_\mathrm{c} \propto m^{3/4}$. Each capillary delivers the same flow of oxygen, so the power grows as $N_\mathrm{c}$, that is as $m^{3/4}$. @exr:bio-network-volume checks the sum.

## What is still open

Each model gets 3/4 only from its assumptions, and each assumption can be tested. The network model explains more than the power. It also predicts how the radius of the aorta and the heart rate change with mass [@west1997]. That is its strength. But real networks do not branch in equal steps. And the model keeps the total cross-section only in the large arteries. In the small tubes, where the blood flows smoothly, the radius shrinks by another factor [@west1997].

The data add two problems. First, the fitted exponent of mammals is about 0.71, not 0.75, and the 95 % intervals of several studies exclude 3/4 (@fig:bio-exponents). Second, the log-log plot is curved, so a single exponent is only an average over a range of masses [@kolokotrones2010]. Dodds, Rothman and Weitz found that the data of small mammals do not reject 2/3. They also found that the arguments for 3/4 need untested assumptions [@dodds2001]. In 2026 there is still no model that all biologists accept.

::: check chk:bio-models
1. Under elastic similarity, $l \propto d^{2/3}$. An animal has 16 times the mass of another. By what factors are its limbs longer and thicker?
2. A network splits each tube into $n = 4$. Find $\beta$ and $\gamma$.
3. Which assumption of the network model fixes the size of the capillaries? What would change if large animals had larger capillaries?
:::
