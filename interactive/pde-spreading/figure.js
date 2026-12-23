/* F4, chapter 6, fig:pde-profiles. A hot spot spreads along a thin copper rod. D = 1.16e-4 m^2/s; at t = 0 the
   temperature above the rest of the rod is a Gaussian bump 40 K high with the width sigma0 = 2.0 mm. The reader sets
   the time t from 0 to 1 s. The bump stays a Gaussian with sigma^2 = sigma0^2 + 2 D t = 4 + 232 t mm^2 and the peak
   40 K * sigma0 / sigma, so the area 40 K * sigma0 * sqrt(2 pi) = 200.5 K mm stays.
   (a) T in K against x in mm, x from -40 to 40 and T from 0 to 42: the start (dashed) and the bump at t (accent).
   (b) sigma^2 in mm^2 against t in s, 0 to 1 s and 0 to 240 mm^2: the line 4 + 232 t and a dot at t.
   Computed from a formula, not simulated. At the start, t = 0.2 s, the figure is the still picture
   figs/F4/f4-06-profiles.py: sigma = 7.10 mm and the peak 11.3 K. */
phbFigure("pde-spreading", (function () {
  var W = 400, H = 240;
  var D = 1.16e-4, S0 = 2.0, H0 = 40, TMAX = 1;
  var AX0 = 40, AX1 = 236, AT = 30, AB = 200, XM = 40, YM = 42;     // (a)
  var BX0 = 290, BX1 = 388, BT = 30, BB = 200, QM = 240;            // (b)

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
  function sq(t) { return S0 * S0 + 2 * D * t * 1e6; }               // sigma^2 in mm^2, t in s
  function PX(x) { return AX0 + (AX1 - AX0) * (x + XM) / (2 * XM); }
  function PY(y) { return AB - (AB - AT) * y / YM; }
  function QX(t) { return BX0 + (BX1 - BX0) * t / TMAX; }
  function QY(q) { return BB - (BB - BT) * q / QM; }
  function bump(s) {
    var n = 400, pts = [], k, x, h = H0 * S0 / s;
    for (k = 0; k <= n; k++) {
      x = -XM + 2 * XM * k / n;
      pts.push(f(PX(x)) + "," + f(PY(h * Math.exp(-x * x / (2 * s * s)))));
    }
    return pts.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = clamp(v.t), s = Math.sqrt(sq(t)), p = H0 * S0 / s;
      return { sigma: s, peak: p, area: p * s * Math.sqrt(2 * Math.PI), say: t > 0 ? "spread" : "start" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var t = clamp(v.t);
      // (a) the profiles
      for (k = 10; k <= 40; k += 10) {
        out.push(ln("grid", AX0, PY(k), AX1, PY(k)), tx("num", AX0 - 4, PY(k) + 3.5, String(k), "end"));
      }
      out.push(tx("num", AX0 - 4, PY(0) + 3.5, "0", "end"));
      out.push(ln("axis", AX0, AB, AX1, AB), ln("axis", AX0, AB, AX0, AT));
      [-40, -20, 0, 20, 40].forEach(function (x) {
        out.push(ln("tick", PX(x), AB, PX(x), AB - 4), tx("num", PX(x), AB + 13, minus(String(x))));
      });
      out.push(tx("lab", AX1, AB + 27, it("x") + " (mm)", "end"), tx("lab", AX0 + 6, AT - 6, it("T") + " (K)", "start"));
      out.push('<polyline class="ref" points="' + bump(S0) + '"/>');
      out.push('<polyline class="path" points="' + bump(m.sigma) + '"/>');
      // (b) the width squared
      [100, 200].forEach(function (q) {
        out.push(ln("grid", QX(0), QY(q), QX(TMAX), QY(q)), tx("num", QX(0) - 4, QY(q) + 3.5, String(q), "end"));
      });
      out.push(tx("num", QX(0) - 4, QY(0) + 3.5, "0", "end"));
      out.push(ln("axis", QX(0), BB, QX(TMAX), BB), ln("axis", QX(0), BB, QX(0), BT));
      [0, 0.5, 1].forEach(function (x) {
        out.push(ln("tick", QX(x), BB, QX(x), BB - 4), tx("num", QX(x), BB + 13, tr.num(x, x === 0.5 ? 1 : 0)));
      });
      out.push(tx("lab", QX(TMAX), BB + 27, it("t") + " (s)", "end"));
      out.push(tx("lab", QX(0) + 6, BT - 6, it("σ") + '<tspan class="sup" dy="-4">2</tspan><tspan dx="3" dy="4">(mm²)</tspan>', "start"));
      out.push(ln("line", QX(0), QY(sq(0)), QX(TMAX), QY(sq(TMAX))));
      out.push('<circle class="dot-a" cx="' + f(QX(t)) + '" cy="' + f(QY(m.sigma * m.sigma)) + '" r="3.5"/>');
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", AX1, 14, it("t") + " = " + tr.num(t, 2) + " s", "end"));
      return out.join("");
    },
  };
})());
