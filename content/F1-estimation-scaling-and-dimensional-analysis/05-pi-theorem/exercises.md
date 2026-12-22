---
title: Exercises
---

## Groups and the matrix

::: exercise exr:bpi-spring-matrix {level=1 kind=derivation}
A body of mass $m$ hangs on a spring of stiffness $k_\text{s}$ and goes up and down with the amplitude $A$ and the period $T$. Gravity $g$ is on the list too. (a) Write the dimension matrix of $T$, $m$, $k_\text{s}$, $g$ and $A$. (b) Find its rank and the number of groups. (c) Find a basis of groups, with $T$ in one group only.
:::

::: exercise exr:bpi-star {level=1 kind=derivation}
A star of radius $R$ and mean density $\rho$ swells and shrinks under its own gravity with the period $T$. (a) Find $n$, $r$ and $k$ for the list $T$, $R$, $\rho$, $G$. (b) Write the law. Does the period depend on the radius? (c) Find $1/\sqrt{G\rho}$ for $\rho = \qty{1410}{kg/m^3}$, the mean density of the Sun, with $G = \const{G}$.
:::

::: exercise exr:bpi-spring-stretch {level=2 kind=derivation}
A force $F$ stretches a spring of stiffness $k_\text{s}$ and natural length $\ell$ by the length $x$. (a) Write the dimension matrix of $x$, $F$, $k_\text{s}$ and $\ell$. (b) Show that its rank is 2, and find the number of groups. (c) Find two groups, and write the law of Hooke, $x = F/k_\text{s}$, as a relation between them.
:::

::: exercise exr:bpi-new-quantity {level=3 kind=derivation}
A problem has $n$ quantities and a dimension matrix of rank $r$. One more quantity is put on the list. (a) Show that the number of groups grows by 1 if the column of the new quantity is a combination of the old columns. (b) Show that it stays the same if the new quantity brings a new base dimension that no other quantity has. (c) Put the temperature $\Theta$ of the air on the list of the pendulum. How many groups are there, and is $\Theta$ in any of them?
:::

## Fluids

::: exercise exr:bpi-pipe-flow {level=2 kind=derivation}
A liquid of viscosity $\eta$ flows slowly through a long straight pipe of diameter $D$ and length $l$ (@fig:bpi-exr-pipe). The pressure falls from $p_1$ to $p_2$, and $Q$ is the volume that flows each second. (a) With the list $Q$, $p_1 - p_2$, $l$, $D$, $\eta$, find $k$ and two groups. (b) In a long pipe the flow depends only on the fall of pressure per length, $(p_1 - p_2)/l$. Show that $Q = C(p_1 - p_2)D^{4}/(\eta l)$. (c) The full theory gives $C = \pi/128$. Find $Q$ for water in a pipe of 2.0 mm with $(p_1 - p_2)/l = \qty{1000}{Pa/m}$, and the mean speed $Q/(\pi D^{2}/4)$.
:::

::: figure fig:bpi-exr-pipe {fig=f1-05-exr-pipe width=0.8}
A long pipe of diameter $D$ and length $l$, for @exr:bpi-pipe-flow. The pressure falls from $p_1$ to $p_2$, and the liquid of viscosity $\eta$ flows at the rate $Q$.
:::

::: exercise exr:bpi-stokes {level=2 kind=context}
A steel ball of diameter 2.0 mm and density $\qty{7800}{kg/m^3}$ falls through a syrup of density $\qty{1400}{kg/m^3}$ and viscosity $\qty{10}{Pa.s}$. At its final speed the drag of @eq:bpi-stokes equals the weight less the buoyancy, $(\rho_\text{b} - \rho)g\pi D^{3}/6$. (a) Find the final speed. (b) Find $\mathrm{Re}$, and say if the law of Stokes holds. (c) How long does the ball take to fall 0.10 m? How can this give the viscosity of a syrup?
:::

