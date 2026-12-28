---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The counts and the list of levels in @exr:agm-which-box are calculated, not measured. The lines in @exr:agm-mixed-lines are measured. The numbers in @exr:agm-two-clouds are calculated.

## Boxes

::: exercise exr:agm-flat-box (A flat box) {level=1 kind=computation}
An electron sits in a box with a square base of $2 \times 2$ nanometres and a height of $\qty{1}{nm}$. (a) Write its levels in the form $\varepsilon\,(n_1^2 + n_2^2 + 4n_3^2)$, and find $\varepsilon$ in electronvolts. (b) List the first five levels with their numbers and their degeneracy. (c) Which numbers does the first level with $n_3 = 2$ have, and how many levels lie below it? (d) Say in words why a much flatter box behaves like a plane with no height.
:::

::: exercise exr:agm-which-box (Which box is it?) {level=2 kind=data}
@fig:agm-ex-boxes shows the lowest levels of an electron in three boxes. One is a cube. One has two equal sides and a third side that is longer. The third box has two equal sides and a third side that is shorter. (a) Which one is which? Use only the degeneracies of the first excited levels. (b) Find the side of the cube. (c) Find both sides of the other two boxes. (d) In which box does an electron take up the light with the longest wavelength, and which wavelength is it?
:::

::: figure fig:agm-ex-boxes {fig=q2-07-ex-boxes width=1}
The three lowest levels of an electron in three boxes, for @exr:agm-which-box. The number at each level is its energy in electronvolts, and the short lines are its states.
:::

::: exercise exr:agm-layer-count (Counting in two dimensions) {level=2 kind=derivation}
An electron is locked up in a square with the side $a$. It has no motion along $z$. (a) Show that the number of states below the energy $E$ is about $\frac{\pi}{4}R^2$, with $R$ as in Section 1. (b) Count the red dots in @fig:agm-dots (a). For them $n_1^2 + n_2^2$ is at most 99. Compare with the formula. (c) How does the number grow with $E$? What is different in three dimensions? (d) How many states between $E$ and $E + \mathrm{d}E$ does a square with an area of $\qty{1}{\micro m^2}$ have? Does it depend on $E$?
:::

::: exercise exr:agm-nitrogen (Air in a bottle) {level=2 kind=computation}
A molecule of nitrogen, with the mass $\qty{4.65e-26}{kg}$, flies in a cube with sides of $\qty{10}{cm}$ at $\qty{300}{K}$. Its mean energy is $\frac32 k_\mathrm{B}T$. (a) Find $\varepsilon_0$ and $R$. (b) How many states lie below this energy? (c) The cube holds $2.4 \times 10^{22}$ molecules. How many states are there for each molecule? (d) At which temperature would there be only one state for each molecule? Why does nobody see this with nitrogen?
:::

::: exercise exr:agm-spring-ball (A spring in every direction) {level=2 kind=derivation}
A particle has the potential energy $U = \frac12 m\omega^2(x^2 + y^2 + z^2)$. (a) Show that the equation splits, as for the box, and that $E = \hbar\omega\,(n_1 + n_2 + n_3 + \frac32)$. (b) Find the degeneracy of the first four levels. (c) Each state has room for two protons, by the rule that you met for benzene. How many protons fill the first level, the first two, the first three? (d) Nuclei with 2, 8 and 20 protons are especially stable. What does this suggest?
:::

## Operators

::: exercise exr:agm-lz-shapes (Which shapes turn?) {level=1 kind=computation}
Apply $\hat{L}_z$ to these functions of $x$ and $y$. In which of them is $L_z$ sharp, and what is its value? (a) $x^2 + y^2$. (b) $xy$. (c) $x^2 - y^2$. (d) $(x + iy)^2$. (e) Write $x^2 - y^2$ as a sum of two functions with a sharp $L_z$. Which results does a measurement give, and with which chances?
:::

::: exercise exr:agm-vector-rule (Every arrow turns in the same way) {level=2 kind=derivation}
Compare @eq:agm-lz-place with $[\hat{L}_z, \hat{L}_x] = i\hbar\,\hat{L}_y$. (a) Write down the same rule for the momentum, and check one line of it. (b) Show that $\hat{x}^2 + \hat{y}^2$ commutes with $\hat{L}_z$. (c) Use (a) and (b) to show that $\hat{p}^2$ and $\hat{r}^2$ commute with all three components. (d) Show that $\hat{x}\hat{L}_x + \hat{y}\hat{L}_y + \hat{z}\hat{L}_z = 0$. What does this mean for the arrow $\mathbf{L}$?
:::

