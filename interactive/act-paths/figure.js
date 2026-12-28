/* M3, chapter 3, fig:act-bend. The throw of ex:act-throw: a ball of 0.15 kg from one hand to another 4.0 m away in
   T = 1.0 s, with the height z(t) = (g/2) t (T - t). The reader bends it by eps sin(n pi t/T), n = 1, 2 or 3, and
   the figure gives the rise of the action, n^2 pi^2 m eps^2/(4T) (eq:act-sine-bend for n = 1; the potential term
   is linear in z and its first-order change is all that the bend gives it), and the action of the bent path, from
   S_true = m vx^2 T/2 - m g^2 T^3/24 of eq:act-throw. Left, the true path (dashed) and the bent one; right, the
   rise against eps for this n, with the dot at the reader's eps. */
phbFigure("act-paths", (function () {
  var G = 9.81, M = 0.15, T = 1.0, VX = 4.0;
  var S_TRUE = 0.5 * M * VX * VX * T - M * G * G * T * T * T / 24;
  var W = 360, H = 200, YT = 22, YB = 160;
  var AX0 = 34, AX1 = 168, ZMIN = -0.5, ZMAX = 2.0;
  var BX0 = 214, BX1 = 348, EMAX = 0.6, RMAX = 1.25;
  function AX(t) { return AX0 + (AX1 - AX0) * t / T; }
  function AY(z) { return YB - (YB - YT) * (z - ZMIN) / (ZMAX - ZMIN); }
  function BX(e) { return BX0 + (BX1 - BX0) * (e + EMAX) / (2 * EMAX); }
  function BY(r) { return YB - (YB - YT) * r / RMAX; }
  function rise(n, e) { return n * n * Math.PI * Math.PI * M * e * e / (4 * T); }
  function zTrue(t) { return 0.5 * G * t * (T - t); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  var DS = "Δ" + it("S");

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dS = rise(v.n, v.eps);
      return { dS: dS, S: S_TRUE + dS, say: Math.abs(v.eps) < 1e-9 ? "true-path" : "bent" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s;
      // left: the height against time, grid, ticks and titles
      for (k = 0; k <= 2; k++) {
        out.push(ln(k === 0 ? "ref" : "grid", AX0, AY(k), AX1, AY(k)));
        out.push(tx("num", AX0 - 4, AY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 2; k++) {
        s = k / 2;
        out.push(ln("tick", AX(s), YB, AX(s), YB + 4));
        out.push(tx("num", AX(s), YB + 14, t.num(s, k === 1 ? 1 : 0)));
      }
      out.push(ln("axis", AX0, YB, AX1, YB), ln("axis", AX0, YB, AX0, YT - 8));
      out.push(tx("num", AX0 + 4, YT - 8, it("z") + " (m)", "start"));
      out.push(tx("num", AX1, YB + 27, it("t") + " (s)", "end"));
      var p0 = [], p1 = [];
      for (k = 0; k <= 100; k++) {
        s = k / 100;
        p0.push(f(AX(s)) + "," + f(AY(zTrue(s))));
        p1.push(f(AX(s)) + "," + f(AY(zTrue(s) + v.eps * Math.sin(v.n * Math.PI * s / T))));
      }
      out.push('<polyline class="alt" points="' + p0.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + p1.join(" ") + '"/>');
      out.push(circ("dot", AX(0), AY(0), 2.2), circ("dot", AX(T), AY(0), 2.2));
      out.push(tx("num", AX1, YT - 8, it("n") + " = " + t.num(v.n, 0), "end"));
      // right: the rise of the action against eps for this n
      for (k = 0; k <= 2; k++) {
        s = k / 2;
        out.push(ln(k === 0 ? "ref" : "grid", BX0, BY(s), BX1, BY(s)));
        out.push(tx("num", BX0 - 4, BY(s) + 3.5, t.num(s, k === 1 ? 1 : 0), "end"));
      }
      for (k = -1; k <= 1; k++) {
        s = k / 2;
        out.push(ln("tick", BX(s), YB, BX(s), YB + 4));
        out.push(tx("num", BX(s), YB + 14, t.num(s, k === 0 ? 0 : 1)));
      }
      out.push(ln("axis", BX0, YB, BX1, YB), ln("axis", BX0, YB, BX0, YT - 8));
      out.push(tx("num", BX0 + 4, YT - 8, DS + " (J s)", "start"));
      out.push(tx("num", BX1, YB + 27, it("ε") + " (m)", "end"));
      var p2 = [];
      for (k = -60; k <= 60; k++) {
        s = k / 100;
        if (rise(v.n, s) <= RMAX) p2.push(f(BX(s)) + "," + f(BY(rise(v.n, s))));
      }
      out.push('<polyline class="path" points="' + p2.join(" ") + '"/>');
      out.push(circ("dot-a", BX(v.eps), BY(Math.min(m.dS, RMAX)), 3.6));
      return out.join("");
    },
  };
})());