::: exercise exr:bpi-sand {level=3 kind=computation}
A grain of quartz sand of diameter 0.20 mm and density $\qty{2650}{kg/m^3}$ sinks in water of @ex:bpi-same-re. Find its final speed. Its speed is the unknown, so use the group $C_\mathrm{D}\mathrm{Re}^{2}$ of @sec:bpi-choosing and the curve of @fig:bpi-drag-curve. Compare with the speed from the law of Stokes.
:::

::: exercise exr:bpi-ship {level=2 kind=context}
A ship of length $L$ makes waves as it moves at the speed $v$ (@fig:bpi-exr-ship). A model 25 times shorter is towed in a tank at the speed $v_\text{m}$. Take the list of the power $P$ to drive the hull to be $P$, $\rho$, $v$, $L$ and $g$, with no viscosity. (a) Find two groups, one of them $v^{2}/(gL)$. (b) At what speed must the model move so that the waves have the same shape? Give $v_\text{m}$ for $v = \qty{10}{m/s}$. (c) Find the ratio of the power of the model to the power of the ship. (d) Can the model have the same $\mathrm{Re}$ in water too?
:::

::: figure fig:bpi-exr-ship {fig=f1-05-exr-ship width=1}
A ship of length $L$ at the speed $v$ and its model, 25 times shorter, at the speed $v_\text{m}$, for @exr:bpi-ship.
:::

## Blasts

::: exercise exr:bpi-trinity-density {level=1 kind=computation}
The test site is high above the sea, so its air is less dense. (a) Find the mean energy of @ex:bpi-trinity-energy with $\rho_0 = \qty{1.06}{kg/m^3}$ in place of 1.2. (b) By what factor would all the radii have to be too large to give the same change of the energy?
:::

::: exercise exr:bpi-trinity-time {level=2 kind=data}
Use the data set `taylor-trinity`. (a) Find the energy from the point at 1.93 ms and 48.7 m, with $S = 1$ and $\rho_0 = \qty{1.2}{kg/m^3}$, in kilotons. (b) Use @eq:bpi-blast and the point at 25.0 ms to predict the radius at 100 ms. (c) Give one reason why the prediction at 100 ms is less sure than the fit from 0.24 ms to 62 ms.
:::

::: exercise exr:bpi-supernova {level=2 kind=context}
A supernova puts about $\qty{1e44}{J}$ into the thin gas between the stars, with a density of about $\qty{1.67e-21}{kg/m^3}$, one hydrogen atom in each cubic centimetre. Use @eq:bpi-blast with $S = 1$. (a) Find the radius of the shock 1000 years after the explosion, in parsecs, where one parsec is $\qty{3.086e16}{m}$ and one year is $\qty{3.156e7}{s}$. (b) By what factor does the radius grow from 1000 to 10 000 years? (c) In the first years, the gas thrown out by the star has more mass than the gas that the shock has swept up. Which condition of @eq:bpi-blast fails then?
:::

## Draining

::: exercise exr:bpi-tin-data {level=2 kind=data}
A tin of diameter 100 mm has a hole of 5 mm in its bottom. It is filled to the height $H$, and the time $t$ to empty it is measured (@fig:bpi-exr-tin). The readings are simulated. For $H = 0.04$, 0.08, 0.12, 0.16 and 0.20 m the times are 57.6, 83.1, 100.2, 117.4 and 129.8 s. (a) Use @eq:bpi-drain with $h_1 = H$ and $h_2 = 0$. What exponent of $H$ do you expect when $d$ and $D$ stay the same? (b) Find the slope from the first and the last point. (c) The fit gives the slope $0.505 \pm 0.007$. Compare it with (a). (d) Find $t\sqrt{g/H}$ for each point. What does the result show?
:::

::: figure fig:bpi-exr-tin {fig=f1-05-exr-tin width=0.8}
The times to empty a tin from five heights, on log-log axes, with the line of a fit, for @exr:bpi-tin-data. The readings are simulated.
:::
