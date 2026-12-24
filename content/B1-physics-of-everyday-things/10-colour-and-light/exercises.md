---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless a problem says otherwise, take the index of water as $n = 1.333$ and of air as 1. Take the optical depth of clean air from @eq:col-tau.

## Light and colour

::: exercise exr:col-octave (Less than an octave) {level=1 kind=computation}
(a) Use @eq:col-frequency to find the frequencies of violet light at $\qty{400}{nm}$ and of red light at $\qty{700}{nm}$. (b) Find their ratio. (c) The ear hears about ten octaves, from $\qty{20}{Hz}$ to $\qty{20}{kHz}$. How many octaves does the eye see, if its band runs from $\qty{380}{nm}$ to $\qty{750}{nm}$?
:::

::: exercise exr:col-sun-data (Sunlight on the ground) {level=2 kind=data}
Use the extract `g173.csv` of the data set `solar-g173` [@astm2003]. (a) Read the light above the air, in the column `etr_W_m2_nm`, at $\qty{450}{nm}$ and at $\qty{700}{nm}$. (b) Read the global light on the ground at the same two wavelengths, and find the fraction of each that reaches the ground. (c) Which colour loses more on the way down, and which effect of @sec:col-scattering explains it? (d) At $\qty{761}{nm}$ the ground gets 0.154 against 1.249 above the air. What fraction is that, and why is it so much less than at $\qty{700}{nm}$?
:::

::: exercise exr:col-cone-mix (Orange or green) {level=2 kind=data}
The data set `cone-fundamentals` gives, for a light of $\qty{600}{nm}$, the responses L 0.834, M 0.334 and S almost 0. For a light of $\qty{520}{nm}$ it gives L 0.629, M 0.817 and S 0.029. (a) For each light, find the ratio of the L response to the M response. (b) Which light looks orange and which looks green? Give a reason from @fig:col-cones. (c) Is the S response of the green light large enough to make it look blue? Compare it with the S response at $\qty{450}{nm}$, which is 0.955.
:::

## Blue sky and red sunset

::: exercise exr:col-violet (Why not violet) {level=2 kind=computation}
(a) By what factor does air scatter violet light at $\qty{400}{nm}$ more strongly than blue light at $\qty{450}{nm}$? (b) Averaged over $\qty{5}{nm}$, the Sun sends 1.54 units of violet light at $\qty{400}{nm}$ and 2.06 units of blue at $\qty{450}{nm}$, in $\mathrm{W/(m^2\,nm)}$. Find the ratio of the scattered violet to the scattered blue. (c) Give two reasons why the sky looks blue and not violet.
:::

::: exercise exr:col-air-mass (The air mass of a round Earth) {level=3 kind=derivation}
@fig:col-exr-shell shows the Earth, of radius $R$, under a shell of air of height $H$. A ray reaches the observer at $A$ at the angle $z$ from the point overhead. It enters the shell at $B$, a distance $s$ from $A$. (a) Use the triangle $OAB$, with the centre $O$ of the Earth, to show that $(R + H)^2 = R^2 + s^2 + 2Rs\cos z$. (b) Solve for $s$, and derive @eq:col-air-mass for $m = s/H$. (c) Show that for $R \gg H$ and a Sun well above the horizon, $m$ is close to $1/\cos z$. (d) Find $m$ at $z = \qty{85}{°}$ with $R/H = 796$, and compare it with $1/\cos z$.
:::

::: figure fig:col-exr-shell {fig=b1-10-exr-shell width=0.7}
The Earth, a circle of centre $O$ and radius $R$, under a shell of air of height $H$, drawn far thicker than to scale. A ray from the Sun enters the shell at $B$ and reaches the observer at $A$ after the path $s$. It makes the angle $z$ with the line $OA$ extended upward.
:::

::: exercise exr:col-low-sun (A Sun five degrees up) {level=2 kind=computation}
The Sun stands $\qty{5}{°}$ above the horizon, at $z = \qty{85}{°}$. The model of @eq:col-air-mass gives $m = 10.66$. (a) Find the fraction of the blue light at $\qty{450}{nm}$ and of the red light at $\qty{700}{nm}$ that reaches the ground. (b) By what factor does the red now outnumber the blue, against the light that left the Sun? (c) What colour does the Sun look?
:::

