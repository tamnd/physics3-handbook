---
title: The field of a charge
---

Pull one end of a spring, and you can watch the pull travel through the coils to the other end. Between two charges there is nothing to watch. Coulomb's law gives the force from the two charges and their distance, but it says nothing about what is between them. [Faraday]{.idx key="Faraday, Michael"} did not believe that a charge acts at a place where it is not. He pictured the space round a charge as filled with lines that pull and push, and the charges at the ends of the lines feel the pull. The modern form of his picture is the electric field. It splits the force into two steps: the charges make a field in the space round them, and the field at a place pushes on a charge at that place.

## Force per unit charge

To find the field at a point P, put a small charge $q_0$ there, hold it at rest, and measure the force $\mathbf{F}$ on it. The charge $q_0$ is a **test charge**: a charge so small that it does not move the charges that make the field. When you double $q_0$, Coulomb's law doubles each force on it, so $\mathbf{F}$ doubles. So the ratio $\mathbf{F}/q_0$ does not depend on the test charge, only on the other charges and on the place P.

::: definition def:efl-field (Electric field)
The **electric field** at a point is the force on a test charge $q_0$ at that point, divided by $q_0$:
$$ \mathbf{E} = \frac{\mathbf{F}}{q_0} . $$ {#eq:efl-field}
Its SI unit is the [newton per coulomb]{.idx}, N/C. A charge $q$ at a point where the field is $\mathbf{E}$ feels the force
$$ \mathbf{F} = q\mathbf{E} . $$ {#eq:efl-force}
:::

The field is a vector at each point of space. It points along the force on a positive charge. A negative charge feels a force against the field (@fig:efl-test-charge). In Chapter 4 you meet a second name for the same unit, the [volt per metre]{.idx}: $\qty{1}{N/C} = \qty{1}{V/m}$.

::: figure fig:efl-test-charge {fig=e1-02-test-charge width=0.8 interactive=test-charge-drag}
The field at P points away from the positive source charge $Q$. (a) A positive test charge at P feels the force $\mathbf{F} = q_0\mathbf{E}$ along the field. (b) A negative test charge feels a force against the field. The field at P is the same in both cases: it belongs to P, not to the test charge.
:::

Why must the test charge be small? A real charge of finite size pushes on the charges that make the field. On a metal sphere the charges move, and they move further when you bring a larger test charge near. Then the measured force depends on $q_0$ in a way that is not a simple proportion. The definition takes the limit of a small test charge: the field is the field that the [source charges]{.idx key="source charge"} make when nothing disturbs them. For point charges fixed in place, as in this chapter, the size of $q_0$ does not matter.

## The field of a point charge

Put a point charge $q$ at the origin and a test charge $q_0$ at the position $\mathbf{r}$, at the distance $r$. Coulomb's law gives the force $\mathbf{F} = k q q_0 \hat{\mathbf{r}}/r^2$, where $\hat{\mathbf{r}} = \mathbf{r}/r$ is the unit vector from $q$ toward the test charge, and $k = 1/(4\pi\varepsilon_0) = \qty{8.99e9}{N m^2/C^2}$. Divide by $q_0$:
$$ \mathbf{E} = \frac{k q}{r^2}\,\hat{\mathbf{r}} = \frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}\,\hat{\mathbf{r}} . $$ {#eq:efl-point}

The field of a positive charge points straight away from it, and the field of a negative charge points straight toward it. Its size falls as $1/r^2$: at twice the distance the field is four times weaker. @fig:efl-point-field-grid draws the field as arrows on a grid of points.

::: figure fig:efl-point-field-grid {fig=e1-02-point-field-grid width=0.8}
The field of (a) a positive and (b) a negative point charge, as arrows on a grid. Each arrow starts at its grid point. Its length is in proportion to the size of the field, except near the charge, where the arrows are cut to one largest length. The arrows point away from $+q$ and toward $-q$, and they shrink as $1/r^2$.
:::

::: example ex:efl-proton (The field of a proton at the Bohr radius)
In the hydrogen atom the electron is about $a_0 = \const[4]{a_0}$ from the proton. What field does the proton make at that distance, and what force does it put on the electron?

The proton has the charge $e = \const[4]{e}$. By @eq:efl-point,
<!-- phb:allow U008,N002 the chain of numbers uses the rounded values of e and a_0, with the unit at the end; the result keeps the digits of the full values of k, e and a_0 -->
$$ E = \frac{k e}{a_0^2} = \frac{8.988 \times 10^9 \times 1.602 \times 10^{-19}}{(5.292 \times 10^{-11})^2}\ \mathrm{N/C} = \qty{5.14e11}{N/C} . $$
The field points away from the proton. The electron has the charge $-e$, so by @eq:efl-force the force on it points toward the proton, with the size $eE = ke^2/a_0^2 = \qty{8.24e-8}{N}$. This is the force of Coulomb's law between the two particles: the field gives the same answer in two steps.
:::

## Superposition

Chapter 1 showed that the force of several charges on a test charge is the vector sum of the forces of each charge on its own. Divide each force by $q_0$: the field of several charges is the vector sum of their fields. For point charges $q_i$ at the distances $r_i$ from the point P,
$$ \mathbf{E} = \sum_i \frac{k q_i}{r_i^2}\,\hat{\mathbf{r}}_i , $$ {#eq:efl-superposition}
where $\hat{\mathbf{r}}_i$ is the unit vector from the charge $q_i$ toward P. @fig:efl-superposition adds two fields at a point by the [parallelogram rule]{.idx}. In a computation you add the components: $E_x$ is the sum of the $x$ components of the fields, and $E_y$ the sum of the $y$ components.

::: figure fig:efl-superposition {fig=e1-02-superposition width=0.8}
At P, the field $\mathbf{E}_1$ of the positive charge $q_1$ points away from $q_1$, and the field $\mathbf{E}_2$ of the negative charge $q_2$ points toward $q_2$. The total field $\mathbf{E}$ is their vector sum, the diagonal of the parallelogram.
:::

::: example ex:efl-midway (The field midway between two opposite charges)
A charge of $+\qty{5.0}{nC}$ and a charge of $-\qty{5.0}{nC}$ are \qty{10}{cm} apart, as in @fig:efl-predict. Find the field at the midpoint M.

Each charge is \qty{5.0}{cm} from M, so each field has the size
$$ E_1 = E_2 = \frac{k q}{r^2} = \frac{8.99 \times 10^9 \times 5.0 \times 10^{-9}}{0.050^2}\ \mathrm{N/C} = \qty{1.80e4}{N/C} . $$
The field of the positive charge points away from it, toward the negative charge. The field of the negative charge points toward the negative charge. The two fields point the same way, so they add: $E = \qty{3.6e4}{N/C}$, toward the negative charge. So the field at M is not zero, although the two charges have the same size. @fig:efl-midway shows the two fields at M, and the field at the other points of the axis.
:::

::: figure fig:efl-midway {fig=e1-02-midway width=0.8}
Top: at the midpoint of $+\qty{5.0}{nC}$ and $-\qty{5.0}{nC}$, both fields point toward the negative charge (@ex:efl-midway). Bottom: the component $E_x$ of the field along the line through the charges. Between the charges it is positive, and its least value, $\qty{3.6e4}{N/C}$, is at the midpoint. Outside the charges it is negative.
:::

::: check chk:efl-field
1. A charge of $-\qty{2.0}{nC}$ is at a point where the field is $\qty{3.0e4}{N/C}$ to the east. Find the force on it.
2. How far from a charge of $\qty{1.0}{nC}$ is the field $\qty{100}{N/C}$?
3. You double the distance from a point charge and double its charge. By what factor does the field change?
4. Two charges of $+\qty{5.0}{nC}$ are \qty{10}{cm} apart. What is the field at their midpoint?
:::

## How strong are fields?

@fig:efl-field-ladder places some fields on one scale. The field \qty{1}{m} from a charge of \qty{1}{nC} is \qty{9.0}{N/C}. On a [fair day]{.idx key="fair-weather field"} the air near the ground has a field of about \qty{100}{N/C}, which points down [@feynman1964, Chapter 9]. This value is not fixed: over the oceans the mean field changes with the hour and the season, from about \qty{100}{N/C} to \qty{150}{N/C} [@harrison2013]. The field of the proton at the electron of a hydrogen atom is $\qty{5e11}{N/C}$, and at the surface of a uranium nucleus the field is about $\qty{2e21}{N/C}$. Fields span more than twenty powers of ten.

::: figure fig:efl-field-ladder {fig=e1-02-field-ladder width=1}
Electric fields on a scale of powers of ten. The field \qty{1}{m} from \qty{1}{nC}, the field of the proton in a hydrogen atom and the field at the surface of a uranium nucleus are computed with @eq:efl-point. The fair-weather field and the field at which air breaks down are measured values.
:::

One value on the scale limits the fields that you can make in air. Air is a good insulator because it has almost no free charges. A few free electrons are always present, made by [cosmic rays]{.idx} and by the natural radioactivity of the ground. A field accelerates such an electron between its collisions with the molecules of the air. Above about $\qty{3e6}{N/C}$ in dry air at sea level [@purcell2013], an electron gains enough energy between two collisions to knock an electron out of a molecule. Now two electrons are free, then four, then eight. The air becomes a conductor, and the charges flow through it as a [spark]{.idx}. This is **dielectric breakdown**: an insulator begins to conduct because the field in it is too strong. The light of the spark comes from the molecules that the electrons hit.

::: estimate est:efl-spark (How much charge makes a spark?)
On a dry day you walk across a carpet and touch a metal door handle. A spark jumps from your knuckle when it is a few millimetres from the handle. As a crude model, treat the knuckle as a sphere of radius $R = \qty{1}{cm}$ with a charge $Q$ on it. Chapter 3 shows that outside a charged sphere the field is the field of a point charge at its centre, so at the surface $E = kQ/R^2$. The air breaks down when $E$ reaches $\qty{3e6}{N/C}$, at the charge
$$ Q = \frac{E R^2}{k} = \frac{3 \times 10^6 \times (0.01)^2}{8.99 \times 10^9}\ \mathrm{C} \approx \qty{3e-8}{C} , $$
about \qty{30}{nC}, or $2 \times 10^{11}$ extra electrons. For the same charge, the field at the surface grows as $1/R^2$: a sharp point of radius \qty{1}{mm} needs only one hundredth of this charge. The handle makes the field in the small gap even stronger, because it pulls charges of the other sign to its near side. This is why the spark jumps from the point of a knuckle when it comes near the handle. The field is strong at the tip of a pointed lightning rod too, and Chapter 5 returns to it. Chapter 4 completes the estimate with the voltage of your body.
:::

## A field carries the news

So far the field is a way to compute a force in two steps. If the charges never move, nothing is lost when you leave the field out and use Coulomb's law. When a charge moves, the two pictures differ. Coulomb's law, applied at each instant, says that the force on a distant charge changes at the same instant as the source moves. Measurements say something else: the change travels out from the source at the speed of light $c = \const[3]{c}$.

@fig:efl-news shows how. A charge sat at rest at A, and at the time $t = 0$ it started to move to the right. At a later time $t$, the news of the start has reached the points within the distance $ct$ of A. Beyond that circle the field is still the field of a charge at rest at A. Inside it, the field points away from the present place B of the charge. In the thin shell between, the field lines bend sharply to join the two patterns. The kink moves out at the speed $c$. In Chapter 13 you find that such a travelling kink is light, and that it carries energy and momentum from the charge to distant charges. A field that carries energy is more than a rule for computing forces: it is a physical thing, which exists at each point whether a test charge is there or not.

::: figure fig:efl-news {fig=e1-02-news width=1}
A charge at rest at A started to move at $t = 0$, and is now at B. Outside the dashed circle of radius $ct$ about A, the field lines still point away from A. Inside, they point away from B. In the thin shell between the circles the lines kink. The drawing is for a speed $v = c/4$, so that the kinks show; it keeps the angle of each line, which is right for speeds much less than $c$ [@purcell2013, Chapter 5].
:::
