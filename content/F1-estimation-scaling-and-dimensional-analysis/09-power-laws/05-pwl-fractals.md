---
title: Fractal dimension
---

A power law can also describe a shape. How long is the coast of Great Britain? The answer depends on the ruler, and the way it depends is a power law. Its exponent gives a new kind of dimension.

## The length of a coast

Walk along the coast with a pair of dividers of opening $G$. Start at a point of the coast, and find the next point of the coast at the distance $G$. Repeat until you come back to the start. The length $L$ is the number of steps times $G$, plus the last short step.

@fig:pwl-coastline does this on the coast of the island from `coastline-gb`, a public map of the world at the scale 1:10 million [@naturalearth2022]. With $G = 160$ km the walk has 16 steps and $L = 2564$ km. With $G = 10$ km it has 540 steps and $L = 5410$ km. A shorter opening follows smaller bays, so the length grows as the opening gets smaller.

::: figure fig:pwl-coastline {fig=f1-09-coastline width=1}
The coast of the island of Great Britain from `coastline-gb`, walked with dividers of three openings $G$. The grey line is the coast, and the line in the accent joins the steps of the walk. Under each map are $G$ and the length $L$ of the walk.
:::

Richardson measured coasts and land frontiers in this way. Mandelbrot noted that his lengths follow a power law of the opening [@mandelbrot1967]:
$$ L(G) = C \, G^{1 - D_\text{f}} , $$ {#eq:pwl-richardson}
where $C$ is a constant. On log-log axes $L$ against $G$ is a line with the slope $1 - D_\text{f}$. For a smooth curve, such as a circle, the length tends to a limit as $G$ gets smaller, so $D_\text{f} = 1$. For a coast the length keeps growing, and $D_\text{f}$ is larger than 1.

The number $D_\text{f}$ is the **fractal dimension** of the curve. A curve with $1 < D_\text{f} < 2$ is rougher than a line and does not fill an area. From Richardson's data Mandelbrot gives 1.25 for the west coast of Britain [@mandelbrot1967]. He gives 1.13 for the coast of Australia and 1.02 for the coast of South Africa.

@fig:pwl-richardson plots the lengths of five walks, with $G$ from 10 to 160 km. The fit by least squares has the slope $-0.274 \pm 0.013$, so $D_\text{f} = 1.27 \pm 0.01$. That is near Mandelbrot's 1.25 for the west coast.

::: figure fig:pwl-richardson {fig=f1-09-richardson width=0.8}
The length of the walk round Great Britain against the opening of the dividers, on log axes, with the fit of @eq:pwl-richardson by least squares.
:::

The law holds only between two limits. The map has no detail smaller than about 1 km, so for $G$ near 1 km the length stops growing. For $G$ near the size of the island, a walk has only a few steps. The range from 10 to 160 km is a factor of 16, so a fractal dimension needs its range as well as its value.

## Counting boxes

The dividers need a line that you can walk along. Box counting works for any set of points. Cover the map with a grid of squares of side $\varepsilon$, and count the number $N$ of squares that the coast touches. For a smooth line, $N$ grows as $1/\varepsilon$ when $\varepsilon$ gets smaller. For an area it grows as $1/\varepsilon^{2}$. For a set of fractal dimension $D_\text{f}$,
$$ N(\varepsilon) \propto \varepsilon^{-D_\text{f}} . $$ {#eq:pwl-box-count}

::: figure fig:pwl-box-count {fig=f1-09-box-count width=1 interactive=pwl-box-count}
Left: the squares of side 40 km that the coast of Great Britain touches. Right: the number of such squares against their side, on log axes, with the fit by least squares. The dot in the accent is the grid on the left.
:::

In @fig:pwl-box-count the coast touches 134 squares of side 40 km. For sides of 10, 20, 40, 80 and 160 km the counts are 677, 293, 134, 53 and 21. The fit gives $D_\text{f} = 1.25 \pm 0.03$. The two methods agree within their uncertainties. The five counts come from one coast and are not independent, so these uncertainties are only a guide.

## The Koch curve

A coast is rough at many scales, but its shape repeats only on average. A curve made by a rule can repeat its shape exactly. Start with a segment of length 1. Cut it in three, and put two sides of an equilateral triangle in place of the middle third. Then do the same to each new segment, again and again.

::: figure fig:pwl-koch {fig=f1-09-koch width=1 interactive=pwl-koch}
The first four steps of the Koch curve. At each step each segment is cut in three, and the middle third is replaced by two sides of an equilateral triangle.
:::

After $k$ steps the curve has $4^{k}$ segments of length $3^{-k}$, as in @fig:pwl-koch. So its length is $(4/3)^{k}$, and it grows without limit.

::: example ex:pwl-koch (The dimension of the Koch curve)
Find the fractal dimension of the Koch curve from @eq:pwl-richardson.

*The walk.* Dividers of opening $G = 3^{-k}$ step from corner to corner of step $k$. So $L = (4/3)^{k}$ at $G = 3^{-k}$.

*The exponent.* @eq:pwl-richardson with $C = 1$ asks for $(4/3)^{k} = 3^{-k(1 - D_\text{f})}$. Take the logarithms: $k \ln 4 - k \ln 3 = k (D_\text{f} - 1) \ln 3$. So $D_\text{f} = \ln 4/\ln 3 = 1.26$.

*Check.* Count boxes of side $\varepsilon = 3^{-k}$. Each segment needs about the same small number of boxes, so $N \propto 4^{k} = \varepsilon^{-\ln 4/\ln 3}$, as @eq:pwl-box-count asks.

*Meaning.* The Koch curve and the coast of Britain have nearly the same dimension. The curve has it at every scale, and the coast only from about 10 to 160 km.
:::

## The mass of a crumpled ball

A fractal dimension can also relate a mass to a size. For a solid ball the mass grows as the cube of the diameter $d$. A flat sheet of paper has a mass that grows as $d^{2}$. Crumple sheets of different sizes into balls, and the mass $m$ grows as
$$ m \propto d^{D_\text{f}} , \qquad 2 < D_\text{f} < 3 . $$ {#eq:pwl-mass-diameter}
A crumpled ball is mostly air, and a larger ball has more air in it.

Hayase and colleagues crumpled sheets of tracing paper by hand and scanned the balls by X-rays. The mass against the size of the balls gave $D_\text{f} = 2.7 \pm 0.1$ [@hayase2021]. They also quote earlier work in which the radius grows as the side of the sheet to a power from 0.80 to 0.95 [@hayase2021]. The mass grows as the square of the side, so that gives $D_\text{f} = 2/0.95$ to $2/0.80$, from 2.1 to 2.5. @sec:pwl-crumpled-lab measures it with your own paper.

::: example ex:pwl-crumpled-double (A ball of twice the diameter)
Crumpled balls of paper follow @eq:pwl-mass-diameter with $D_\text{f} = 2.5$. A second ball has twice the diameter of the first. How many times more paper does it hold?

*The ratio.* $m_2/m_1 = (d_2/d_1)^{D_\text{f}} = 2^{2.5} = 5.7$.

*Meaning.* A solid ball of twice the diameter has 8 times the mass, and a flat disc 4 times. The crumpled ball lies between them, as its dimension does.
:::

::: check chk:pwl-fractals
1. Dividers of opening 20 km give a length of 4608 km for the coast of Great Britain. Use $D_\text{f} = 1.27$ to estimate the length with an opening of 5 km.
2. Why does the length of a coast not tend to a limit as the opening gets smaller, while the length of a circle does?
3. A ball made from a whole sheet of paper has a diameter of 60 mm. Use $D_\text{f} = 2.5$ to find the diameter of a ball from a quarter of the sheet.
:::
