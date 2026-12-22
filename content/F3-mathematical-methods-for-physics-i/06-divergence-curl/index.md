---
title: Divergence and curl
---

Open the tap over a sink with the plug out, and watch the surface of the water (@fig:dvc-opening). Where the jet lands, the water spreads out in all directions. Near the drain, it turns round the hole as it runs in. Drop a pinch of pepper on the water, and the grains show both motions: they move away from the jet, and they circle the drain as they fall in.

::: figure fig:dvc-opening {fig=f3-06-opening width=1}
The flow on the surface of the water in a sink, seen from above. The jet of the tap lands at the left, and the water drains through the hole at the right. Arrows show the flow, and a small paddle wheel floats in each region.
:::

The flow on the surface has two special places. At the jet, water arrives from above and spreads out over the surface: for a map of the surface, the jet is a source. At the drain, water leaves the surface downward: the drain is a sink. And near the drain the water turns. Away from these places, water flows along the surface, and none is made or lost. Two questions about the map of the flow pick out these places. At a point, does more water flow out of a small region round the point than flows in? And does the water at the point turn, so that a small paddle wheel would spin there?

This chapter turns the two questions into two derivatives of a vector field. The divergence, $\nabla \cdot \mathbf{v}$, is the flow out of a small box per unit volume: it is the strength of the sources at a point. The curl, $\nabla \times \mathbf{v}$, is the circulation round a small loop per unit area: it measures the turning at a point, and a small paddle wheel spins at half its size. Both come from partial derivatives of the components of the field, as the gradient of Chapter 5 does.

The same two derivatives describe the fields of physics. The gravity of a planet has a divergence where there is mass and nowhere else, and it has no curl. The magnetic field of a wire has a curl only inside the wire, where the current flows. The magnetic field of a magnet has no divergence anywhere: no magnetic charge is the source of a field line. Chapter 8 turns these statements into the laws of the fields. Here you learn to compute the two derivatives, to read them, and to estimate them from a grid of measured values: a map of the currents of the ocean, where the eddies show as curl, and a map of the field of a magnet, which you measure with a phone.

Math 3.0 gives the proofs. The divergence and the curl are in math3:N2, Chapter 15, the scalar curl in the plane with Green's theorem in Chapter 13, and the symmetry of the second derivatives, which the two identities of @sec:dvc-identities rest on, in Chapter 6. Here each derivative starts from a flow that you can picture and ends with a number that you can check.

## Goals

After this chapter you can:

- compute the divergence of a field and read it as the strength of a source per unit volume;
- compute the curl of a field and read it as the turning per unit area, with a paddle wheel as the test;
- use the divergence and the curl of the fields of fluids, of gravity and of magnets, and say which is zero and why;
- use the two identities, curl grad $= 0$ and div curl $= 0$, to test whether a force can come from a potential;
- estimate the divergence and the curl of a measured field from a grid of values by finite differences, and say how the step changes the estimate;
- map the field of a magnet with a phone, and show that its divergence and its curl are near zero away from the magnet.

## Are you ready?

This chapter uses the partial derivatives and the vector fields of Chapter 5, the cross product of Chapter 1, and the angular velocity of a turning body from school physics (S15). Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:dvc-ready
1. Find $\partial f/\partial x$ and $\partial f/\partial y$ for $f = x^2 y + 3y$. (@sec:grd-scalar-fields)
2. Draw the arrows of the field $\mathbf{v} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ at the four points $(1, 0)$, $(0, 1)$, $(-1, 0)$ and $(0, -1)$. Which way does the flow go round the origin? (@sec:grd-vector-fields)
3. Find $\hat{\mathbf{x}} \times \hat{\mathbf{y}}$ and $\hat{\mathbf{z}} \times \hat{\mathbf{x}}$. (@sec:vec-cross-product)
4. A turntable turns at \qty{3.5}{rad/s}. Find the speed of a point \qty{0.10}{m} from its axis. (S15, rotation)
5. Water flows through a pipe at \qty{0.20}{L/s}. How much water passes in a minute? If the pipe has a cross-section of \qty{2.0}{cm^2}, what is the mean speed of the water? (school physics)
:::

## Predict

::: figure fig:dvc-predict {fig=f3-06-predict width=1}
Three flows in a plane, each drawn with its arrows. (a) The flow is upward everywhere, faster to the right. (b) The flow goes round the centre, slower farther out. (c) The flow goes round the centre, faster farther out. A small paddle wheel sits at the point P in each.
:::

Before you read on, write down your answers to these questions about @fig:dvc-predict. In which of the three flows does the paddle wheel at P spin, and which way? In (a) every line of the flow is straight. In (b) every line is a circle. Does a curved flow always turn a wheel, and does a straight flow never turn one? @sec:dvc-examples gives the answers, and @exr:dvc-predict-check asks you to compute them.
