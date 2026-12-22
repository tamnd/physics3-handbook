/* F4, chapter 4, fig:dlt-dipole. (a) A pair q [delta_eps(x - d/2) - delta_eps(x + d/2)] with the fixed moment
   p = qd = 1, Gaussian pulses of the width eps = 0.05, for a separation d that the reader sets (in units of a), and
   the limit -p delta_eps' (muted), whose peak is exp(-1/2)/(eps^2 sqrt(2 pi)) = 96.8. (b) The energy of the pair in
   the potential V0 sin(x/a) as a fraction of p V0/a, sin(u/2)/(u/2) with u = d/a, and a dot at the chosen d. At the
   start, d = 0.2, the pair is the second of the still picture figs/F4/f4-04-dipole.py and the dot is the pair of
   ex:dlt-dipole, at 0.998334. */
phbFigure("dipole", (function () {
  var W = 400, H = 220, N = 1001, EPS = 0.05;
  var AX0 = 40, AX1 = 190, BX0 = 244, BX1 = 392, Y0 = 186, Y1 = 22;
  var AY0 = -110, AY1 = 110, BY0 = 0.8, BY1 = 1.02;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function AX(x) { return AX0 + (AX1 - AX0) * (x + 0.5); }
  function AY(y) { return Y0 - (Y0 - Y1) * (Math.max(AY0, Math.min(AY1, y)) - AY0) / (AY1 - AY0); }
  function BX(u) { return BX0 + (BX1 - BX0) * u / 2; }
  function BY(y) { return Y0 - (Y0 - Y1) * (y - BY0) / (BY1 - BY0); }
  function pulse(x) { return Math.exp(-x * x / (2 * EPS * EPS)) / (EPS * Math.sqrt(2 * Math.PI)); }
  function frac(u) { return u === 0 ? 1 : Math.sin(u / 2) / (u / 2); }
  function pair(d) {
    var pts = [], top = 0, i, x, y;
    for (i = 0; i < N; i++) {
      x = -0.5 + i / (N - 1);
      y = (pulse(x - d / 2) - pulse(x + d / 2)) / d;
      if (y > top) top = y;
      pts.push([AX(x), AY(y)]);
    }
    return { pts: pts, top: top };
  }
  var LIM = [], FR = [], i, x;
  for (i = 0; i < N; i++) { x = -0.5 + i / (N - 1); LIM.push([AX(x), AY(x / (EPS * EPS) * pulse(x))]); }
  for (i = 0; i <= 200; i++) { x = 2 * i / 200; FR.push([BX(x), BY(frac(x))]); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = Math.max(0.05, Math.min(1, v.d));
      return { d: d, frac: frac(d), peak: pair(d).top, say: d <= 0.15 ? "close" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var p = pair(m.d);
      // panel (a): the pair and the limit -p delta_eps'
      out.push(ln("grid", AX0, AY(0), AX1, AY(0)));
      out.push(ln("axis", AX0, Y0, AX1, Y0), ln("axis", AX(0), Y0, AX(0), Y1 - 6));
      [-0.4, 0, 0.4].forEach(function (k) {
        out.push(ln("tick", AX(k), Y0, AX(k), Y0 + 4), tx("num", AX(k), Y0 + 14, t.num(k, k ? 1 : 0)));
      });
      [-100, -50, 50, 100].forEach(function (k) {
        out.push(ln("tick", AX0, AY(k), AX0 + 3, AY(k)), tx("num", AX0 - 3, AY(k) + 3, t.num(k, 0), "end"));
      });
      out.push(poly("muted", LIM), poly("path", p.pts));
      out.push(tx("lab", AX0 + 4, Y1 - 4, it("ρ"), "start"));
      out.push(tx("lab", AX(0.12), AY(96.8) + 4, "−" + it("p") + it("δ") + "′", "start"));
      out.push(tx("num", AX1, Y0 + 28, it("x"), "end"));
      // panel (b): the energy of the pair as a fraction of p V0/a
      out.push(ln("axis", BX0, Y0, BX1, Y0), ln("axis", BX0, Y0, BX0, Y1 - 6));
      [0, 1, 2].forEach(function (k) {
        out.push(ln("tick", BX(k), Y0, BX(k), Y0 + 4), tx("num", BX(k), Y0 + 14, t.num(k, 0)));
      });
      [0.8, 0.9, 1].forEach(function (k) {
        out.push(ln("tick", BX0, BY(k), BX0 + 3, BY(k)), tx("num", BX0 - 3, BY(k) + 3, t.num(k, k < 1 ? 1 : 0), "end"));
      });
      out.push(ln("ref", BX(0), BY(1), BX(2), BY(1)), poly("line", FR));
      out.push('<circle class="dot-a" cx="' + f(BX(m.d)) + '" cy="' + f(BY(m.frac)) + '" r="3.5"/>');
      out.push(tx("lab", BX0 + 4, Y1 - 4, it("U") + it("a") + "/(" + it("pV") + "₀)", "start"));
      out.push(tx("num", BX1, Y0 + 28, it("d") + "/" + it("a"), "end"));
      out.push(tx("lab a", AX1, Y1 + 10, it("d") + " = " + t.num(m.d, 2), "end"));
      return out.join("");
    },
  };
})());