::: exercise exr:agm-card (Turns of a card) {level=2 kind=computation}
You turn a card by the angle $\varepsilon$ about $x$ and then about $y$. A friend does it in the other order. (a) By which angle do the two cards differ for $\varepsilon = 2°$ and for $\varepsilon = 5°$? (b) You want to turn a satellite by $1°$ about the axis $z$. But its motors can only turn it by $2°$ about $x$ and $y$, forwards and backwards. The four turns $+x$, $+y$, $-x$, $-y$ in a row leave it turned a little about $z$. How many rounds do you need? (c) For quarter turns the rule with $\varepsilon^2$ gives $141°$. Try it with a book, or follow the three axes. Which single turn leads from one result to the other?
:::

::: exercise exr:agm-two-particles (Two at once) {level=3 kind=derivation}
Two particles have the angular momenta $\hat{\mathbf{L}}_1$ and $\hat{\mathbf{L}}_2$. Operators of different particles commute. (a) Show that the components of the sum $\hat{\mathbf{J}} = \hat{\mathbf{L}}_1 + \hat{\mathbf{L}}_2$ satisfy @eq:agm-algebra. (b) What follows for the possible values of $J^2$ and $J_z$? (c) Show that the difference $\hat{\mathbf{L}}_1 - \hat{\mathbf{L}}_2$ does not satisfy @eq:agm-algebra. (d) Both particles have $l = 1$, and both have $m_l = 1$. Show that this state has a sharp $J^2$, and find it.
:::

## The ladder

::: exercise exr:agm-list (All of $l = 3$) {level=1 kind=computation}
(a) Write down the values of $L_z$ for $l = 3$ and the length of the arrow. (b) Find the angle between the arrow and the axis $z$ for each $m_l$. (c) Find the six factors of $\hat{L}_+$ from the bottom to the top. Which steps are the largest? (d) In which of the states is $\Delta L_x$ largest?
:::

::: exercise exr:agm-one-half (The column with one half) {level=2 kind=computation}
Take $l = \frac12$ with the two states $m_l = \pm\frac12$. (a) Find the tables of $\hat{L}_+$ and $\hat{L}_-$ with @eq:agm-roots. (b) Find the tables of $\hat{L}_x$, $\hat{L}_y$ and $\hat{L}_z$. (c) Compare them with the tables of the crystals in @ex:cmt-crystals and of $\hat{C}$ in @eq:cmt-circle. (d) Which results can a measurement of $L_x$ give, and with which chances in the upper state? (e) Is $\Delta L_x\,\Delta L_y$ at the limit?
:::

::: exercise exr:agm-mixed-lines (Three molecules in one cloud) {level=2 kind=data}
A radio telescope looks at a cloud. @fig:agm-ex-lines shows the lines of three molecules between 40 and $\qty{360}{GHz}$. Each molecule is a straight stick, so its lines follow @eq:agm-turning. (a) Sort the lines into three families. (b) Which $l$ does the upper level of each line have? (c) Find the moment of inertia of each molecule from its first line. (d) The three are CO, HCN and CS. Which family belongs to which? Think about the masses and the lengths. (e) At first the telescope has found one line only, near $\qty{345}{GHz}$. Where do you point the receiver next, to be sure of the molecule?
:::

::: figure fig:agm-ex-lines {fig=q2-07-ex-lines width=1}
Radio lines of three molecules [@pickett1998], for @exr:agm-mixed-lines. The numbers are the frequencies in gigahertz.
:::

::: exercise exr:agm-middle-state (Nothing along $z$) {level=2 kind=computation}
A particle has the state $\lvert 1, 0\rangle$. (a) Which results can a measurement of $L_x$ give, and with which chances? (b) Find $\Delta L_x$ and $\Delta L_y$. Compare with @eq:agm-spreads. (c) After the measurement gave $L_x = \hbar$, someone measures $L_z$. What can come out? (d) Is there an axis along which this state has a sure value that is not zero? Look at the mean values of all three components.
:::

::: exercise exr:agm-any-spread (The spread on every rung) {level=2 kind=derivation}
(a) Show that in the state $\lvert l, m_l\rangle$ the means of $L_x$ and $L_y$ are zero. (b) Show that $\Delta L_x = \hbar\sqrt{(l(l + 1) - m_l^2)/2}$. (c) For which $m_l$ is it smallest, and for which largest? (d) For which states is the product of the two spreads equal to the limit? (e) What is the ratio $\Delta L_x/L$ for $m_l = 0$ and a large $l$? Compare with a wheel whose axis lies flat, in an unknown direction.
:::

## Angles

::: exercise exr:agm-ring-functions (Allowed on a ring) {level=1 kind=computation}
Which of these functions can be a wave function on a ring? For the allowed ones, say which values of $L_z$ a measurement gives, with their chances. (a) $\cos\phi$. (b) $\sin\frac{3\phi}{2}$. (c) $\cos^2\phi$. (d) $e^{2i\phi} + 2e^{-i\phi}$. (e) $\phi\,(2\pi - \phi)$.
:::

