---
title: Summary
---

- Dispersion. A medium has dispersion when the speed of a harmonic wave depends on its wave number. The dispersion relation $\omega(k)$ gives the angular frequency for each wave number. A string without stiffness has $\omega = vk$ and no dispersion, so a pulse on it keeps its shape (@der:dsp-no-dispersion). The chain of beads, a stiff string and water have dispersion.
- Two speeds. The crests move at the phase velocity $v_\mathrm{p} = \omega/k$ (@eq:dsp-phase-velocity), the slope of the chord from the origin to a point of the graph of $\omega(k)$. A group of crests, and with it the energy and the signal, moves at the group velocity $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ (@eq:dsp-group-velocity), the slope of the tangent. The sum of two waves of close wave numbers is a carrier inside an envelope (@eq:dsp-two-wave-sum). The envelope moves at $\Delta\omega/\Delta k$, which becomes $v_\mathrm{g}$ as $\Delta k \to 0$. When the graph bends down, $v_\mathrm{g} < v_\mathrm{p}$ and the crests run forward through the groups; when it bends up, $v_\mathrm{g} > v_\mathrm{p}$.
- The chain of beads. For $\omega = 2\sqrt{\kappa/m}\,|\sin(ka/2)|$ (@eq:dsp-chain), long waves have $v_\mathrm{p} = v_\mathrm{g} = a\sqrt{\kappa/m}$. Shorter waves have $v_\mathrm{g} < v_\mathrm{p}$, and at $k = \pi/a$ the group velocity is zero (@eq:dsp-chain-velocities). On a cord of nuts, waves $\qty{40}{cm}$ long have $v_\mathrm{p} = \qty{12.7}{m/s}$ and $v_\mathrm{g} = \qty{10.0}{m/s}$.
- Wave packets. A packet of half-width $w$ is a sum of harmonic waves with wave numbers in a band of half-width $2/w$ (@eq:dsp-gauss-spectrum). Its peak moves at $v_\mathrm{g}$. When $\omega'' \neq 0$ it spreads: $w(t) = w_0\sqrt{1 + (t/t_\mathrm{s})^2}$ with $t_\mathrm{s} = w_0^2/(2|\omega''|)$ (@eq:dsp-packet-width). A narrow packet spreads soonest. A group of swell of period $\qty{10}{s}$ and width $\qty{1}{km}$ doubles its width in $\qty{2.48}{h}$.
- The stiff string. Bending adds a fourth derivative to the wave equation (@eq:dsp-stiff-wave), and $\omega^2 = v^2k^2 + \beta k^4$ (@eq:dsp-stiff-string). Short waves are faster, and $v_\mathrm{g} > v_\mathrm{p}$. Overtone $n$ of a string of inharmonicity $B$ is sharp of $nf_1$ by the fraction $\tfrac12 B(n^2 - 1)$ (@eq:dsp-overtone-ratio), and $B = \pi^3 Y d^4/(64 F_\mathrm{T} L^2)$ (@eq:dsp-inharmonicity) is largest for short thick strings. The wire data of a grand piano give $B = 7.2 \times 10^{-4}$ for A4, and the rule that Young measured gives $7.6 \times 10^{-4}$. Piano tuners stretch the octaves to match the sharp partials.
- Water waves. The dispersion relation $\omega^2 = (gk + \gamma_\mathrm{s}k^3/\rho)\tanh(kh)$ (@eq:dsp-water) is stated in this chapter, not derived; Volume M5 (Fluid Mechanics) derives it. In deep water, gravity waves have $v_\mathrm{g} = v_\mathrm{p}/2$ (@eq:dsp-gravity-group), and capillary waves have $v_\mathrm{g} = \tfrac32 v_\mathrm{p}$ (@eq:dsp-capillary-group). In shallow water $v_\mathrm{p} = v_\mathrm{g} = \sqrt{gh}$ (@eq:dsp-shallow): a tsunami over an ocean $\qty{4000}{m}$ deep moves at $\qty{198}{m/s}$. The phase velocity on deep water has its least value, $\qty{0.231}{m/s}$, at the wavelength $\qty{1.71}{cm}$ (@eq:dsp-min-speed).
- Swell. In deep water, swell of period $T$ travels at $v_\mathrm{g} = gT/(4\pi)$ (@eq:dsp-swell-vg), so the long periods arrive first. From a storm $\qty{3000}{km}$ away, swell of $\qty{20}{s}$ arrives after $\qty{53.4}{h}$ and swell of $\qty{14}{s}$ after $\qty{76.2}{h}$. At a buoy the frequency rises on a straight line, $f = g(t - t_0)/(4\pi D)$ (@eq:dsp-swell-ridge). The spectra of buoy 46086 from 26 to 30 November 2024 put the storm $\qty{10000(700)}{km}$ away, to the south.
- The Kelvin wake. The waves of a boat keep pace with it, $v_\mathrm{p} = U\cos\theta$ (@eq:dsp-kelvin-pace), and their energy moves at half that speed. So the wake fills a wedge of half-angle $\arcsin(1/3) = 19.47^\circ$ (@eq:dsp-kelvin-angle), a full angle of about $39^\circ$. In deep water the angle does not depend on the speed of the boat; a faster boat makes a larger copy of the same pattern.
- The lab. For ripples on water, $\omega^2/k$ against $k^2$ is a straight line with the intercept $g$ and the slope $\gamma_\mathrm{s}/\rho$ (@eq:dsp-lab-line). The simulated readings of @lab:dsp-ripples give $\gamma_\mathrm{s} = \qty{0.0722(12)}{N/m}$ and a smallest speed of $\qty{0.227}{m/s}$ at $\qty{1.76}{cm}$. Short ripples measure the surface tension well and gravity poorly.

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $k$ | the wave number, $2\pi/\lambda$ | rad/m | @sec:dsp-phase-group |
| $\omega(k)$ | the dispersion relation of a medium | rad/s | @sec:dsp-phase-group |
| $v_\mathrm{p}$ | the phase velocity, $\omega/k$ | m/s | @sec:dsp-phase-velocity |
| $v_\mathrm{g}$ | the group velocity, $\mathrm{d}\omega/\mathrm{d}k$ | m/s | @sec:dsp-two-waves |
| $\kappa$ | the spring constant of one link of a chain of beads | N/m | @sec:dsp-chain |
| $a$ | the distance between the beads of a chain | m | @sec:dsp-chain |
| $w$ | the half-width of a wave packet, where its envelope falls to $1/e$ | m | @sec:dsp-packet-sum |
| $\omega''$ | the second derivative $\mathrm{d}^2\omega/\mathrm{d}k^2$ at the centre of a packet | m²/s | @sec:dsp-packet-peak |
| $t_\mathrm{s}$ | the spreading time of a Gaussian packet | s | @sec:dsp-packet-width |
| $\beta$ | the bending coefficient of a stiff string | m⁴/s² | @sec:dsp-bending |
| $Y$ | Young's modulus | Pa | @sec:dsp-bending |
| $B$ | the inharmonicity of a stiff string, a pure number | | @sec:dsp-overtones |
| $\gamma_\mathrm{s}$ | the surface tension of water | N/m | @sec:dsp-water |
| $h$ | the depth of the water | m | @sec:dsp-water |
| $D$ | the distance from a storm to a buoy | m | @sec:dsp-swell-sorting |
| $U$ | the speed of a boat | m/s | @sec:dsp-kelvin |
| $\theta_\mathrm{K}$ | the half-angle of a Kelvin wake | ° | @sec:dsp-kelvin |
