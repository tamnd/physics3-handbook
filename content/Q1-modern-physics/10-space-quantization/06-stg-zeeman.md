---
title: The Zeeman effect
---

A field of one tesla cannot line up atomic magnets (@ex:stg-thermal), but it does shift their energies by about $\mu_\mathrm{B}B$. A shift of $\qty{6e-5}{eV}$ is far too small to see in a single atom. The light that atoms give out shows it, since a spectral line measures the difference of two levels with great precision. This section reads space quantization from the colours of light, twenty-six years before the experiment of Gerlach and Stern.

## Levels in a field

A level with the orbital quantum number $l$ has $2l + 1$ settings of its moment, with $\mu_z = -m_l\mu_\mathrm{B}$ (@eq:stg-muz-orbit). In the field $B$ along $z$ each setting has its own energy, $U = -\mu_zB$. The level splits into $2l + 1$ sublevels, spaced evenly,
$$
E = E_0 + m_l\,\mu_\mathrm{B}B, \qquad m_l = -l, \ldots, l.
$$ {#eq:stg-zeeman-levels}
The splitting of spectral lines in a magnetic field is the **Zeeman effect**. When an atom drops from one level to another, it gives out a photon of the energy difference. Not every pair of sublevels gives light. For the strong lines of atoms, $m_l$ of the upper sublevel minus $m_l$ of the lower one is $0$ or $\pm 1$. Q2 derives this rule; here we take it from the spectra.

Take a line whose levels have no spin moment, because the spins of the electrons add to zero. Then both levels follow @eq:stg-zeeman-levels with the same spacing. Every jump with the same change of $m_l$ has the same energy, whatever the two levels are. A single line becomes three, at the energies $E_\mathrm{ph}$ and $E_\mathrm{ph} \pm \mu_\mathrm{B}B$. This is the normal Zeeman effect. In frequency the three lines lie
$$
\Delta f = \frac{\mu_\mathrm{B}B}{h} = \frac{eB}{4\pi m_\mathrm{e}}
$$ {#eq:stg-zeeman-df}
apart, $\qty{14.0}{GHz}$ in a field of $\qty{1}{T}$, for any line of any atom. In wavelength the shift is $\Delta\lambda = \lambda^2\Delta f/c$, so
$$
\Delta\lambda = \frac{eB\lambda^2}{4\pi m_\mathrm{e}c}.
$$ {#eq:stg-zeeman-dl}

The red line of cadmium at $\qty{643.847}{nm}$ is such a line [@kramida2026]. Its upper level has $l = 2$ and five sublevels, and its lower level has $l = 1$ and three. Of the fifteen pairs, nine obey the rule, and they fall into three groups of three with one energy each, @fig:stg-zeeman-levels. Seen across the field, all three lines are polarized along straight lines. Seen along the field, the middle line is missing, and the outer two are circularly polarized in opposite senses.

::: figure fig:stg-zeeman-levels {fig=q1-10-zeeman-levels width=1 interactive=zeeman-split alt="Two panels. Panel a: an energy level diagram. On the left, without field, an upper level labelled l = 2 and a lower level labelled l = 1 joined by one arrow. On the right, in a field, the upper level is split into five evenly spaced lines labelled m l from 2 to minus 2 and the lower level into three lines labelled 1, 0 and minus 1, with the same spacing. Nine downward arrows join them: three solid arrows with no change of m l in the middle, and three dashed arrows on each side for a change of plus or minus one. Panel b: a spectrum with three vertical lines above a wavelength axis, labelled 0 at the centre, plus one on the left and minus one on the right, for m l of the upper sublevel minus m l of the lower one. The spacing between neighbouring lines is marked Delta lambda."}
The normal Zeeman effect of the red cadmium line, $\qty{643.847}{nm}$. (a) In a field the levels $l = 2$ and $l = 1$ split into five and three sublevels with the spacing $\mu_\mathrm{B}B$, @eq:stg-zeeman-levels. The nine jumps allowed by the rule for $m_l$ give only three energies. (b) The line splits into three lines, $\Delta\lambda$ apart, @eq:stg-zeeman-dl. The labels give $m_l$ of the upper sublevel minus $m_l$ of the lower one. The spacing is drawn much larger than it is. The moving version lets you raise the field and watch the levels and the lines move apart.
:::

::: example ex:stg-zeeman-500 (A line at 500 nm in 0.3 T)
A normal Zeeman line at $\lambda = \qty{500}{nm}$ is seen in a field of $\qty{0.3}{T}$. Find the energy shift, the shift in wavelength and the resolving power $\lambda/\Delta\lambda$ that a spectrograph needs to separate the lines.

By @eq:stg-bohr-magneton, $\mu_\mathrm{B}B = \qty{5.788e-5}{eV/T} \times \qty{0.3}{T} = \qty{1.74e-5}{eV}$. The photon itself carries $hc/\lambda = \qty{2.48}{eV}$, so the shift is seven parts in a million. By @eq:stg-zeeman-dl,
$$
\Delta\lambda = \frac{(\qty{1.602e-19}{C})(\qty{0.3}{T})(\qty{5.00e-7}{m})^2}{4\pi(\qty{9.109e-31}{kg})(\qty{2.998e8}{m/s})} = \qty{3.50e-12}{m}.
$$
That is $\qty{0.0035}{nm}$. The spectrograph needs $\lambda/\Delta\lambda = 1.43 \times 10^5$. A good grating gives this, a prism does not.
:::

## Zeeman's measurement of e/m

Pieter Zeeman put a sodium flame between the poles of an electromagnet in Leiden on 2 September 1896. With the field of about $\qty{1}{T}$ switched on, the yellow D lines became two to three times as wide [@kox1997]. By @eq:stg-zeeman-dl the shift at $\qty{589}{nm}$ is only $\qty{0.016}{nm}$, too small to split the lines with his grating. Zeeman reported the widening at the end of October, and Hendrik Lorentz explained it within days. In his model an electric charge bound in the atom moves in circles in the field. Its frequency shifts by $eB/(4\pi m)$, @eq:stg-zeeman-df for a charge $e$ with the mass $m$. Lorentz predicted three lines across the field and two circularly polarized lines along it. Zeeman saw the polarization on 23 November 1896, and in 1897 a blue line of cadmium split into separate lines [@zeeman1897; @kox1997].

From the width of the lines Zeeman found the ratio of the charge to the mass of the moving charge. His value was about $10^7$ in the units of the time, emu per gram, which is $\qty{1e11}{C/kg}$ [@kox1997]. The hydrogen ion of electrolysis has $\qty{9.6e7}{C/kg}$, about a thousand times less. The charge was negative. Months later J. J. Thomson found a ratio of the same size for cathode rays (@sec:cri-new-rays). Today's value is $e/m_\mathrm{e} = \qty{1.759e11}{C/kg}$, so Zeeman came within a factor of two with nothing more than a widening. Zeeman and Lorentz shared the Nobel Prize in Physics for 1902.

## Fields on the Sun

In 1908 George Ellery Hale looked at sunspots with the tower telescope on Mount Wilson in California. Earlier observers had seen that some lines of a sunspot look doubled or widened. Hale showed that the two parts are circularly polarized in opposite senses, as in a laboratory source seen along the field [@hale1908]. So a sunspot holds a magnetic field along the line of sight. From the splitting he found about 0.26 to $\qty{0.29}{T}$, thousands of times the field of the Earth [@hale1908; @borrero2011]. It was the first magnetic field measured outside the Earth.

::: figure fig:stg-sunspot {fig=q1-10-sunspot width=1 alt="Two panels. Panel a: a dark round sunspot with a grey ring around it on a light background, crossed by a thin vertical line labelled slit. Panel b: a strip of spectrum with wavelength increasing to the right and position along the slit upwards. A dark vertical absorption line runs from top to bottom. Where the slit crosses the spot, in the middle of the strip, the line splits into two dark lines that bow apart, and the gap is marked 2 Delta lambda."}
A sketch of what Hale saw. (a) The slit of the spectrograph crosses a sunspot. (b) Along the slit, an absorption line is single on the bright surface and splits into two lines where the slit crosses the spot. Seen along the field, the middle line of the triplet is missing. The splitting is drawn much larger than it is.
:::

Astronomers still measure solar fields this way. They choose lines whose levels carry spin, because these shift more than the normal Zeeman lines. The shift of such a line is a number $g_\mathrm{eff}$ times the normal shift of @eq:stg-zeeman-dl. The iron line at $\qty{630.25}{nm}$, used by many solar telescopes, has $g_\mathrm{eff} = 2.5$ [@borrero2011; @franz2016].

::: example ex:stg-sunspot (The field of a sunspot)
In the spectrum of a sunspot each outer part of the iron line at $\qty{630.25}{nm}$ lies $\qty{0.010}{nm}$ from the centre. Find the field, and the field that a normal Zeeman line with the same shift would mean.

With the factor $g_\mathrm{eff}$, @eq:stg-zeeman-dl gives
$$
B = \frac{4\pi m_\mathrm{e}c\,\Delta\lambda}{g_\mathrm{eff}\,e\lambda^2} = \frac{4\pi(\qty{9.109e-31}{kg})(\qty{2.998e8}{m/s})(\qty{1.0e-11}{m})}{2.5\,(\qty{1.602e-19}{C})(\qty{6.3025e-7}{m})^2} = \qty{0.22}{T}.
$$
A normal line with $g_\mathrm{eff} = 1$ and the same shift would mean $\qty{0.54}{T}$. Mixing up the two would give a field 2.5 times too large. The field of $\qty{0.22}{T}$ is close to what Hale found, and about four thousand times the field of the Earth.
:::

## The anomalous effect

Most lines do not split into three. In 1898 observers found lines that split into more parts [@kox1997]. The D line of sodium at $\qty{589.6}{nm}$ splits into four lines, and the one at $\qty{589.0}{nm}$ into six [@eisberg1985]. No model built on orbits explained this anomalous Zeeman effect until 1925. Its explanation needs the spin and its g-factor of 2 (@sec:stg-spin). A level that holds both an orbital and a spin moment has sublevels spaced by $g\mu_\mathrm{B}B$. Its $g$ is its own and differs from level to level. Then the jumps no longer fall into three groups. The doublets of sodium and its anomalous Zeeman effect were what Uhlenbeck and Goudsmit wanted to explain in 1925 [@uhlenbeck1925]. The silver beam and the sodium lines show the same electron spin.

::: check chk:stg-zeeman
1. A normal Zeeman line is seen in a field of $\qty{2.0}{T}$. How far apart in frequency are its three lines?
2. Why does a normal Zeeman line give three lines and not five, though its upper level has five sublevels?
3. Why did Hale see two lines in a sunspot, not three?
:::