::: exercise exr:agm-ring-electrons (A larger ring) {level=2 kind=data}
@fig:agm-ex-ring is about rings with $N$ carbon atoms and $N$ electrons. Picture (a) has the levels in units of $\hbar^2/(2mR^2)$. Picture (b) has the wavelength of the first jump in this model. The distance of two neighbours along the ring is always $\qty{0.140}{nm}$. (a) Show that the ring numbers with a full top level are $N = 2, 6, 10, 14, 18$. (b) Show that the first jump takes the energy $\frac{N}{2}\hbar^2/(2mR^2)$ for these. (c) Read the wavelengths of $N = 10$ and 18 from the figure, and check them with the formula. (d) From which $N$ on would the rings have a colour? (e) A real ring with 18 atoms takes up light at $\qty{454}{nm}$, and more than ten times as strongly at $\qty{375}{nm}$ [@lungerich2016]. What does the model get right, and what not?
:::

::: figure fig:agm-ex-ring {fig=q2-07-ex-ring width=1}
Rings with $N$ electrons, for @exr:agm-ring-electrons. (a) The levels with 6 and with 10 electrons. (b) The wavelength of the first jump against $N$.
:::

::: exercise exr:agm-test-functions (Which $l$?) {level=1 kind=computation}
Apply the operator of @eq:agm-square-angles to these functions, and find $l$. (a) $\cos\theta$. (b) $3\cos^2\theta - 1$. (c) $\cos^2\theta$. Why is (c) different? Write it as a sum of two functions that have a sharp $L^2$.
:::

::: exercise exr:agm-l-two (Down from the top of $l = 2$) {level=2 kind=derivation}
(a) Start with $\sin^2\theta\,e^{2i\phi}$ and step down twice with $\hat{L}_-$. (b) Check with @eq:agm-square-angles that the last function has $l = 2$. (c) Where are its nodes, as angles $\theta$? (d) The probability per solid angle of this state is largest at the poles. How many times larger is it there than at the equator?
:::

