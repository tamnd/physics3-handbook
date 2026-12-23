---
title: Constants that moved
---

Michelson's interval missed the speed of light by three of its own half-widths. Was he careless, or is that common? A test needs many results with stated uncertainties, each checked later against a value known far better. The recommended values of the fundamental constants provide such a test. In 1929 Birge combined all the good measurements of the constants into one consistent set [@birge1929]. Since 1973 the CODATA Task Group has done the same, every four years since 1998 [@mohr2025]. Each recommended value comes with a standard uncertainty. So each one makes a claim about the next.

## The charge of the electron

@fig:sys-opening follows the elementary charge $e$. Millikan's oil drops gave $e = (4.774 \pm 0.009) \times 10^{-10}$ esu in 1913 [@millikan1913, p. 140] and the same value with $\pm 0.005$ in 1917 [@millikan1917, p. 235]. In coulombs this is $\qty{1.5924e-19}{C}$, low by 0.61 percent. That is 5.84 times the stated uncertainty of 1917, although Millikan called his uncertainty a limit. Birge kept the oil-drop value in his review of 1929.

Then X rays gave a different answer. Bearden measured X-ray wavelengths with a ruled grating and found $e = 4.806 \times 10^{-10}$ esu in 1931. He called his values of $e$ and of the Avogadro constant "entirely too high" and suspected the crystals [@bearden1931, p. 1229]. His $e$ was in fact high by only 0.058 percent. The larger error was in the oil drops. A drop falls through the air at a speed set by the viscosity of the air, and the charge found from a drop grows as the 3/2 power of that viscosity. New measurements showed that the viscosity Millikan used "was seriously in error" [@birge1941, p. 117]. DuMond and Cohen later traced the unstable values of 1929 to 1939 to this single input [@dumond1953, p. 704]. Millikan's budget held no line for it, because he trusted the number.

Panel (b) of @fig:sys-opening has a second jump. The reviews of 1955 and 1963 lie 72 and 48 parts per million below the exact value, 3.8 of their own standard uncertainties each. In 1969 the value rose by 57 parts per million, 4.6 times the uncertainty of 1963. The new input was the ac Josephson effect. A junction of two superconductors in microwaves of frequency $f$ shows voltage steps of $f/K_\mathrm{J}$, with $K_\mathrm{J} = 2e/h$. Its value of $2e/h$, with the hyperfine splitting of hydrogen, gave a larger fine-structure constant than the deuterium fine structure used in 1963 [@taylor1969, p. 476].

The electrical units still carry a trace of this history. From 1990 every laboratory kept the volt with the conventional value $K_\mathrm{J\text{-}90} = \qty{483597.9}{GHz/V}$, and the ohm with $R_\mathrm{K\text{-}90} = \qty{25812.807}{\Omega}$ for the von Klitzing constant $h/e^2$ [@bipm2019]. Chapter 1 used both effects in the Kibble balance (@sec:msr-kilogram). Since $h$ and $e$ were fixed in 2019, $2e/h$ is exact, $\qty{483597.848}{GHz/V}$ to nine digits. The conventional value was too large by 1.07 parts in $10^7$, and $R_\mathrm{K\text{-}90}$ too small by 1.78 parts in $10^8$. Every voltage measured against a Josephson standard from 1990 to 2019 carried this offset, the same in every laboratory.

## Shifts in units of the old uncertainty

A recommended value $x_\mathrm{old}$ with standard uncertainty $u_\mathrm{old}$ is later replaced by $x_\mathrm{new}$. Measure the change in units of the old uncertainty:

