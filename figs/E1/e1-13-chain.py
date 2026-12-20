"""E1, Chapter 13, fig:emw-chain. From the two curl equations to the wave equation for E (der:emw-wave-3d).

Four boxes in a row of steps: Faraday's law; its curl; the identity for the curl of a curl with div E = 0; the
wave equation. The Ampère-Maxwell law enters from below at the second step. Each arrow carries the name of its step.
"""

from phb.figlib import FULL, figure, style

ALT = ("A diagram of boxes joined by arrows. The first box holds Faraday's law, curl E equals minus the time "
       "derivative of B. An arrow marked take the curl leads to the second box, curl of curl E equals minus the time "
       "derivative of curl B. A box below, the Ampère-Maxwell law, curl B equals mu 0 epsilon 0 times the time "
       "derivative of E, sends an arrow up into this step. An arrow marked identity and div E equals 0 leads to the "
       "third box, minus the Laplacian of E equals minus mu 0 epsilon 0 times the second time derivative of E. The "
       "last box holds the wave equation for E, with c equal to 1 over the square root of mu 0 epsilon 0.")

BOXES = [  # (centre x, centre y, width, text)
    (0.0, 1.2, 2.3, "\\nabla\\times\\mathbf{E} = -\\dfrac{\\partial\\mathbf{B}}{\\partial t}"),
    (3.3, 1.2, 3.3, "\\nabla\\times(\\nabla\\times\\mathbf{E}) = -\\dfrac{\\partial}{\\partial t}"
                    "(\\nabla\\times\\mathbf{B})"),
    (3.3, -0.3, 2.9, "\\nabla\\times\\mathbf{B} = \\mu_0\\varepsilon_0\\dfrac{\\partial\\mathbf{E}}{\\partial t}"),
    (7.0, 1.2, 3.0, "-\\nabla^2\\mathbf{E} = -\\mu_0\\varepsilon_0\\dfrac{\\partial^2\\mathbf{E}}{\\partial t^2}"),
    (7.0, -0.3, 3.0, "\\nabla^2\\mathbf{E} = \\dfrac{1}{c^2}\\dfrac{\\partial^2\\mathbf{E}}{\\partial t^2}"),
]
H = 0.75


def box(c, x, y, w, t, strong=False):
    c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.12, color="accent" if strong else "ink",
                   width=style.CURVE if strong else style.VECTOR)
    c.label((x, y), t, pos="center", box=(w * 0.9 * 2.54 * 0.5, 0.9))


@figure("e1-13-chain", size=(FULL, 2.0), alt=ALT)
def chain(c):
    for k, (x, y, w, t) in enumerate(BOXES):
        box(c, x, y, w, t, strong=(k == 4))
    c.arrow((1.15, 1.2), (1.65, 1.2), color="ink", width=style.VECTOR)
    c.text((1.4, 1.2 + H / 2 + 0.05), "curl", pos="above", size="small")
    c.arrow((3.3, -0.3 + H / 2), (3.3, 1.2 - H / 2), color="ink", width=style.VECTOR)
    c.arrow((4.95, 1.2), (5.5, 1.2), color="ink", width=style.VECTOR)
    c.label((5.22, 1.2 + H / 2 + 0.05), "\\nabla\\cdot\\mathbf{E} = 0", pos="above", size="small")
    c.arrow((7.0, 1.2 - H / 2), (7.0, -0.3 + H / 2), color="ink", width=style.VECTOR)
    c.label((7.0 + 0.1, 0.45), "c^2 = 1/(\\mu_0\\varepsilon_0)", pos="right", size="small")
    c.text((0.0, 1.2 - H / 2 - 0.05), "Faraday", pos="below", size="small", color="mutedtext")
    c.text((3.3 - 1.45, -0.3 - H / 2 - 0.05), "Ampère-Maxwell", pos="below right", size="small", color="mutedtext")
