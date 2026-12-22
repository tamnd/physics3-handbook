---
title: Solutions
---

## Check yourself

::: answer chk:pho-observations
1. $K_\mathrm{max} = eV_0 = \qty{1.5}{eV}$, which is $1.5 \times \const{e} \times \qty{1}{V} = \qty{2.40e-19}{J}$.
2. The saturation current falls to a third, because a third as many electrons leave each second. The stopping potential stays the same.
3. Near $-V_0$ the current goes to zero smoothly, with a slope that is also zero at $-V_0$ (@eq:pho-retarding), so a small noise hides where it ends. The saturation current is a flat, large value that is easy to read.
:::

::: answer chk:pho-waves-fail
1. Doubling the intensity halves the delay. Doubling the work function doubles it.
2. $\bar{K}$ grows as $1/\omega^2$, which is as $\lambda^2$. Half the wavelength gives a quarter of the mean energy.
3. The trigger explains result 2: if the energy comes from the atom, it does not depend on the intensity. It also allows result 5, since the light does not need to supply the energy. Result 1 follows from any theory in which more light frees more electrons. It does not explain results 3 and 4: why the energy grows on a line with the frequency, with the same slope for every metal, and why each metal has a threshold where that line meets zero.
:::

::: answer chk:pho-einstein-equation
1. $h\nu = 1239.84/650 = \qty{1.91}{eV}$. This is less than $\qty{2.30}{eV}$, so the red light frees no electrons from potassium, at any power.
2. The photon energy doubles, but $K_\mathrm{max} = h\nu - \phi$ becomes $2h\nu - \phi$, which is more than $2(h\nu - \phi)$. So $K_\mathrm{max}$ more than doubles.
3. The lines are parallel, and each lies $\phi/e$ below the line through the origin, so they are $(\qty{4.3}{eV} - \qty{2.3}{eV})/e = \qty{2.0}{V}$ apart.
:::

## Problems

::: answer exr:pho-stop-energy
$\qty{3.36e-19}{J}$, $\qty{8.59e5}{m/s}$ and $2.50 \times 10^{12}$ electrons per second.
:::

::: solution exr:pho-stop-energy
By @eq:pho-kmax, $K_\mathrm{max} = eV_0 = \qty{2.1}{eV} = 2.1 \times \const{e} \times \qty{1}{V} = \qty{3.36e-19}{J}$. This is far below the rest energy of the electron, $\qty{511}{keV}$, so $K = \frac{1}{2}m_\mathrm{e}v^2$ holds, and $v_\mathrm{max} = \sqrt{2K_\mathrm{max}/m_\mathrm{e}} = \qty{8.59e5}{m/s}$. At large positive $V$ every electron reaches the anode, so the number per second is $I_\mathrm{s}/e = \qty{0.40e-6}{A}/\const{e} = 2.50 \times 10^{12}$.
:::

::: answer exr:pho-half-current
$x = 0.187$, at $V = \qty{-0.142}{V}$.
:::

::: solution exr:pho-half-current
Let $f(x) = 1 - x + x\ln x$. Then $f(0.1) = 0.670$, $f(0.2) = 0.478$, $f(0.18) = 0.511$, $f(0.19) = 0.494$, and bisection gives $f(x) = 0.5$ at $x = 0.187$. The voltage is $V = -xV_0 = -0.187 \times \qty{0.76}{V} = \qty{-0.142}{V}$: half the electrons are already turned back at a fifth of the stopping potential. The slope is $f'(x) = -1 + \ln x + 1 = \ln x$, which is zero at $x = 1$.
:::

::: answer exr:pho-efficiency
$2.04 \times 10^{14}$ photons per second; 0.061 of them, about one in sixteen.
:::

::: solution exr:pho-efficiency
A photon of $\qty{404.7}{nm}$ has $h\nu = \qty{1239.84}{eV.nm}/\qty{404.7}{nm} = \qty{3.064}{eV} = \qty{4.909e-19}{J}$. The power $\qty{1.00e-4}{W}$ brings $\qty{1.00e-4}{W}/\qty{4.909e-19}{J} = 2.04 \times 10^{14}$ photons each second. The current brings $\qty{2.0e-6}{A}/\const{e} = 1.25 \times 10^{13}$ electrons each second. The fraction is $1.25 \times 10^{13}/(2.04 \times 10^{14}) = 0.061$. The other photons are reflected, or they give their energy to electrons that lose it before they reach the surface. The number is a property of the model figure; real cathodes of pure metals free fewer electrons per photon.
:::

::: answer exr:pho-delay-sodium
$\qty{3.80e3}{s}$, about an hour.
:::