::: exercise exr:agm-square-angles (The square in angles) {level=3 kind=derivation}
Let $\psi = \Theta(\theta)\,e^{im_l\phi}$. (a) Show that $\hat{L}_+\psi = \hbar\,\bigl(\Theta' - m_l\cot\theta\,\Theta\bigr)\,e^{i(m_l + 1)\phi}$, where $\cot\theta = \cos\theta/\sin\theta$. (b) Let $\hat{L}_-$ act on the result. (c) Add $\hat{L}_z^2 + \hbar\hat{L}_z$ and find $\hat{L}^2\psi$. (d) Show that this is @eq:agm-square-angles. (e) Which step would go wrong if you exchanged $\hat{L}_-$ and $\hat{L}_+$ and kept the rest?
:::

## Pictures on a ball

::: exercise exr:agm-read-balls (Read the balls) {level=1 kind=computation}
@fig:agm-ex-balls shows the real parts of four spherical harmonics. (a) Count the circles where the function is zero, and give $l$ and $|m_l|$ for each ball. (b) Which of them change their sign if you go to the opposite point? (c) How long is the arrow of the angular momentum in each state? (d) Light with a field along $z$ works like the factor $\cos\theta$. Which two of the four states can it join?
:::

::: figure fig:agm-ex-balls {fig=q2-07-ex-balls width=1}
Four states for @exr:agm-read-balls. The real part of the function is positive in the red parts and negative in the white ones. The axis $z$ points up and a little towards you. On the hidden side the circles go on.
:::

::: exercise exr:agm-six-products (Six products, five states) {level=2 kind=derivation}
Take the six functions $x^2$, $y^2$, $z^2$, $xy$, $yz$ and $zx$, each divided by $r^2$. (a) Which sign do they have on the opposite side? Which values of $l$ can they hold? (b) Write $xy/r^2$ with the angles. Which values of $L_z$ does it hold, and with which chances? (c) One sum of the six has $l = 0$. Find it. (d) How many independent states with $l = 2$ are left? (e) Do the same count for all products of three factors. Which values of $l$ do they hold?
:::

## The distance

::: exercise exr:agm-round-one (The second column) {level=2 kind=derivation}
Let $u = \frac{\sin kr}{kr} - \cos kr$. (a) Show that it solves @eq:agm-radial with $l = 1$ and $U = 0$, and that $E = \hbar^2k^2/2m$. (b) Show that $u \approx \frac13(kr)^2$ close to the centre, as @eq:agm-near-centre demands. (c) A hard wall stands at $r = R$. Show that $\tan kR = kR$. (d) Solve this by steps: put a guess into $kR = \pi + \arctan kR$, and repeat. The angle is in radians. Where does the next solution lie? (e) Give both levels in units of $h^2/8mR^2$, and find them in @fig:agm-round-well.
:::

::: exercise exr:agm-ball-or-cube (Ball or cube?) {level=1 kind=computation}
A ball with the radius $R$ and a cube have the same volume. An electron is locked up in each of them. (a) Find the side of the cube. (b) Find the lowest level of both in units of $h^2/8mR^2$. In which one has the electron less energy? Give a reason without a calculation. (c) Compare the second levels and their numbers of states. (d) A million electrons fill the levels of each box from below. Does the shape still matter much?
:::

::: exercise exr:agm-sodium-clusters (Drops of sodium) {level=2 kind=data}
In a small drop of sodium each atom gives one electron that moves through the whole drop. Treat the drop as a round well with hard walls. Each state has room for two electrons. (a) Fill the levels of @fig:agm-round-well from below. Which numbers of electrons fill a level completely? (b) @fig:agm-ex-clusters shows the energy of the last electron. After which numbers does it make a large jump? Why is a drop with such a number especially stable? (c) In a beam of sodium drops those with 8, 20, 40, 58 and 92 atoms are much more frequent than their neighbours [@knight1984]. What fits, and what does not? (d) At the rim of a real drop the potential rises slowly. Which states feel this most, those with a small or a large $l$? What does this do to the gap between 1f and 2p?
:::

::: figure fig:agm-ex-clusters {fig=q2-07-ex-clusters width=1}
The energy of the last electron if $N$ electrons fill a round well with hard walls, for @exr:agm-sodium-clusters. The energy is in units of the lowest level.
:::

::: exercise exr:agm-first-bound (A hole that holds nothing) {level=3 kind=derivation}
A round hole has the radius $R$ and the depth $U_0$. Outside $U = 0$. How deep must it be to hold a particle? Look at a state exactly at the edge, with $E = 0$. (a) Take $l = 0$. How does $u$ look outside? Show that the smallest depth is $\pi^2\hbar^2/8mR^2$. (b) Take $l = 1$. Show that $u \propto 1/r$ solves the equation outside. (c) Inside, the function of @exr:agm-round-one holds. Show that the smallest depth is now four times as large. (d) For a proton and a neutron the hole is about $\qty{34}{MeV}$ deep with $R = \qty{2.1}{fm}$ (@exr:sst-deuteron). Can they be bound with $l = 1$?
:::

::: figure fig:agm-ex-hole {fig=q2-07-ex-hole width=1}
The function $u(r)$ at the energy zero for @exr:agm-first-bound. The hole is as deep as it must be to hold a first state. (a) $l = 0$. (b) $l = 1$, in a hole that is four times as deep.
:::

## Molecules

::: exercise exr:agm-isotope (The rare relatives) {level=1 kind=data}
Of 90 atoms of carbon about one has the mass 13.003 units, not 12.000. (a) Find the reduced mass of ${}^{13}$CO, with 15.995 units for oxygen. (b) The bond is the same. Where do you expect the first line? (c) Do the same for C${}^{18}$O, with 17.999 units for the oxygen. (d) The measured lines lie at 110.201 and $\qty{109.782}{GHz}$ [@pickett1998]. By how much is the bond of ${}^{13}$CO shorter than that of the common molecule? Think of a reason. (e) A common molecule moves away from us, and its line arrives at $\qty{110.201}{GHz}$. How fast must it be? Could an astronomer mix up the two?
:::

::: exercise exr:agm-two-clouds (Two clouds) {level=2 kind=data}
@fig:agm-ex-cloud shows how the molecules of carbon monoxide are divided over the levels in two clouds. The numbers are calculated for gas at one temperature. (a) Find the temperature of each cloud from the levels 1 and 2. (b) Check your value for cloud A with the levels 0 and 1. (c) Suppose your ratio is wrong by 5 %. How wrong is the temperature of each cloud? Which levels would you use for a warm cloud? (d) The whole sky glows at $\qty{2.73}{K}$. Take a molecule that shares this temperature. How probable is it in the level 1?
:::

::: figure fig:agm-ex-cloud {fig=q2-07-ex-cloud width=1}
The parts of the molecules in the levels $l = 0$ to 6, for the two clouds of @exr:agm-two-clouds.
:::

## Beams

::: exercise exr:agm-three-magnets (Magnets in a row) {level=2 kind=computation}
A beam with $m_l = 1$ along $z$ goes into a magnet that is tilted by $60°$. (a) Which parts go into the three beams? (b) Take only the middle beam and send it into a third magnet, along $z$ again. What comes out? How can $m_l = -1$ appear, although the first beam had none of it? (c) Instead, someone leads the three beams together again, with nobody looking which way an atom went. What does the third magnet show now? (d) Nine magnets stand in a row, each tilted by $10°$ against the last one. You always take the upper beam. Which part of the atoms arrives with $m_l = 1$ along $x$? Compare with a single magnet at $90°$.
:::
