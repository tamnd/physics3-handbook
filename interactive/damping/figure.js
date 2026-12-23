/* F4, chapter 5, fig:lpl-damping. The step response of a series RLC circuit and its two poles as the resistance
   changes. L = 100 mH, C = 1.0 uF and a step of V0 = 5 V at t = 0, with the capacitor at 0 V and no current at
   the start. The reader sets R. With alpha = R/(2L) and omega0 = 1/sqrt(LC) = 3162.28/s, the poles are
   -alpha +- sqrt(alpha^2 - omega0^2); the critical resistance is Rc = 2 sqrt(L/C) = 632.46 ohm.
   (a) The s plane in 1/ms (1000/s), Re s from -8 to 1 and Im s from -4.5 to 4.5, with the circle of radius omega0
   dashed and the poles as accent crosses. Below Rc the poles move round the circle; above it they split along the
   real axis, one towards 0, and a pole left of -8/ms is marked by an arrow at the edge with its value.
   (b) v_C(t) for t from 0 to 4 ms (accent) and the level 5 V (dashed):
     under:    v = 5 [1 - e^(-alpha t)(cos wd t + (alpha/wd) sin wd t)], wd = sqrt(omega0^2 - alpha^2),
     critical: v = 5 [1 - (1 + alpha t) e^(-alpha t)],
     over:     v = 5 [1 - (p2 e^(p1 t) - p1 e^(p2 t))/(p2 - p1)], p1 and p2 the real poles.
   R = 0 gives the pure ring 5 (1 - cos omega0 t). The peak of an underdamped step is 5 (1 + e^(-alpha pi/wd)) at
   t = pi/wd. Computed from a formula, not simulated. At the start, R = 200 ohm, the figure is the still picture
   figs/F4/f4-05-damping.py: alpha = 1000/s, wd = 3000 rad/s, peak 6.7546 V at 1.0472 ms. */
