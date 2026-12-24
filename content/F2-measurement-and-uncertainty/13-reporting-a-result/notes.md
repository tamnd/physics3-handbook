---
title: Notes
---

## History

::: note {for=history}
Bernard Welch gave the approximate degrees of freedom of a combination of variances in 1947 [@welch1947]. He was extending the comparison of two means to several variances that differ. Franklin Satterthwaite had found the same formula a year earlier, for estimates of components of variance [@satterthwaite1946]. The GUM took it over in 1993 for the coverage factor of a budget [@jcgm2008gum]. Its supplement of 2008 on the Monte Carlo method gives coverage intervals without any $k$ [@jcgm2008mc].
:::

::: note {for=history}
The closed formula for the gravity on a spinning ellipsoid is due to Carlo Somigliana. The Geodetic Reference System 1980 adopted it with its constants [@moritz2000], and WGS 84 keeps it with its own [@nima2000]. The map of the gravity disturbance used here, GGMplus, came in 2013 [@hirt2013]. It joins gravity measured from satellites and on the ground with the shape of the land.
:::

## Where it goes

The model of normal gravity is the first step of physical geodesy, which maps the field of the Earth from satellites and gravimeters. The reference systems GRS80 [@moritz2000] and WGS 84 [@nima2000] fix the ellipsoid that the maps and phones use. The $t$ distribution and its intervals are derived in math3:S22, Chapter 9. The distribution of a sample variance, from which @eq:rpt-uu follows, is treated in math3:P2, Chapter 5.

## Other books

The GUM [@jcgm2008gum] gives the rules of this chapter in its Section 7 and its Annex G. Its Annex E holds the table of the uncertainty of an uncertainty. Taylor [@taylor1997] rounds an uncertainty to one significant figure, or two when the first is a 1, in his Section 2.2. The rule of two digits is the safer one when others will compute with your result. The VIM [@jcgm2012vim] defines expanded uncertainty, coverage factor, coverage interval and coverage probability in a few lines each.