$$ z = \frac{x_\mathrm{new} - x_\mathrm{old}}{u_\mathrm{old}} . $$ {#eq:sys-shift}

Suppose that $u_\mathrm{old}$ described every error of the old value, and that the new value is much more accurate. Then $x_\mathrm{new}$ is close to the true value, and $z$ closely follows a standard normal distribution. A shift larger than 1 in size then has the chance 0.32, larger than 2 the chance 0.046, and larger than 3 the chance 0.0027. Suppose instead that the new adjustment keeps all the data of the old one and adds more. Its error then shares part of the old error, and the standard deviation of $z$ is $\sqrt{1 - (u_\mathrm{new}/u_\mathrm{old})^2}$, below 1. Either way, large shifts should be rare.

::: example ex:sys-shift
**The fine-structure constant from 2006 to 2010.** CODATA recommended $\alpha^{-1} = 137.035\,999\,679(94)$ in 2006 and $137.035\,999\,074(44)$ in 2010 [@mohr2008; @mohr2012]. How far did it move?

The change is $x_\mathrm{new} - x_\mathrm{old} = -6.05 \times 10^{-7}$, or $-4.41$ parts in $10^9$. With @eq:sys-shift,
$$ z = \frac{-6.05 \times 10^{-7}}{9.4 \times 10^{-8}} = -6.44 . $$
The new uncertainty is 0.47 of the old one, so the new value is only twice as accurate, which makes a large $z$ rarer still. A normal shift reaches $|z| \geq 6.44$ with the chance $1.2 \times 10^{-10}$. The cause was in the theory of the magnetic moment of the electron, from which $\alpha$ is found. A coefficient of its eighth-order term, computed numerically, had an error. After the closing date of 2006, a recalculation changed it from $-1.7283(35)$ to $-1.9144(35)$ [@mohr2012, p. 1546]. @exr:sys-alpha-term shows that this change alone predicts a shift of about the observed size.
:::

@fig:sys-shifts collects all such shifts of eight constants: $h$, $e$, $G$, $N_\mathrm{A}$, $\alpha^{-1}$, $m_\mathrm{e}$, $R_\infty$ and $k$. It takes every pair of successive adjustments from 1973 to 2022 in which the older value was not exact, 60 shifts in all. A normal distribution predicts 19.0 shifts larger than 1 in size, 2.73 larger than 2, and 0.16 larger than 3. The adjustments show 33, 9 and 5. The root mean square of the 60 values of $z$ is 1.87, not 1. The 31 pairs in which the new uncertainty is below a third of the old one give 1.81, so the excess does not come from the pairs of similar accuracy.

::: figure fig:sys-shifts {fig=f2-12-shifts width=1}
The shifts $z$ of @eq:sys-shift for eight constants between successive CODATA adjustments from 1973 to 2022, 60 values from `codata-history`. The histogram has cells of width 1. The curve is 60 times the standard normal density, which the shifts would follow if each old uncertainty were right and each new value much more accurate. The centre holds fewer shifts than the curve, the cells from 1 to 2 in size hold more, and five shifts lie beyond 3 in size. The two largest are labelled.
:::

The 60 shifts are not 60 independent tests. One adjustment moves $h$, $e$, $N_\mathrm{A}$ and $m_\mathrm{e}$ together, because they rest on the same experiments: from 1973 to 1986 they moved by $-2.79$, $-2.58$, $+2.96$ and $-3.07$. A shared error does not average away (@sec:cmb-correlated), and it does not count as several pieces of evidence either. Still, the excess is plain in the constants that move alone. $R_\infty$ moved by $-5.35$ from 2014 to 2018. That adjustment took in new hydrogen spectra and the size of the proton found from muonic hydrogen, which it had left out in 2014 [@tiesinga2021, p. 025010-54].

Sometimes the new uncertainty is larger than the old. This happened in 7 of the 60 pairs. For $G$ from 1986 to 1998 the uncertainty grew by a factor of 11.8 [@mohr2000]. In those years a value of $G$ from the PTB, the German national laboratory, differed from the others by about 50 standard uncertainties [@bailey2017, p. 11]. A larger new uncertainty is an admission that the old one was too small. @sec:cmb-big-g found the same disagreement in the modern values of $G$.

## How well do physicists judge their uncertainties?

Henrion and Fischhoff asked this question in 1986 [@henrion1986]. For each set of results they counted how often a later, better value fell inside the central half of the stated distribution, and how often far outside it. For a normal distribution with the right width, half of the later values fall within $\pm 0.67u$, and 2 percent fall beyond $\pm 2.33u$. For the recommended values of 1928 to 1973, the two fractions were 22 percent and 57 percent. Their Birge ratio, the ratio of observed to expected scatter (@sec:cmb-consistency), was 7.42 [@henrion1986, p. 794]. For the speed of light from 1875 to 1958 the fractions were 41 percent and 11 percent, with a Birge ratio of 1.42.

@fig:sys-light shows those values of the speed of light. From 1932 to 1940 four results lay between 299 771 and 299 776 km/s, and Birge recommended 299 776 km/s in 1941. His value was 16.5 km/s below the modern one, 2.8 standard uncertainties. From 1947 on the new results came out on average about 16 km/s above his value, close to the modern one, and stayed there. Henrion and Fischhoff point to a mechanism. A recommended value can lead experimenters to discard or adjust results that disagree with it. Franklin called the clustering that follows the bandwagon effect [@henrion1986, p. 796].

::: figure fig:sys-light {fig=f2-12-light width=1}
Measurements of the speed of light from 1874 to 1958 in `light-speed-history`, from Birge's table of 1941 and Aslakson's review [@birge1941; @aslakson1964], as the difference from the exact value in km/s. Birge's probable errors are turned into standard uncertainties by $1/0.6745$. The later uncertainties are drawn as printed, since most sources do not state their kind. (a) All 32 values; the five before 1903 lie 60 to 200 km/s above zero. (b) The values from 1920 on. Four values from 1932 to 1940 lie 16 to 22 km/s below zero, with bars that end below it. The hollow circle is Birge's recommended value of 1941. From 1947 on the values lie near zero.
:::

Bailey looked at 41 000 measurements of 3200 quantities [@bailey2017]. For two results $x_i$ and $x_j$ of the same quantity he formed $z_{ij} = |x_i - x_j|/\sqrt{u_i^2 + u_j^2}$, the $\lvert \zeta \rvert$ of @sec:cmb-two-results. For the 320 measurements of seven constants, 14 percent of the pairs disagree by more than 3, where a normal law allows 0.27 percent. And 2.9 percent disagree by more than 10 [@bailey2017, p. 5]. The tails are heavy, like those of a Student $t$ distribution with about two degrees of freedom. An unknown systematic effect explains them. Each experiment has its own, of a size its budget does not state. Results spread by normal laws of many different widths together have heavy tails.

::: check chk:sys-history
1. CODATA gave $G = 6.674\,08(31) \times 10^{-11}$ in 2014 and $6.674\,30(15) \times 10^{-11}$ in 2018, in m³ kg⁻¹ s⁻². Find $z$.
2. The values of $h$ and $e$ moved by almost the same $z$ in every adjustment. Why does that make the histogram of @fig:sys-shifts look more certain than it is?
3. A result has a heavy-tailed error, like Bailey's constants. Is a disagreement of 4 standard uncertainties a reason to doubt it?
:::