phbFigure("damping", (function () {
  var W = 400, H = 240;
  var L = 0.1, C = 1e-6, V0 = 5, W0 = 1 / Math.sqrt(L * C), RC = 2 * Math.sqrt(L / C);
  var AS = 12, AX = 128, AY = 112;                           // (a): the origin and px per 1/ms
  var BX0 = 214, BX1 = 390, BT = 30, BB = 200, TMAX = 4;     // (b): t from 0 to 4 ms, v from 0 to 10 V
  var VMAX = 10.5, TOL = 1e-9;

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
  function ZX(x) { return AX + AS * x; }
  function ZY(y) { return AY - AS * y; }
  function kind(R) {
    if (R <= 0) return "none";
    var a = R / (2 * L);
    if (Math.abs(a - W0) <= TOL * W0) return "critical";
    return a < W0 ? "under" : "over";
  }
  // v_C(t) in volts, t in seconds
  function vc(t, R) {
    var a = R / (2 * L), k = kind(R), wd, q, p1, p2;
    if (k === "none") return V0 * (1 - Math.cos(W0 * t));
    if (k === "under") {
      wd = Math.sqrt(W0 * W0 - a * a);
      return V0 * (1 - Math.exp(-a * t) * (Math.cos(wd * t) + a / wd * Math.sin(wd * t)));
    }
    if (k === "critical") return V0 * (1 - (1 + a * t) * Math.exp(-a * t));
    q = Math.sqrt(a * a - W0 * W0); p1 = -a + q; p2 = -a - q;
    return V0 * (1 - (p2 * Math.exp(p1 * t) - p1 * Math.exp(p2 * t)) / (p2 - p1));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R = Math.max(0, Math.min(1500, v.R)), a = R / (2 * L), k = kind(R), wd = null, pk = null, tp = null;
      var slow = null;
      if (k === "under" || k === "none") {
        wd = Math.sqrt(W0 * W0 - a * a);
        pk = V0 * (1 + Math.exp(-a * Math.PI / wd));
        tp = Math.PI / wd * 1000;
      } else if (k === "critical") {
        slow = 1 / a * 1000;
      } else {
        slow = 1 / (a - Math.sqrt(a * a - W0 * W0)) * 1000;
      }
      return { alpha: a, wd: wd, peak: pk, tpeak: tp, slow: slow, say: k };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var R = Math.max(0, Math.min(1500, v.R)), a = R / (2 * L), kd = kind(R), vi = t.lang === "vi";
      // (a) the s plane in 1/ms
      var X0 = ZX(-8), X1 = ZX(1), YT = ZY(4.5), YB = ZY(-4.5);
      out.push(ln("axis", X0, AY, X1, AY), ln("axis", AX, YT, AX, YB));
      out.push(ln("axis", X0, YT, X0, YB), ln("axis", X0, YB, X1, YB));
      out.push('<circle class="ref" cx="' + f(AX) + '" cy="' + f(AY) + '" r="' + f(AS * W0 / 1000) + '"/>');
      [-4, -2, 2, 4].forEach(function (y) {
        out.push(ln("tick", X0, ZY(y), X0 + 4, ZY(y)), ln("tick", AX - 3, ZY(y), AX + 3, ZY(y)));
        out.push(tx("num", X0 - 4, ZY(y) + 3.5, minus(String(y)), "end"));
      });
      [-8, -6, -4, -2, 0].forEach(function (x) {
        if (x > -8 && x < 0) out.push(ln("tick", ZX(x), AY - 3, ZX(x), AY + 3));
        out.push(ln("tick", ZX(x), YB, ZX(x), YB - 4));
        if (x % 4 === 0) out.push(tx("num", ZX(x), YB + 12, minus(String(x))));
      });
      out.push(tx("lab", X1 + 3, AY + 4, "Re " + it("s"), "start"), tx("lab", AX, YT - 6, "Im " + it("s")));
      out.push(tx("lab", (X0 + X1) / 2, YB + 27, "(1/ms)"));
      var poles = [];
      if (kd === "under" || kd === "none") {
        var wd = Math.sqrt(W0 * W0 - a * a) / 1000;
        poles = [[-a / 1000, wd], [-a / 1000, -wd]];
      } else if (kd === "critical") {
        poles = [[-a / 1000, 0]];
      } else {
        var q = Math.sqrt(a * a - W0 * W0);
        poles = [[(-a + q) / 1000, 0], [(-a - q) / 1000, 0]];
      }
      poles.forEach(function (p) {
        var x, y = ZY(p[1]);
        if (p[0] >= -8) {
          x = ZX(p[0]);
          out.push(ln("path", x - 4, y - 4, x + 4, y + 4), ln("path", x - 4, y + 4, x + 4, y - 4));
        } else {                                              // off the panel: an arrow at the left edge
          x = X0 + 3;
          out.push('<polygon class="fill-a" points="' + [f(x) + "," + f(y), f(x + 7) + "," + f(y - 4),
            f(x + 7) + "," + f(y + 4)].join(" ") + '"/>');
          out.push(tx("lab a", x + 1, y - 9, minus(t.num(p[0], 1)), "start"));
        }
      });
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 36, 14, "(b)", "start"));
      // (b) v_C(t)
      function PX(x) { return BX0 + (BX1 - BX0) * x / TMAX; }
      function PY(y) { return BB - (BB - BT) * y / VMAX; }
      for (k = 2; k <= 10; k += 2) {
        if (k !== 6) out.push(ln("grid", PX(0), PY(k), PX(TMAX), PY(k)));
        out.push(tx("num", PX(0) - 4, PY(k) + 3.5, String(k), "end"));
      }
      out.push(tx("num", PX(0) - 4, PY(0) + 3.5, "0", "end"));
      out.push(ln("axis", PX(0), BB, PX(TMAX), BB), ln("axis", PX(0), BB, PX(0), BT));
      for (k = 0; k <= TMAX; k++) {
        out.push(ln("tick", PX(k), BB, PX(k), BB - 4), tx("num", PX(k), BB + 13, String(k)));
      }
      out.push(tx("lab", PX(TMAX), BB + 27, it("t") + " (ms)", "end"));
      out.push(tx("lab", PX(0) + 6, BT - 6, it("v") + '<tspan class="sub" dy="2">C</tspan>' +
        '<tspan dy="-2"> (V)</tspan>', "start"));
      out.push(ln("ref", PX(0), PY(V0), PX(TMAX), PY(V0)));
      var n = 800, pts = [];
      for (k = 0; k <= n; k++) {
        var tt = TMAX * k / n, y = vc(tt / 1000, R);
        pts.push(f(PX(tt)) + "," + f(PY(Math.max(0, Math.min(VMAX, y)))));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab a", PX(TMAX), 14, it("R") + " = " + t.num(R, 0) + " Ω", "end"));
      return out.join("");
    },
  };
})());
