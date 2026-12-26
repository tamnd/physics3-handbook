---
title: The dimensions of common quantities
---

This table gives the dimensions of the quantities that come up most often in mechanics, heat and electricity. Each dimension is a product of powers of the base dimensions, as in @eq:dim-product: $\mathsf{L}$ length, $\mathsf{M}$ mass, $\mathsf{T}$ time, $\mathsf{I}$ electric current and $\Theta$ temperature. Use the table to check a formula by its dimensions (@sec:dim-homogeneity) and to write the dimension matrix of a problem (@sec:bpi-matrix). The symbol is the usual one; a chapter may give a letter another meaning, and its table of symbols says so.

## Mechanics

| Quantity | Symbol | SI unit | Dimension |
| --- | --- | --- | --- |
| length | $L$ | m | $\mathsf{L}$ |
| mass | $m$ | kg | $\mathsf{M}$ |
| time | $t$ | s | $\mathsf{T}$ |
| angle | $\theta$ | rad | 1 |
| area | $A$ | m² | $\mathsf{L}^{2}$ |
| volume | $V$ | m³ | $\mathsf{L}^{3}$ |
| speed | $v$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |
| acceleration | $a$ | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ |
| frequency | $f$ | Hz | $\mathsf{T}^{-1}$ |
| angular frequency | $\omega$ | rad/s | $\mathsf{T}^{-1}$ |
| density | $\rho$ | kg/m³ | $\mathsf{M}\mathsf{L}^{-3}$ |
| force | $F$ | N | $\mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ |
| momentum | $p$ | kg m/s | $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$ |
| energy, work | $E$, $W$ | J | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$ |
| power | $P$ | W | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$ |
| pressure, stress | $p$, $\sigma$ | Pa | $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ |
| spring constant, surface tension | $k$, $\gamma$ | N/m | $\mathsf{M}\mathsf{T}^{-2}$ |
| viscosity | $\eta$ | Pa s | $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$ |
| kinematic viscosity, diffusion coefficient | $\nu$, $D$ | m²/s | $\mathsf{L}^{2}\mathsf{T}^{-1}$ |
| gravitational constant | $G$ | m³/(kg s²) | $\mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$ |
| Planck constant | $h$, $\hbar$ | J s | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-1}$ |

## Heat

| Quantity | Symbol | SI unit | Dimension |
| --- | --- | --- | --- |
| temperature | $T$ | K | $\Theta$ |
| heat | $Q$ | J | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$ |
| heat capacity, Boltzmann constant | $C$, $k_\mathrm{B}$ | J/K | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}\Theta^{-1}$ |
| specific heat capacity | $c$ | J/(kg K) | $\mathsf{L}^{2}\mathsf{T}^{-2}\Theta^{-1}$ |
| thermal conductivity | $\kappa$ | W/(m K) | $\mathsf{M}\mathsf{L}\mathsf{T}^{-3}\Theta^{-1}$ |

## Electricity

| Quantity | Symbol | SI unit | Dimension |
| --- | --- | --- | --- |
| electric current | $I$ | A | $\mathsf{I}$ |
| electric charge | $q$ | C | $\mathsf{T}\mathsf{I}$ |
| voltage | $V$ | V | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}$ |
| resistance | $R$ | Ω | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-2}$ |
| capacitance | $C$ | F | $\mathsf{M}^{-1}\mathsf{L}^{-2}\mathsf{T}^{4}\mathsf{I}^{2}$ |
| electric field | $E$ | V/m | $\mathsf{M}\mathsf{L}\mathsf{T}^{-3}\mathsf{I}^{-1}$ |
| magnetic field | $B$ | T | $\mathsf{M}\mathsf{T}^{-2}\mathsf{I}^{-1}$ |
| electric constant | $\varepsilon_0$ | F/m | $\mathsf{M}^{-1}\mathsf{L}^{-3}\mathsf{T}^{4}\mathsf{I}^{2}$ |

Each line follows from a law that links the quantity to others. A force is a mass times an acceleration, a voltage is a power per current, and a resistance is a voltage per current. @ex:dim-gravitation and @ex:dim-viscosity find two lines of the table in this way. When you meet a quantity that is not in the table, find it the same way, from a law that you trust.
