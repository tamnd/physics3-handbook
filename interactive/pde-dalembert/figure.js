/* F4, chapter 6, fig:pde-dalembert. A bump on the guitar string of ex:pde-guitar splits in two. The string is
   64.8 cm long with its middle at x = 0, and waves run on it at c = 427.20 m/s. At t = 0 a Gaussian bump 2.0 mm high
   with sigma = 1.5 cm is held still at the middle and let go, so by d'Alembert u = [u0(x - ct) + u0(x + ct)] / 2.
   The reader sets t from 0 to 0.6 ms; up to then the halves stay clear of the fixed ends at +-32.4 cm.
   (a) u in mm against x in cm: the start (dashed) and the string at t (accent).
   (b) The plane of x (cm) and t (ms): the lines x = +-ct, the level of t (dashed) and the two peaks as dots.
   Readouts: the run ct of each half, the gap 2ct between the peaks, and u at the middle, 2 exp(-(ct)^2 / (2 sigma^2)).
   Computed from a formula, not simulated. At the start, t = 0.3 ms, the figure is the still picture
   figs/F4/f4-06-dalembert.py: each half has run 12.8 cm. */
phbFigure("pde-dalembert", (function () {
  var W = 400, H = 240;
  var C = 2 * 0.648 * 329.63, H0 = 2.0, S = 1.5, XE = 32.4, TMAX = 0.6;     // C in m/s, lengths in cm, t in ms
  var AX0 = 40, AX1 = 236, AT = 30, AB = 200, YM = 2.3;                    // (a)
  var BX0 = 282, BX1 = 388, BT = 30, BB = 200;                             // (b)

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
  function clamp(t) { return Math.max(0, Math.min(TMAX, t)); }
  function run(t) { return C * t * 0.1; }                                  // ct in cm for t in ms
  function g(x) { return H0 * Math.exp(-x * x / (2 * S * S)); }
  function PX(x) { return AX0 + (AX1 - AX0) * (x + XE) / (2 * XE); }
  function PY(y) { return AB - (AB - AT) * y / YM; }
  function QX(x) { return BX0 + (BX1 - BX0) * (x + XE) / (2 * XE); }
  function QY(t) { return BB - (BB - BT) * t / TMAX; }
  function shape(d) {
    var n = 520, pts = [], k, x;
    for (k = 0; k <= n; k++) {
      x = -XE + 2 * XE * k / n;
      pts.push(f(PX(x)) + "," + f(PY(0.5 * (g(x - d) + g(x + d)))));
    }
    return pts.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = clamp(v.t), d = run(t);
      return { run: d, gap: 2 * d, mid: g(d), say: t <= 0 ? "start" : (d < 2 * S ? "overlap" : "apart") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var t = clamp(v.t), d = m.run;
      // (a) the string
      [1, 2].forEach(function (y) {
        out.push(ln("grid", AX0, PY(y), AX1, PY(y)), tx("num", AX0 - 4, PY(y) + 3.5, String(y), "end"));
      });
      out.push(tx("num", AX0 - 4, PY(0) + 3.5, "0", "end"));
      out.push(ln("axis", AX0, AB, AX1, AB), ln("axis", AX0, AB, AX0, AT));
      out.push(ln("line", PX(XE), AB, PX(XE), PY(0.6)));
      [-30, -15, 0, 15, 30].forEach(function (x) {
        out.push(ln("tick", PX(x), AB, PX(x), AB - 4), tx("num", PX(x), AB + 13, minus(String(x))));
      });
      out.push(tx("lab", AX1, AB + 27, it("x") + " (cm)", "end"), tx("lab", AX0 + 6, AT - 6, it("u") + " (mm)", "start"));
      out.push('<polyline class="ref" points="' + shape(0) + '"/>');
      out.push('<polyline class="path" points="' + shape(d) + '"/>');
      // (b) the paths of the peaks
      [0.3, 0.6].forEach(function (y) {
        out.push(ln("tick", QX(-XE), QY(y), QX(-XE) + 4, QY(y)), tx("num", QX(-XE) - 4, QY(y) + 3.5, tr.num(y, 1), "end"));
      });
      out.push(tx("num", QX(-XE) - 4, QY(0) + 3.5, "0", "end"));
      out.push(ln("axis", QX(-XE), BB, QX(XE), BB), ln("axis", QX(-XE), BB, QX(-XE), BT));
      [-30, 0, 30].forEach(function (x) {
        out.push(ln("tick", QX(x), BB, QX(x), BB - 4), tx("num", QX(x), BB + 13, minus(String(x))));
      });
      out.push(tx("lab", QX(XE), BB + 27, it("x") + " (cm)", "end"), tx("lab", QX(-XE) + 6, BT - 6, it("t") + " (ms)", "start"));
      out.push(ln("line", QX(0), QY(0), QX(run(TMAX)), QY(TMAX)), ln("line", QX(0), QY(0), QX(-run(TMAX)), QY(TMAX)));
      out.push(ln("ref", QX(-XE), QY(t), QX(XE), QY(t)));
      [-1, 1].forEach(function (s) {
        out.push('<circle class="dot-a" cx="' + f(QX(s * d)) + '" cy="' + f(QY(t)) + '" r="3.5"/>');
      });
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", AX1, 14, it("t") + " = " + tr.num(t, 2) + " ms", "end"));
      return out.join("");
    },
  };
})());
