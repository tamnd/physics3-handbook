/* Q2, chapter 3, fig:tnl-barrier. A beam of electrons of the energy e (eV) meets a barrier of the height u (eV) and the
   width a (nm). Left: the potential and the density for |A|^2 = 1. Right: T against the energy, eq:tnl-barrier. Same
   numbers as figs/Q2/_q2_03.py. */
phbFigure("tnl-barrier", (function () {
  var EPS = Math.pow(1.054571817e-34, 2) / (2 * 9.1093837139e-31) / 1.602176634e-19 * 1e18;   // hbar^2/2m, eV nm^2
  var W = 420, HT = 226, X0 = 34, X1 = 236, X2 = 276, X3 = 408, Y0 = 196, XL = -1.2, XR = 1.2;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function path(fn, x0, x1, n, sx, sy) {
    for (var d = "", k = 0, x; k <= n; k++) {
      x = x0 + (x1 - x0) * k / n;
      d += (k ? "L" : "M") + f(sx(x)) + " " + f(sy(fn(x)));
    }
    return d;
  }
  // cos(qd), sin(qd)/q and q sin(qd) in the barrier; q^2 = z may be negative
  function trig(z, d) {
    var q = Math.sqrt(Math.abs(z));
    if (q * d < 1e-6) return [1, d, z * d];
    if (z > 0) return [Math.cos(q * d), Math.sin(q * d) / q, q * Math.sin(q * d)];
    return [Math.cosh(q * d), Math.sinh(q * d) / q, -q * Math.sinh(q * d)];
  }
  // the amplitudes behind (f) and back (b) for the incoming wave exp(ikx), der:tnl-barrier
  function wave(k, u, a) {
    var z = k * k - u / EPS, s = trig(z, a), y = -(k * s[1] + s[2] / k) / 2, n = s[0] * s[0] + y * y;
    var h = (s[2] / k - k * s[1]) / 2, g = [s[0] / n, -y / n];
    return { k: k, z: z, f: g, b: [-h * g[1], h * g[0]], t: 1 / n };
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var t = wave(Math.sqrt(v.e / EPS), v.u, v.a).t;
      return { t: t, r: 1 - t, n: 1 / t,
        say: v.u < 0.05 ? "none" : t > 0.99 ? "clear" : v.e > v.u ? "over" : (v.u - v.e) * v.a * v.a / EPS > 4 ? "thick" : "thin" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var w = wave(Math.sqrt(v.e / EPS), v.u, v.a), d;
      function sx(x) { return X0 + (X1 - X0) * (x - XL) / (XR - XL); }
      function su(u) { return 82 - 14 * u; }
      function sd(y) { return Y0 - 22 * y; }
      function se(e) { return X2 + (X3 - X2) * e / 4; }
      function st(y) { return Y0 - 158 * y; }
      function dens(x) {
        var c, s, q;
        if (x > v.a) return m.t;
        if (x > 0) { q = trig(w.z, v.a - x); return m.t * (q[0] * q[0] + w.k * w.k * q[1] * q[1]); }
        c = Math.cos(2 * w.k * x); s = Math.sin(2 * w.k * x);
        return 1 + m.r + 2 * (w.b[0] * c + w.b[1] * s);
      }
      out.push('<rect class="soft" x="' + f(sx(0)) + '" y="' + f(su(v.u)) + '" width="' + f(sx(v.a) - sx(0)) +
        '" height="' + f(su(0) - su(v.u)) + '"/>');
      out.push('<rect class="soft" x="' + f(sx(0)) + '" y="' + f(sd(4)) + '" width="' + f(sx(v.a) - sx(0)) +
        '" height="' + f(Y0 - sd(4)) + '"/>');
      out.push('<path class="line" fill="none" d="M' + [[XL, 0], [0, 0], [0, v.u], [v.a, v.u], [v.a, 0], [XR, 0]].map(
        function (p) { return f(sx(p[0])) + " " + f(su(p[1])); }).join("L") + '"/>');
      out.push(ln("ref", X0, su(v.e), X1, su(v.e)), tx("lab", X0 - 5, su(v.e) + 4, it("E"), "end"));
      out.push(tx("lab", X0, 14, vi ? "thế năng" : "potential energy", "start"));
      out.push(tx("lab", X0, sd(4) - 7, vi ? "mật độ" : "density", "start"));
      d = path(dens, XL, XR, 480, sx, sd);
      out.push('<path class="path" fill="none" d="' + d + '"/>');
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, sd(4)));
      [0, 1, 2, 3].forEach(function (y) { out.push(tx("num", X0 - 5, sd(y) + 4, t.num(y, 0), "end")); });
      [-1, 0, 1].forEach(function (x) {
        out.push(ln("tick", sx(x), Y0, sx(x), Y0 + 4), tx("num", sx(x), Y0 + 16, t.num(x, 0).replace("-", "\u2212")));
      });
      out.push(tx("lab", X1 + 5, Y0 + 16, "nm", "start"));
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("grid", X2, st(y), X3, st(y)), tx("num", X2 - 5, st(y) + 4, t.num(y, y === 0.5 ? 1 : 0), "end"));
      });
      [0, 2, 4].forEach(function (e) {
        out.push(ln("tick", se(e), Y0, se(e), Y0 + 4), tx("num", se(e), Y0 + 16, t.num(e, 0)));
      });
      out.push(tx("lab", (se(2) + se(4)) / 2, Y0 + 16, it("E") + " (eV)"), tx("lab", X2, 28, it("T"), "start"));
      out.push(ln("ref", se(v.u), Y0, se(v.u), st(1)));
      d = path(function (e) { return wave(Math.sqrt(e / EPS), v.u, v.a).t; }, 0.005, 4, 320, se, st);
      out.push('<path class="path" fill="none" d="' + d + '"/>');
      out.push(ln("axis", X2, Y0, X3, Y0), ln("axis", X2, Y0, X2, st(1)));
      out.push('<circle class="fill-a" cx="' + f(se(v.e)) + '" cy="' + f(st(m.t)) + '" r="4"/>');
      return out.join("");
    },
  };
})());
