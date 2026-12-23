---
title: The camera
---

A camera has no eye behind it, so its lens must make a real image on a sensor, as in @sec:lns-images. The lens must also let in the right amount of light and choose which distances look sharp. One opening inside the lens controls both, and this section follows it.

## Stops and pupils

Every camera lens has an iris diaphragm, a ring of thin blades that opens and closes. It is the aperture stop of the lens (@sec:opi-telescope), as the iris is for the eye. In a lens of several elements the iris sits between the glasses. From the front you see it through the elements in front of it, and this image is the entrance pupil. All the light that reaches the sensor passes through the entrance pupil, so its diameter $D$ sets the width of every beam (@fig:opi-stops). The image of the same stop seen from the sensor is the exit pupil, as in the telescope.

::: figure fig:opi-stops {fig=e3-04-stops width=1}
(a) A camera lens focused on a far scene, not to scale. The iris inside the lens is the aperture stop. Seen from the front, its image is the entrance pupil, of diameter $D$. Each parallel beam from the scene fills the entrance pupil and meets at one point of the sensor, at the distance $f$ behind the lens. (b) The iris seen from the front at f/2 and at f/4. At f/4 the opening is half as wide, so it lets in a quarter of the light.
:::

## The f-number

Take a far scene. A patch of it that covers the small angle $\theta$ makes an image $f\theta$ wide on the sensor. Its area on the sensor grows as $f^2$. The light that the lens collects from the patch grows as the area of the entrance pupil, as $D^2$. So the irradiance on the sensor goes as $D^2/f^2$. The ratio
$$ N = \frac{f}{D} $$ {#eq:opi-f-number}
is the **f-number** of the lens. It is written as f/$N$, so f/2 means $N = 2$ and an opening half as wide as the focal length. Two lenses with the same f-number give the same irradiance on the sensor, whatever their size. A phone lens of \qty{4.25}{mm} at f/1.8 and a large lens of \qty{50}{mm} at f/1.8 put the same light on each square millimetre. A small f-number means a wide opening.

The sensor adds up the light while the shutter is open, for the exposure time $t$. The energy that it receives on each unit of area is the exposure $H$. The irradiance goes as $1/N^2$, so
$$ H \propto \frac{t}{N^2} . $$ {#eq:opi-exposure}
A photo needs about the same exposure in any light, so a darker scene needs a longer time or a smaller f-number.

Why are the numbers on the ring of a lens 1.4, 2, 2.8 and 4, and not 1, 2, 3 and 4? Each step halves the area of the opening, so it divides $D$ by $\sqrt{2}$ and multiplies $N$ by $\sqrt{2} \approx 1.4$. One such step is a stop. Photographers round the numbers, so the series runs 1, 1.4, 2, 2.8, 4, 5.6, 8, 11, 16 (@fig:opi-f-stops). The usual exposure times also halve from step to step, as 1/125, 1/250 and 1/500 of a second. One stop on the ring and one step of the time then cancel.

::: figure fig:opi-f-stops {fig=e3-04-f-stops width=1}
The openings of a lens with $f = \qty{50}{mm}$ at the full stops from f/1.4 to f/16, drawn to scale. The number under each opening is its diameter $D$. Each opening lets in half the light of the one before it, so f/16 lets in $1/128$ of the light of f/1.4.
:::

::: example ex:opi-exposure (The exposure at f/2 and f/4)
A photo of a street at dusk needs an exposure time of \qty{2.0}{ms} at f/2, which the camera shows as 1/500. Find the time for the same exposure at f/4 and at f/2.8.

*Estimate.* At f/4 the opening is half as wide and lets in a quarter of the light. So the time grows four times, to about \qty{8}{ms}.

*Solution.* By @eq:opi-exposure, $t/N^2$ stays the same, so $t = \qty{2.0}{ms} \times (4/2)^2 = \qty{8.0}{ms}$, which the camera shows as 1/125. At f/2.8, $t = \qty{2.0}{ms} \times (2.8/2)^2 = \qty{3.9}{ms}$, and the camera uses 1/250, or \qty{4.0}{ms}.

*Check.* From f/2 to f/4 is two stops, and each stop doubles the time, from \qty{2.0}{ms} to \qty{4.0}{ms} and then to \qty{8.0}{ms}.
:::

Most phones have a fixed opening near f/1.8. They control the exposure with the time and with the gain of the sensor, which multiplies the signal and its noise.

## The depth of field

A lens that is focused on the distance $s_\mathrm{o}$ makes a sharp image of that distance only. A point at another distance $s$ makes its image in front of or behind the sensor. Its cone of light then cuts the sensor in a small disc, the blur disc (@fig:opi-dof). Let $s_\mathrm{i}$ and $s'_\mathrm{i}$ be the two image distances. The cone is $D$ wide at the lens, and similar triangles give the diameter of the disc, $b = D|s_\mathrm{i} - s'_\mathrm{i}|/s'_\mathrm{i}$. For distances much larger than $f$, both image distances are close to $f$, and the thin lens equation gives $s_\mathrm{i} - s'_\mathrm{i} \approx f^2(1/s_\mathrm{o} - 1/s)$. With $D = f/N$,
$$ b = \frac{f^2}{N} \left| \frac{1}{s} - \frac{1}{s_\mathrm{o}} \right| . $$ {#eq:opi-blur}

::: figure fig:opi-dof {fig=e3-04-dof width=1}
The depth of field, not to scale. The lens is focused on the point at $s_\mathrm{o}$, whose image lies on the sensor. A nearer point makes its image behind the sensor, and a farther point in front of it. Their cones of light cut the sensor in blur discs of diameter $b$. A smaller opening narrows the cones and makes the discs smaller.
:::

A blur disc smaller than some diameter $b_\mathrm{c}$ looks like a point in the photo. This largest disc is the circle of confusion. A common rule takes the diagonal of the sensor divided by 1500. A print viewed from a distance equal to its diagonal then shows such a disc at about $2'$ at the eye. All the distances with $b \le b_\mathrm{c}$ look sharp. This range of distances is the **depth of field**, and by @eq:opi-blur it is
$$ \left| \frac{1}{s} - \frac{1}{s_\mathrm{o}} \right| \le \frac{N b_\mathrm{c}}{f^2} . $$ {#eq:opi-dof}
In dioptres, the sharp zone is a band of fixed width around $1/s_\mathrm{o}$. A larger f-number widens the band, so photographers close the iris to get more of the scene sharp.

When the far edge of the band reaches $1/s = 0$, everything out to infinity looks sharp. This happens when the lens is focused on the hyperfocal distance
$$ s_\mathrm{H} = \frac{f^2}{N b_\mathrm{c}} , $$ {#eq:opi-hyperfocal}
and the sharp zone then runs from $s_\mathrm{H}/2$ to infinity.

## The phone camera

The lens of a phone is tiny. The lab of @sec:lns-torch-lab found $f = \qty{4.25}{mm}$ and a sensor with a diagonal of \qty{7.1}{mm}, so $b_\mathrm{c} = 7.1/1500 = \qty{4.7}{\micro m}$. A large camera with a sensor of the film frame, \qty{43.3}{mm} across the diagonal, has $b_\mathrm{c} = \qty{29}{\micro m}$. A lens of \qty{26}{mm} gives it the same field of view as the phone.

::: example ex:opi-dof (A phone against a large camera)
A phone with $f = \qty{4.25}{mm}$ and a large camera with $f = \qty{26}{mm}$ both work at f/1.8 and are focused on a face \qty{2.0}{m} away. Their circles of confusion are \qty{4.7}{\micro m} and \qty{29}{\micro m}. Find the depth of field of each.

*Estimate.* The large sensor is about six times larger, and $f$ and $b_\mathrm{c}$ both grow six times. So $N b_\mathrm{c}/f^2$ is about six times smaller for the large camera, and so is its sharp zone in dioptres.

*Solution.* For the phone, $N b_\mathrm{c}/f^2 = 1.8 \times 4.7 \times 10^{-6}/(4.25 \times 10^{-3})^2 = 0.47\ \mathrm{m}^{-1}$. By @eq:opi-dof, $1/s$ runs from $0.50 - 0.47 = 0.03\ \mathrm{m}^{-1}$ to $0.97\ \mathrm{m}^{-1}$, so the sharp zone runs from \qty{1.03}{m} to about \qty{33}{m}. For the large camera, $N b_\mathrm{c}/f^2 = 1.8 \times 29 \times 10^{-6}/(26 \times 10^{-3})^2 = 0.077\ \mathrm{m}^{-1}$. Then $1/s$ runs from $0.423$ to $0.577\ \mathrm{m}^{-1}$, and the sharp zone runs from \qty{1.73}{m} to \qty{2.36}{m}.

*Check.* The ratio of the two bands is $0.47/0.077 = 6.1$, the same as the ratio of the diagonals, $43.3/7.1 = 6.1$.
:::

So a phone keeps the face and most of the room behind it sharp, while the large camera blurs the wall behind the face. The portrait mode of a phone blurs the background with a program, from a map of the distances. By @eq:opi-hyperfocal the phone has $s_\mathrm{H} = 1/0.47 = \qty{2.1}{m}$. Focused there, it shows everything from \qty{1.1}{m} to infinity sharp, so it rarely needs to focus on a landscape.

::: check chk:opi-camera
1. A lens with $f = \qty{35}{mm}$ has an entrance pupil \qty{10}{mm} wide. Find its f-number.
2. A photo needs \qty{16}{ms} at f/8. Find the time at f/4.
3. Which lets in more light, f/2 or f/16, and by how many stops?
4. A lens is focused on \qty{4.0}{m}, and $N b_\mathrm{c}/f^2 = 0.10\ \mathrm{m}^{-1}$. Find the depth of field.
:::
