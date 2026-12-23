/* Q1, chapter 1, fig:cri-collapse. The classical hydrogen atom radiates by the Larmor formula and its orbit shrinks
   as r = a_0 (1 - t/t_c)^(1/3), with t_c = a_0^3/(4 r_e^2 c) = 15.56 ps, eq:cri-collapse. The orbit frequency
   grows as r^(-3/2), so f = f_0 (1 - t/t_c)^(-1/2), and the light it sends out has this frequency. The number of
   turns made by the time t is (omega_0 t_c/pi) (1 - sqrt(1 - t/t_c)), about 205 000 in all. Left: the path, drawn
   with 12 turns as in figs/Q1/q1-01-collapse.py, the part already travelled in the accent colour. Right: r/a_0
   against t, with the point at the chosen time. The constants are those of figs/Q1/_q1_01.py. */
phbFigure("classical-collapse", (function () {
  var C = 299792458, E = 1.602176634e-19, ME = 9.1093837139e-31, A0 = 5.29177210544e-11, EPS0 = 8.8541878188e-12;
  var RE = E * E / (4 * Math.PI * EPS0 * ME * C * C), TC = A0 * A0 * A0 / (4 * RE * RE * C) * 1e12;   // ps
  var W0 = Math.sqrt(E * E / (4 * Math.PI * EPS0 * ME * A0 * A0 * A0)), F0 = W0 / (2 * Math.PI) / 1e15;
  var NT = W0 * TC * 1e-12 / Math.PI, TURNS = 12;
  var W = 400, H = 220, CX = 100, CY = 118, RA = 80;
  var PX0 = 238, PX1 = 384, PT = 34, PB = 182;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function a0() { return it("a") + '<tspan class="sub" dy="3">0</tspan>'; }
  function xt(t) { return PX0 + (PX1 - PX0) * t / 16; }
  function yr(r) { return PB - (PB - PT) * r / 1.1; }
  // a point of the drawn path at u = 1 - sqrt(1 - t/t_c), which grows in proportion to the angle
  function spiral(u) {
    var r = Math.cbrt((1 - u) * (1 - u)), a = 2 * Math.PI * TURNS * u;
    return [CX + RA * r * Math.cos(a), CY - RA * r * Math.sin(a)];
  }
  function poly(c, u0, u1) {
    var pts = [], k, n = Math.max(2, Math.ceil((u1 - u0) * 1200));
    for (k = 0; k <= n; k++) {
      var p = spiral(u0 + (u1 - u0) * k / n);
      pts.push(f(p[0]) + "," + f(p[1]));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.t / TC, q = Math.max(0, 1 - s), fr = F0 / Math.sqrt(q);
      return { r: Math.cbrt(q), f: fr, lam: C / (fr * 1e15) * 1e9, n: NT * (1 - Math.sqrt(q)),
        say: s < 0.5 ? "slow" : (s < 0.95 ? "fast" : "end") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var u = 1 - Math.sqrt(Math.max(0, 1 - v.t / TC)), k;
      // left: the circle of a_0, the path still to come (grey) and the path travelled (accent)
      out.push('<circle class="ref" cx="' + CX + '" cy="' + CY + '" r="' + RA + '" fill="none"/>');
      out.push(tx("lab", CX + RA * 0.72 + 4, CY - RA * 0.72 - 4, a0(), "start"));   // beside the circle, upper right
      out.push(poly("muted", u, 0.9995));
      if (u > 0) out.push(poly("path", 0, u));
      out.push('<circle class="dot" cx="' + CX + '" cy="' + CY + '" r="2.5"/>');
      var p = spiral(u);
      out.push('<circle class="dot-a" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="4"/>');
      out.push(tx("num", CX, 22, vi ? "quỹ đạo, 12 vòng" : "path, 12 of the turns"));
      // right: r/a_0 against t
      out.push(ln("axis", PX0, PB, PX1, PB), ln("axis", PX0, PB, PX0, PT));
      for (k = 0; k <= 16; k += 4) {
        out.push(ln("tick", xt(k), PB, xt(k), PB + 3), tx("num", xt(k), PB + 14, String(k)));
      }
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", PX0 - 3, yr(y), PX0, yr(y)));
        out.push(tx("num", PX0 - 5, yr(y) + 3.5, t.num(y, y % 1 ? 1 : 0), "end"));
      });
      out.push(tx("lab", PX1 - 30, PB + 30, it("t") + " (ps)", "start"));
      out.push(tx("lab", PX0, PT - 12, it("r") + "/" + a0(), "start"));
      out.push(ln("ref", xt(TC), PB, xt(TC), yr(0.75)), tx("num", xt(TC) - 3, yr(0.82), t.num(TC, 1) + " ps", "end"));
      var all = [], done = [];
      for (k = 0; k <= 400; k++) {
        var tk = TC * k / 400, pt = f(xt(tk)) + "," + f(yr(Math.cbrt(1 - k / 400)));
        all.push(pt);
        if (tk <= v.t) done.push(pt);
      }
      done.push(f(xt(v.t)) + "," + f(yr(m.r)));
      out.push('<polyline class="muted" points="' + all.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + done.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(xt(v.t)) + '" cy="' + f(yr(m.r)) + '" r="3.5"/>');
      return out.join("");
    },
  };
})());
