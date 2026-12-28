---
title: What a camera sees
---

A ball at $0.866c$ is half as long along its motion, by the measure of @sec:tdl-length-contraction. Would a photograph of it show a flattened ball? For fifty years after 1905 most physicists thought so. In 1959 James Terrell and Roger Penrose showed that it would not [@terrell1959; @penrose1959]. The reason is the time that light takes to reach the camera.

## A photograph is not a measurement

To measure a moving rod, a frame marks both ends at the same time by its own clocks. A camera does something else. Its picture is made of the light that reaches the lens at one moment. Light from a far part of the body has a longer way to go, so it left earlier. When it left, the body was somewhere else.

So a photograph mixes the body at several times. The parts that are far from the camera appear where they were a little earlier. A measurement takes the time of flight of the light out, as @sec:pst-clocks did for every event. A photograph keeps it in.

## The cube at speed

Take a cube of side $L_0$ that moves to the right at $v = \beta c$ past a camera far to one side of its path (@fig:tdl-terrell). The camera looks across the motion. Its rays are parallel, since it is far away. One face of the cube looks at the camera; call it the near face. The face at the back of the motion is the rear face.

::: derivation der:tdl-terrell (The two faces in the photograph)
The near face lies across the line of sight, so the light from all its points has the same way to go. That light leaves at one moment. The picture of the near face is therefore the near face at one time, with its measured length. By @eq:tdl-contraction its width is $L_0/\gamma$.

At rest the rear face lies along the line of sight, and the camera sees only its edge. In motion it is different. Take a point of the rear face at the depth $y$ behind the near face. Its light must go the extra way $y$, so it leaves the time $y/c$ earlier. In that time the cube moves the distance $vy/c = \beta y$. So the point appears $\beta y$ behind the place where the rear edge of the near face appears.

The depth $y$ runs from 0 to $L_0$, since a depth across the motion does not contract. So the rear face appears as a band of width $\beta L_0$ beside the near face. The two widths in the photograph are

$$
w_\mathrm{near} = \frac{L_0}{\gamma} = L_0\sqrt{1 - \beta^2}, \qquad w_\mathrm{rear} = \beta L_0 .
$$ {#eq:tdl-terrell-widths}
:::

Now look at a cube at rest, turned by an angle $\alpha$ about its vertical axis (@fig:tdl-terrell c). Seen from the camera, its two faces show the widths $L_0\cos\alpha$ and $L_0\sin\alpha$. These match @eq:tdl-terrell-widths if

$$
\sin\alpha = \beta ,
$$ {#eq:tdl-terrell}

since then $\cos\alpha = \sqrt{1 - \beta^2}$. So the photograph of the moving cube is the photograph of a cube at rest, turned by the angle $\alpha$. It looks turned, not squashed. This is the **Terrell rotation**.

::: figure fig:tdl-terrell {fig=r1-03-terrell width=1 interactive=tdl-terrell}
A cube of side $L_0$ moves to the right at $0.8c$ past a camera far to one side of its path, so $\gamma = 5/3$. (a) From above, with the camera far away beyond the bottom of the drawing. The cube is drawn when the light leaves its near face, contracted to $0.6L_0$. Dashed, the cube $L_0/c$ earlier, when the light leaves the far edge of its rear face. The slanted line joins the points at which the light of the rear face leaves; from there it goes straight down the drawing to the camera. (b) The photograph: the rear face $0.8L_0$ wide beside the near face $0.6L_0$ wide. (c) A cube at rest, turned by $\alpha = 53.1^\circ$, shows the same two widths.
:::

::: example ex:tdl-terrell (A cube at $0.6c$)
*Problem.* A cube of side \qty{1.00}{m} passes a distant camera at $0.6c$, across the line of sight. How wide do its two faces look in the photograph, and by what angle does the cube seem turned? What would the photograph show if moving bodies did not contract?

*Solution.* At $\beta = 0.6$, $\gamma = 1.25$. By @eq:tdl-terrell-widths the near face looks $\qty{1.00}{m}/1.25 = \qty{0.80}{m}$ wide, and the rear face $0.6 \times \qty{1.00}{m} = \qty{0.60}{m}$. By @eq:tdl-terrell the cube seems turned by

$$
\alpha = \arcsin 0.6 = 36.9^\circ .
$$

Without the contraction the near face would look \qty{1.00}{m} wide, and the rear face still \qty{0.60}{m}.

*Check.* A turned cube at rest has $w_\mathrm{near}^2 + w_\mathrm{rear}^2 = L_0^2$. With the contraction, $0.80^2 + 0.60^2 = 1.00$. Without it, $1.00^2 + 0.60^2 = 1.36$. No cube at rest gives that picture: it would look stretched. So the photograph does depend on the contraction. The contraction and the time of flight of the light together make the picture of a turned cube.
:::

## Spheres stay round

Penrose found a stronger result for a sphere [@penrose1959]. At any speed, and in any direction, the outline of a moving sphere in a photograph is a circle. A camera never shows the flattened ball of @sec:tdl-length-contraction. The pattern on the surface of the sphere does change. A map drawn on it appears turned, as the cube did.

The rotation is exact only for a body that looks small, so that the rays to the camera are parallel. A wide view adds other changes. Bodies that come toward the camera look stretched, and bodies that go away look shortened, because the light from their front and their back leaves at different times. None of this changes the length that a frame measures. That length comes from marks made at one time, by clocks set by Einstein's rule.

::: check chk:tdl-pictures
1. Why does the light that reaches a camera together from the near face of a cube leave the cube at one moment?
2. A cube passes a distant camera at $0.8c$. How wide does its rear face look, for the side $L_0 = \qty{2.0}{m}$?
3. At what speed would a passing cube look turned by $30^\circ$?
:::
