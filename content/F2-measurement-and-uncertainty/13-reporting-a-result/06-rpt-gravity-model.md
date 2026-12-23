---
title: A model of gravity
---

How can you test a value of $g$ that you measured at home? No reference instrument stands in the kitchen. Geodesists, though, have a model that gives the gravity of the Earth at any place from its latitude and height. Over the land between 60° S and 60° N it is good to better than 1 part in 1000. This section builds that model, says what it leaves out, and turns it into a reference with an uncertainty.

## Gravity on the ellipsoid

The Earth is close to an ellipsoid of revolution, flattened at the poles by about 1 part in 298 and spinning once a day. Gravity on such a body is weaker at the equator for two reasons. The equator lies farther from the centre, and the spin pulls outward most there. The World Geodetic System 1984 (WGS 84) fixes the ellipsoid and its spin. With them it fixes the gravity on its surface, called normal gravity. At the geodetic latitude $\varphi$ it follows the closed formula of Somigliana [@nima2000]:
$$ \gamma_0(\varphi) = \gamma_\mathrm{e}\, \frac{1 + k_\mathrm{s} \sin^2\varphi}{\sqrt{1 - e^2 \sin^2\varphi}} , $$ {#eq:rpt-somigliana}
with $\gamma_\mathrm{e} = \qty{9.7803253359}{m/s^2}$ at the equator, $k_\mathrm{s} = 0.00193185265241$ and the squared eccentricity $e^2 = 0.00669437999014$. Normal gravity runs from $\qty{9.780325}{m/s^2}$ at the equator through 9.806198 m/s² at 45° to 9.832185 m/s² at the poles (@fig:rpt-gravity). The data set `normal-gravity` (in `data/S14/normal-gravity/extract/`) lists it every 5° and at a few cities. Near 21° it grows by 0.00060 m/s² per degree of latitude, and near 45° by 0.00091 m/s². The latitude that a map or a phone gives is the geodetic latitude of WGS 84, and to 0.01° it is more than good enough.

::: figure fig:rpt-gravity {fig=f2-13-gravity width=1 interactive=rpt-gravity}
The model of normal gravity and the sizes that matter when a home value of $g$ is compared with it. (a) The normal gravity $\gamma_0$ of @eq:rpt-somigliana against the latitude, with dots at Hanoi and Oslo. A hollow dot at 49.21° marks where it equals the 9.8100 m/s² of the simulated readings. (b) Six sizes in m/s² on a logarithmic scale. From the top they are the change from the equator to the pole, the expanded uncertainty of the lab of Chapter 12 and the change over 1 km of height. Below come the root mean square of the gravity disturbance on land, the change over 10 m of height, and the term in $h^2$ at 1 km. In the moving figure you set the latitude, the height and a measured value, and read the gap from the model.
:::

## Height

Gravity falls off with the height above the ellipsoid. To second order in the height $h$ [@nima2000],
$$ \gamma(\varphi, h) = \gamma_0(\varphi) \left[ 1 - \frac{2}{a}\left(1 + f + m - 2f\sin^2\varphi\right) h + \frac{3}{a^2}\, h^2 \right] . $$ {#eq:rpt-gamma-h}
Here $a = \qty{6378137}{m}$ is the semi-major axis and $f = 1/298.257223563$ the flattening. The number $m = 0.00344978650684$ compares the spin with gravity at the equator. The linear term is the free-air gradient. At 45° it is $\qty{3.086e-6}{s^{-2}}$, so gravity falls by 0.0031 m/s² for each kilometre of height. A sphere of the mean radius, 6371 km, would give $2g/R = \qty{3.078e-6}{s^{-2}}$, and the shape and the spin add the rest. The gradient hardly depends on the latitude: it is $\qty{3.0877e-6}{s^{-2}}$ at the equator and $\qty{3.0834e-6}{s^{-2}}$ at the poles. The term in $h^2$ adds $\qty{7.2e-7}{m/s^2}$ at 1 km.

The height in @eq:rpt-gamma-h is measured from the ellipsoid. Maps and phones give the height above sea level, which differs from it by the height of the geoid. On land between 60° S and 60° N that difference lies between about $-99$ m and $+87$ m [@hirt2013]. Even 100 m would move $\gamma$ by $\qty{3.1e-4}{m/s^2}$, 2 percent of the $u_\mathrm{c}$ of our lab. So for a lab at home the height above sea level will do. One floor of a house, 3 m, changes $\gamma$ by $\qty{9.3e-6}{m/s^2}$.

::: example ex:rpt-normal (Normal gravity at two places)
Find the normal gravity (a) at the latitude 21.0° and 10 m above the ellipsoid, and (b) at 52.0° and 50 m.

*On the ellipsoid.* @eq:rpt-somigliana gives $\gamma_0 = \qty{9.786960}{m/s^2}$ at 21.0° and $\gamma_0 = \qty{9.812474}{m/s^2}$ at 52.0°.

*The height.* The free-air term of @eq:rpt-gamma-h takes off $\qty{3.09e-5}{m/s^2}$ for 10 m and $\qty{15.43e-5}{m/s^2}$ for 50 m. The term in $h^2$ is below $10^{-8}$ m/s² for both.

*Result.* (a) $\gamma = \qty{9.786929}{m/s^2}$. (b) $\gamma = \qty{9.812320}{m/s^2}$.

*Check.* The data set gives 9.786978 m/s² for Hanoi, at 21.03° on the ellipsoid. The extra 0.03° adds about $0.03 \times 0.00060 = \qty{0.000018}{m/s^2}$ to the $\gamma_0$ of (a), which gives 9.786978 m/s².
:::

## What the model leaves out

Normal gravity belongs to a smooth ellipsoid. The real Earth has mountains, valleys and rocks of different density. So $g$ at a place differs from $\gamma$ at the same point, and the difference is called the gravity disturbance. The model GGMplus maps it on a grid of about 200 m over all the land between 60° S and 60° N [@hirt2013]. The grid has some three billion points. Over those points the disturbance has a root mean square of $\qty{0.00048}{m/s^2}$. It ranges from $-0.00456$ to $+0.00714$ m/s², and $g$ itself from 9.76392 to 9.81974 m/s².

For a place whose disturbance you have not looked up, treat it as a Type B input. Its estimate is zero, and its standard uncertainty is the root mean square over land, $u_\mathrm{d} = \qty{0.00048}{m/s^2}$. That is the reference with an uncertainty. A measurement whose $u$ is far above $u_\mathrm{d}$ can use it as it stands. A measurement near $u_\mathrm{d}$ needs the disturbance of its own place, which GGMplus gives.

## The comparison

A measured $g$ with the standard uncertainty $u_\mathrm{c}$ is compared with the model at the same place by
$$ \zeta = \frac{g - \gamma(\varphi, h)}{\sqrt{u_\mathrm{c}^2 + u_\mathrm{d}^2}} . $$ {#eq:rpt-zeta-model}
This is the $\zeta$ of @eq:cmb-compatible, with the model as the second result. It holds when the two share no input, which is true here, since the model uses none of your readings. It also takes the uncertainties of $\varphi$ and $h$ as small. A latitude good to 0.01° and a height good to 10 m move $\gamma$ by less than $\qty{1e-5}{m/s^2}$ and $\qty{3.1e-5}{m/s^2}$. As before, the two are compatible when $\lvert \zeta \rvert \le 2$.

::: check chk:rpt-gravity
1. By how much does normal gravity change from the equator to the pole? Give the two reasons.
2. You carry a gravimeter from the ground floor to the top of a building 120 m high. By how much does its reading fall?
3. A result has $u_\mathrm{c} = \qty{0.0003}{m/s^2}$. Can it use $u_\mathrm{d} = \qty{0.00048}{m/s^2}$ for the model, or must it find the disturbance of its place?
:::