::: exercise exr:col-airliner (The sky from an airliner) {level=1 kind=estimation}
An airliner flies at $\qty{11}{km}$, where about a quarter of the air of the Earth lies above it. (a) Estimate the optical depth of the air above it at $\qty{450}{nm}$. (b) How much more or less light does the sky above the aircraft scatter than the sky seen from the ground? (c) Does the sky look brighter or darker blue from the window?
:::

::: exercise exr:col-sunglasses (Polarised sunglasses) {level=1 kind=computation}
Use the model of @fig:col-polar, $P = \sin^2\gamma/(1 + \cos^2\gamma)$. (a) Find $P$ at $\gamma = \qty{30}{°}$, $\qty{60}{°}$ and $\qty{90}{°}$ from the Sun. (b) Where in the sky do polarised sunglasses darken the blue the most? (c) Why does the measured sky reach only about 0.66?
:::

## Light bends in water

::: exercise exr:col-pool (The depth of a pool) {level=1 kind=computation}
Seen from straight above, the bottom of a pool seems $\qty{1.2}{m}$ below the surface. (a) Use @eq:rfr-apparent-depth to find the true depth. (b) A child is $\qty{1.4}{m}$ tall. Can the child stand there with the head above the water?
:::

::: exercise exr:col-fish (What the fish sees) {level=2 kind=computation}
A fish lies still $\qty{1.0}{m}$ under a flat pond, as in @fig:col-exr-fish. A bird sits on a branch, and the light from it meets the water at $\qty{60}{°}$ from the normal. (a) At what angle from the normal does the light go on in the water? (b) How high above the horizon does the fish see the bird? (c) What is the radius of the round window in the surface through which the fish sees the whole sky?
:::

::: figure fig:col-exr-fish {fig=b1-10-exr-fish width=0.7}
A fish $\qty{1.0}{m}$ under a flat surface. A ray from a bird in a tree meets the surface at $\qty{60}{°}$ from the normal. It bends toward the normal on its way to the fish. The dashed line shows where the fish sees the bird.
:::

::: exercise exr:col-prism-data (Two lines through a prism) {level=2 kind=data}
Use the extract `indices.csv` of the data set `refractive-index` [@polyanskiy2024]. (a) Read the index of BK7 glass at $\qty{486.1}{nm}$ (blue) and $\qty{656.3}{nm}$ (red). (b) Use @eq:rfr-min-deviation, solved for $\delta_\mathrm{m}$, to find the least turning of each line by a prism with a $60^\circ$ top. (c) How far apart do the two lines leave the prism?
:::

::: exercise exr:col-fibre (Light in a fibre) {level=2 kind=computation}
A glass fibre for the internet has a core of index 1.48 inside a thin coat of index 1.46, as in @fig:col-exr-fibre. (a) Find the critical angle at the wall between the core and the coat. (b) A ray in the core meets the wall at $\qty{85}{°}$ from the normal. Does it stay in the core? (c) Why is the coat made of glass with an index only a little lower, and not left as air?
:::

::: figure fig:col-exr-fibre {fig=b1-10-exr-fibre width=0.8}
A glass fibre in section: a core of index 1.48 between two layers of a coat of index 1.46. A ray runs along the core in a zigzag, meeting the wall at a large angle from the normal and reflecting each time. The zigzag is drawn far steeper than in the exercise.
:::

::: exercise exr:col-diamond (Why a diamond sparkles) {level=1 kind=computation}
Diamond has $n = 2.42$. (a) Find its critical angle. (b) Compare it with water. (c) Use the answer to explain why light that enters a cut diamond often leaves through the top, after several reflections inside.
:::

## The rainbow

::: exercise exr:col-two-rays (Two rays in one drop) {level=1 kind=computation}
Two rays of sunlight enter a drop at $b = 0.3$ and at $b = 0.8$, and each is reflected once inside. (a) Use @eq:col-deviation to find the turning $D$ of each ray. (b) At what angle from the direction back toward the Sun does each leave? (c) Which of the two helps to make the bright bow, and why?
:::

::: exercise exr:col-bow-width (The width of the bow) {level=2 kind=data}
The extract `indices.csv` of the data set `refractive-index` gives the index of water [@polyanskiy2024]. (a) Read the index of water at $\qty{656.3}{nm}$ (red) and at $\qty{486.1}{nm}$ (blue). (b) Use @eq:col-rainbow-min and @eq:col-deviation to find the rainbow angle of each. (c) How far apart are the red and the blue band? Compare with the width of the Sun, $\qty{0.5}{°}$.
:::

