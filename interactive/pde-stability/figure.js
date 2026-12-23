/* F4, chapter 6, fig:pde-stability. The explicit method for the diffusion equation on a spike. A grid of 41 points,
   the middle one 40 K and the rest 0, the two ends held at 0, and 50 steps of u_i + r (u_{i+1} - 2 u_i + u_{i-1}).
   The reader sets r = D dt/h^2 from 0.05 to 0.6. The zigzag mode is multiplied by g = 1 - 4r at each step, so the run
   stays smooth for r <= 1/2 and blows up above.
   (a) The 41 values after 50 steps against the point i, -20 to 20. For r <= 1/2 no value is negative: the axis runs
   from 0 to 3 K (or to 8 K when the largest value is above 3 K, for small r) and the Gaussian
   40 K/sqrt(2 pi 100 r) exp(-i^2/(200 r)) of the true equation is drawn (line). Above 1/2 the axis runs from -M to M
   in units of a power of ten, and a thin line joins the dots.
   (b) |g| = |1 - 4r| against r from 0 to 0.7, the level 1 and r = 1/2 (dotted), and a dot at r.
   The 50 steps are computed live, the same as figs/F4/_f4_06.py explicit(). At the start, r = 0.45, the figure is panel
   (a) and (c) of the still picture figs/F4/f4-06-stability.py: the grid peak 2.3677 K against 2.3788 K. */
phbFigure("pde-stability", (function () {
  var W = 400, H = 240;
  var J = 41, H0 = 40, STEPS = 50, RMIN = 0.05, RMAX = 0.6;
  var AX0 = 46, AX1 = 236, AT = 30, AB = 196;                        // (a)
  var BX0 = 290, BX1 = 388, BT = 30, BB = 196, GMAX = 2, RM = 0.7;    // (b)

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(r) { return Math.max(RMIN, Math.min(RMAX, r)); }
  function run(r) {
    var u = [], v, k, i;
    for (i = 0; i < J; i++) { u.push(i === (J - 1) / 2 ? H0 : 0); }
    for (k = 0; k < STEPS; k++) {
      v = u.slice();
      for (i = 1; i < J - 1; i++) { v[i] = u[i] + r * (u[i + 1] - 2 * u[i] + u[i - 1]); }
      u = v;
    }
    return u;
  }
  function big(u) { return u.reduce(function (a, x) { return Math.max(a, Math.abs(x)); }, 0); }
  function PX(i) { return AX0 + (AX1 - AX0) * (i + 20) / 40; }
  function QX(r) { return BX0 + (BX1 - BX0) * r / RM; }
  function QY(g) { return BB - (BB - BT) * g / GMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = clamp(v.r), u = run(r);
      return { g: 1 - 4 * r, umax: big(u), say: r < 0.5 - 1e-9 ? "stable" : (r > 0.5 + 1e-9 ? "unstable" : "edge") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var r = clamp(v.r), u = run(r), pos = r <= 0.5 + 1e-9, e = 0, s = 1, M = m.umax <= 3 ? 3 : 8, lo = 0, k, i;
      var pts = [];
      if (!pos) {
        e = Math.floor(Math.log(m.umax) / Math.LN10 + 1e-12);
        s = Math.pow(10, e);
        M = Math.ceil(m.umax / s - 1e-9);
        lo = -M;
      }
      function PY(y) { return AB - (AB - AT) * (y / s - lo) / (M - lo); }
      // (a) the grid values after 50 steps
      var ticks = pos ? (M === 3 ? [0, 1, 2, 3] : [0, 2, 4, 6, 8]) : [-M, 0, M];
      ticks.forEach(function (t) {
        if (t !== lo) { out.push(ln("grid", AX0, PY(t * s), AX1, PY(t * s))); }
        out.push(tx("num", AX0 - 4, PY(t * s) + 3.5, minus(String(t)), "end"));
      });
      out.push(ln("axis", AX0, AB, AX1, AB), ln("axis", AX0, AB, AX0, AT));
      [-20, -10, 0, 10, 20].forEach(function (x) {
        out.push(ln("tick", PX(x), AB, PX(x), AB - 4), tx("num", PX(x), AB + 13, minus(String(x))));
      });
      out.push(tx("lab", AX1, AB + 27, it("i"), "end"));
      out.push(tx("lab", AX0 + 6, AT - 6, it("u") + (e > 0 ? " (10<tspan class=\"sup\" dy=\"-4\">" + e +
        '</tspan><tspan dx="3" dy="4">K)</tspan>' : " (K)"), "start"));
      if (pos) {
        for (k = 0; k <= 200; k++) {
          var x = -20 + 40 * k / 200, q = 100 * r;
          pts.push(f(PX(x)) + "," + f(PY(H0 / Math.sqrt(2 * Math.PI * q) * Math.exp(-x * x / (2 * q)))));
        }
        out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      } else {
        for (i = 0; i < J; i++) { pts.push(f(PX(i - 20)) + "," + f(PY(u[i]))); }
        out.push('<polyline class="ref" points="' + pts.join(" ") + '"/>');
      }
      for (i = 0; i < J; i++) {
        out.push('<circle class="dot-a" cx="' + f(PX(i - 20)) + '" cy="' + f(PY(u[i])) + '" r="2.2"/>');
      }
      // (b) the zigzag factor
      [1, 2].forEach(function (g) {
        out.push(tx("num", BX0 - 4, QY(g) + 3.5, String(g), "end"));
      });
      out.push(tx("num", BX0 - 4, QY(0) + 3.5, "0", "end"));
      out.push(ln("axis", BX0, BB, BX1, BB), ln("axis", BX0, BB, BX0, BT));
      [0, 0.25, 0.5].forEach(function (x) {
        out.push(ln("tick", QX(x), BB, QX(x), BB - 4), tx("num", QX(x), BB + 13, tr.num(x, x === 0 ? 0 : (x === 0.5 ? 1 : 2))));
      });
      out.push(tx("lab", BX1, BB + 27, it("r"), "end"), tx("lab", BX0 + 6, BT - 6, "|" + it("g") + "|", "start"));
      out.push(ln("ref", BX0, QY(1), BX1, QY(1)), ln("ref", QX(0.5), BB, QX(0.5), BT));
      out.push('<polyline class="path" points="' + [0, 0.25, RM].map(function (x) {
        return f(QX(x)) + "," + f(QY(Math.abs(1 - 4 * x)));
      }).join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(QX(r)) + '" cy="' + f(QY(Math.abs(m.g))) + '" r="3.5"/>');
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", AX1, 14, it("r") + " = " + tr.num(r, 2), "end"));
      return out.join("");
    },
  };
})());