::: solution exr:pho-delay-sodium
$n = \rho N_\mathrm{A}/M = \qty{2.536e28}{m^-3}$, so $a = n^{-2/3} = \qty{1.159e-19}{m^2}$. The work function is $\qty{2.75}{eV} = \qty{4.406e-19}{J}$. By @eq:pho-delay, $t = \phi/(Ia) = \qty{4.406e-19}{J}/(\qty{1e-3}{W/m^2} \times \qty{1.159e-19}{m^2}) = \qty{3.80e3}{s}$, about 63 minutes. The measured delay is less than $\qty{3e-9}{s}$.
:::

::: answer exr:pho-thresholds
$\qty{539}{nm}$, $\qty{432}{nm}$ and $\qty{291}{nm}$. Potassium and calcium send out electrons in light of $\qty{404.7}{nm}$; silver does not.
:::

::: solution exr:pho-thresholds
By @eq:pho-threshold, $\lambda_0 = hc/\phi = \qty{1239.84}{eV.nm}/\phi$. This gives $\qty{539}{nm}$ for potassium, $\qty{432}{nm}$ for calcium and $\qty{291}{nm}$ for silver. Light frees electrons when its wavelength is shorter than $\lambda_0$. The violet line is shorter than the first two thresholds and longer than the third.
:::

::: answer exr:pho-two-points
The slope is $\qty{4.197e-15}{V.s}$, $h = \qty{6.724e-34}{J.s}$ and $\phi = \qty{2.35}{eV}$.
:::

::: solution exr:pho-two-points
The frequencies are $\nu = c/\lambda$: $\qty{8.2135e14}{Hz}$ and $\qty{6.8791e14}{Hz}$, with the difference $\qty{1.3344e14}{Hz}$. The slope is $(\qty{1.10}{V} - \qty{0.54}{V})/\qty{1.3344e14}{Hz} = \qty{4.197e-15}{V.s}$, and $h = e \times \text{slope} = \qty{6.724e-34}{J.s}$, which is 1.5 percent above $\const{h}$. By @eq:pho-line, $\phi = h\nu - eV_0$, which is $\qty{3.447}{eV} - \qty{1.10}{eV} = \qty{2.35}{eV}$ at the first point. Each $V_0$ is rounded to $\qty{0.01}{V}$, so each can be off by up to $\qty{0.005}{V}$, and the difference $\qty{0.56}{V}$ by up to $\qty{0.01}{V}$, which is 1.8 percent. Two points close together give a poor slope; Section 4 uses many points over a wide range of frequencies.
:::

::: answer exr:pho-entropy-count
About 2520 quanta; the entropy changes by $\qty{-2.41e-20}{J/K}$.
:::

::: solution exr:pho-entropy-count
A photon of $\qty{500}{nm}$ has $h\nu = \qty{2.480}{eV} = \qty{3.973e-19}{J}$, so $E/(h\nu) = \qty{1e-15}{J}/\qty{3.973e-19}{J} = 2517$, about 2520. For half the volume, @eq:pho-entropy gives $S - S_0 = 2517\,k_\mathrm{B}\ln\frac{1}{2} = \qty{-2.41e-20}{J/K}$. For the gas, each molecule is in the part $\mathcal{V}$ with the probability $\mathcal{V}/\mathcal{V}_0$, and the molecules move independently, so the probability that all $n$ are there is the product of $n$ such factors, $(\mathcal{V}/\mathcal{V}_0)^n$.
:::

::: answer exr:pho-two-photon
Two photons together give $\qty{3.10}{eV}$, so $K_\mathrm{max} = \qty{0.80}{eV}$. The condition of one photon per electron fails. The current grows as the square of the intensity.
:::

::: hint exr:pho-two-photon
Count the energy of two photons of $\qty{800}{nm}$. Then ask how the chance that one electron meets two photons within a short time depends on the number of photons per second.
:::

::: solution exr:pho-two-photon
One photon of $\qty{800}{nm}$ has $h\nu = \qty{1239.84}{eV.nm}/\qty{800}{nm} = \qty{1.55}{eV}$, less than $\phi$. In an intense pulse the photons are so dense that one electron can take two of them, within the short time that it keeps the energy of the first. Two photons give $2h\nu = \qty{3.10}{eV}$, and the electron can leave with up to $2h\nu - \phi = \qty{0.80}{eV}$. The condition of @law:pho-einstein that each electron takes one photon fails. The chance of the first photon is proportional to the intensity, and the chance of a second one in the short time after it is proportional to the intensity again, so the current grows as $I^2$: twice the intensity, four times the current.
:::