::: exercise exr:col-third-bow (The third bow) {level=3 kind=derivation}
(a) Show that a ray reflected $k$ times inside a drop turns through $D = k \times 180^\circ + 2\theta_\mathrm{i} - 2(k + 1)\theta_\mathrm{r}$. (b) Derive @eq:col-bow-k from the least value of $D$. (c) For $k = 3$ and $n = 1.333$, find $\theta_\mathrm{i}$, $\theta_\mathrm{r}$ and $D$. (d) A ray that turns by $D$ leaves at $360^\circ - D$ from the direction of the Sun itself. Where in the sky is the third bow, and why is it so seldom seen?
:::

::: exercise exr:col-bow-plane (A full circle from the air) {level=2 kind=computation}
A plane flies $\qty{1.0}{km}$ above the flat top of a layer of cloud, with the Sun straight overhead, as in @fig:col-exr-plane. (a) Where is the antisolar point? (b) The drops on the top of the cloud send the bow to the eye. What is the shape of the bow, and what is its radius on the cloud top? Take the rainbow angle as $\qty{42.1}{°}$. (c) Why does a person on flat ground never see the whole circle?
:::

::: figure fig:col-exr-plane {fig=b1-10-exr-plane width=0.75}
A plane $\qty{1.0}{km}$ above the flat top of a cloud, with the Sun straight overhead. The lines from the eye at $\qty{42}{°}$ from the straight-down direction meet the cloud top on a circle of radius $r$, drawn in section. The shadow of the plane falls at the centre of the circle.
:::

## Screens and paints

::: exercise exr:col-tv (How far from the television) {level=1 kind=computation}
A television of the 4K kind has 3840 pixels across a picture $\qty{1.21}{m}$ wide. (a) How far apart are its pixels? (b) Use the limit of one minute of arc of @ex:col-pixel to find the distance beyond which a sharp eye cannot see them. (c) Would a sofa $\qty{3}{m}$ from the screen be close enough to tell 4K from a screen with half as many pixels across?
:::

::: exercise exr:col-filters (Inks and paints as filters) {level=2 kind=computation}
@fig:col-exr-filters shows the perfect filters of @ex:col-yellow-cyan. Magenta passes all light below $\qty{500}{nm}$ and above $\qty{600}{nm}$. (a) Which band passes both magenta and yellow, and which passes both cyan and magenta? (b) What colours are these two mixes? (c) A red paint returns only light above $\qty{600}{nm}$, and a green paint only light from $\qty{500}{nm}$ to $\qty{570}{nm}$. What does a mix of the two return, and how does it look?
:::

::: figure fig:col-exr-filters {fig=b1-10-exr-filters width=0.9}
The bands of the spectrum, from $\qty{400}{nm}$ to $\qty{700}{nm}$, that three perfect inks let through, drawn as bars. Yellow passes from $\qty{500}{nm}$ up, cyan below $\qty{600}{nm}$, and magenta below $\qty{500}{nm}$ and above $\qty{600}{nm}$. The lines at $\qty{500}{nm}$ and $\qty{600}{nm}$ split the spectrum into thirds that look blue, green and red.
:::

::: exercise exr:col-yellow-gap (Can a screen show pure yellow?) {level=2 kind=data}
On the chart of @fig:col-gamut the line at $\qty{630}{nm}$ lies at $(x, y) = (0.6991, 0.3009)$, the line at $\qty{530}{nm}$ at $(0.1709, 0.8062)$ and the line at $\qty{580}{nm}$ at $(0.5181, 0.4818)$. (a) Find $y$ on the straight line from the first point to the second at $x = 0.5181$. (b) Is the yellow line inside or outside the triangle of the screen? (c) What does the screen show when it tries to match pure yellow?
:::

## Lab: a rainbow at home

::: exercise exr:col-lab-single (One reading is not enough) {level=1 kind=data}
In the lab of @sec:col-rainbow-lab the card at $d = \qty{12}{cm}$ gives $s = \qty{15.0}{cm}$. (a) Find $\arctan(s/d)$. (b) Subtract the constant $s_0 = \qty{4.0}{cm}$ of the fit from $s$ and find the angle again. (c) Which angle is the rainbow angle, and why does the first one fail?
:::
