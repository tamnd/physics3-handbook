---
title: Screens and paints
---

Let a small drop of water fall on the screen of a phone that shows a white page. The drop works as a magnifying glass. Under it the white breaks into tiny dots of red, green and blue, packed in rows. There is no white dot and no yellow one. Yet the page looked white a moment before, and a yellow flower on the same screen looks yellow.

## Three lights make every colour

Each dot of the screen is a small lamp that gives light of one colour. A set of one red, one green and one blue dot forms a pixel, as @fig:col-pixel shows. The dots are too small for the eye to tell apart, so their light falls on the same few cones. The cones add the three lights. This is **additive colour mixing**: the colour we see comes from the sum of the lights.

::: figure fig:col-pixel {fig=b1-10-pixel width=0.9}
A small patch of a phone screen, much enlarged. Each pixel holds a red, a green and a blue dot that shine on their own. A lit dot is drawn filled, and a dark one as an outline. Panel (a) shows white, with all three dots lit. Panel (b) shows yellow, with only the red and the green dots lit. The pixels are $\qty{55}{µm}$ apart, as on a screen with 460 pixels to the inch. The shapes of the dots differ from one make of screen to another.
:::

Why do three lights suffice? The eye reports only three numbers, the responses of the L, M and S cones (@sec:col-light-and-colour). A screen that sets three lights can set those three numbers, within limits. To show yellow, it lights the red and the green dots. They excite the L and M cones as a pure yellow line would, which is the metamer of @ex:col-metamer. All three dots at full power look white, and with none lit the pixel looks black. No light of $\qty{580}{nm}$ leaves the screen, yet you see yellow.

::: example ex:col-pixel (How close before you see the pixels)
A phone screen has 460 pixels to the inch, or $\qty{25.4}{mm}$. A sharp eye can tell two points apart when they are at least one minute of arc apart, $1/60$ of a degree. From how close can such an eye see the separate pixels?

*Estimate.* A pixel is about $\qty{0.05}{mm}$ across. One minute of arc is about $3 \times 10^{-4}$ radian, so the distance is about $0.05/(3 \times 10^{-4})$, near $\qty{170}{mm}$.

*Solution.* The pixels are $\qty{25.4}{mm}/460 = \qty{0.0552}{mm}$ apart. One minute of arc is $(1/60) \times \pi/180 = 2.909 \times 10^{-4}$ radian. For a small angle, the distance is the size divided by the angle:
$$ L = \frac{\qty{0.0552}{mm}}{2.909 \times 10^{-4}} = \qty{190}{mm} . $$

*Check.* We hold a phone about $\qty{300}{mm}$ from the eye, farther than $\qty{190}{mm}$. So the pixels merge and the page looks smooth, as it does. The drop of water of the opening brings the eye close enough in effect to see them.
:::

## The colours a screen can show

Not every colour can be made from three fixed lights. To see why, the CIE draws all colours on one chart, from the three cone curves of @fig:col-cones [@stockman2023]. It mixes the curves into three new ones, $\bar x$, $\bar y$ and $\bar z$. Each light gets two numbers, $x$ and $y$, its shares of the first two. The brightness drops out, so each colour is one point. The pure lines of the spectrum lie on a curved edge shaped like a horseshoe, as @fig:col-gamut shows. Every real light lies inside it, and white sits near the middle.

::: figure fig:col-gamut {fig=b1-10-gamut width=0.8 interactive=col-mixing}
The chart of colours, computed from the cone curves of the data set `cone-fundamentals` with the formulas of the CIE. The curved edge holds the pure lines from $\qty{390}{nm}$ to $\qty{700}{nm}$, marked every few tens of nanometres. The straight line at the bottom joins violet and red. The triangle joins three pure lines, at $\qty{630}{nm}$, $\qty{530}{nm}$ and $\qty{465}{nm}$, and holds every colour that a screen with those three lights can show. The point W is white, equal power at every wavelength. In the moving version sliders set the power of the three lights. Discs of light show the mix on your own screen, and a dot marks its point on the chart.
:::

A mix of two lights lies on the straight line between their points, nearer the stronger one. A mix of three lies inside their triangle. So a screen with red, green and blue lamps can show only the colours inside its triangle. Even with three pure lines, at $\qty{630}{nm}$, $\qty{530}{nm}$ and $\qty{465}{nm}$, the triangle covers about two thirds of the area of the chart. The rich blue-greens near $\qty{500}{nm}$ lie outside it. The dots of a real screen give bands of colour, not pure lines. So their points sit inside the edge, and the triangle is smaller still. That is why a photo of a peacock or a kingfisher never looks as bright on a screen as the bird does.

## Paints take colours away

Paint works the other way. A screen makes light, while paint only returns part of the light that falls on it. A red apple absorbs most of the blue and green of daylight and sends back the red. Each pigment takes some colours away, so this is called **subtractive colour mixing**.

The printer of an office shows it best. It uses cyan, magenta and yellow inks on white paper. Each ink is a filter that takes away about a third of the spectrum, as @fig:col-mixing shows. Cyan takes away red, magenta takes away green, and yellow takes away blue. Mix yellow and cyan, and only what both let through is left. Yellow passes green and red, cyan passes blue and green, so the mix returns green. All three inks together take away almost everything, and the paper looks black.

::: figure fig:col-mixing {fig=b1-10-mixing width=1}
(a) Additive mixing: three overlapping discs of red, green and blue light on a dark wall. Where two overlap they make yellow, cyan and magenta, and where all three overlap they make white. (b) Subtractive mixing: three overlapping discs of yellow, cyan and magenta ink on white paper. Where two overlap they leave red, green and blue, and where all three overlap they leave black. The shades of grey only hint at the colours, and the words name them.
:::

::: example ex:col-yellow-cyan (Yellow and cyan ink)
Model the inks as perfect filters. Yellow passes all light from $\qty{500}{nm}$ up and none below. Cyan passes all light below $\qty{600}{nm}$ and none above. Light with equal power at each wavelength falls on paper printed with both inks. What colour does the eye see?

*Estimate.* Only the band from $\qty{500}{nm}$ to $\qty{600}{nm}$ passes both filters. That band sits near the peaks of the M and L cones and far from the S cone, so the colour should be green.

*Solution.* Add up the rows of the data set `cone-fundamentals` from $\qty{500}{nm}$ to $\qty{595}{nm}$. Divide each cone sum by its sum over the whole table, which stands for white light. The L cone gets 0.689 of its response to white, the M cone 0.806 and the S cone 0.034. The M response is the largest and the S response almost nothing. By @fig:col-cones that pattern is green.

*Check.* White gives 1 to each cone. The mix gives less to each, as a filter must, and least to S, as the estimate said. The colour is darker than the white paper, as any print is.
:::

A real ink does not cut as sharply as the model, and two real paints often take away more than either does by itself. So mixed paints tend to look darker and duller than the colours they came from.

A green leaf is a filter of the same kind. Its chlorophyll absorbs blue and red light strongly and uses their energy to grow. It absorbs less of the green, so part of the green comes back to the eye. The leaf also sends back much of the infrared beyond the red, which we cannot see. Cameras on satellites use the jump from dark red to bright infrared to map where plants grow.

::: check chk:col-screens
1. A screen lights the green and the blue dots of every pixel at full power and the red ones not at all. What colour do you see?
2. Why can no screen show a pure spectral blue-green near $\qty{500}{nm}$ with three lights at $\qty{630}{nm}$, $\qty{530}{nm}$ and $\qty{465}{nm}$?
3. Which two of the inks cyan, magenta and yellow make red when printed on top of each other?
:::
