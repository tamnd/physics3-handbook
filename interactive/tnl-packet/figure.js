/* Q2, chapter 3, fig:tnl-packet. One electron in a packet of 1.5 nm and 1.0 eV starts at -6 nm and meets a barrier of
   the height u (eV, negative for a well) and the width a (nm). t is the time in fs. The packet is a sum of 120 waves
   with their exact amplitudes, as in figs/Q2/_q2_03b.py. */
phbFigure("tnl-packet", (function () {
  var EPS = Math.pow(1.054571817e-34, 2) / (2 * 9.1093837139e-31) / 1.602176634e-19 * 1e18;   // hbar^2/2m, eV nm^2
  var HB = 1.054571817e-34 / 1.602176634e-19 * 1e15, S = 1.5, START = -6, N = 120;   // hbar in eV fs
  var W = 420, HT = 226, X0 = 30, X1 = 410, Y0 = 196, XM = 14;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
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
  function waves(u, a) {
    var ks = 1 / (2 * S), k0 = Math.sqrt(1 / EPS), out = [], norm = 0, i, k, w;
    for (i = 0; i < N; i++) {
      k = k0 + ks * (-6 + 12 * (i + 0.5) / N);
      w = wave(k, u, a);
      w.g = Math.exp(-Math.pow((k - k0) / ks, 2) / 4);
      norm += w.g * w.g;
      out.push(w);
    }
    return { all: out, norm: norm, scale: 12 * ks / N / (2 * Math.PI * norm) };
  }
  function density(p, a, x, t) {
    var re = 0, im = 0;
    p.all.forEach(function (w) {
      var ph = -w.k * START - EPS * w.k * w.k * t / HB, c, s, u, v, q;
      if (x < 0) {
        c = Math.cos(w.k * x); s = Math.sin(w.k * x);
        u = c + w.b[0] * c + w.b[1] * s; v = s + w.b[1] * c - w.b[0] * s;
      } else if (x > a) {
        c = Math.cos(w.k * (x - a)); s = Math.sin(w.k * (x - a));
        u = w.f[0] * c - w.f[1] * s; v = w.f[0] * s + w.f[1] * c;
      } else {
        q = trig(w.z, a - x);
        u = w.f[0] * q[0] + w.f[1] * w.k * q[1]; v = w.f[1] * q[0] - w.f[0] * w.k * q[1];
      }
      c = Math.cos(ph); s = Math.sin(ph);
      re += w.g * (u * c - v * s); im += w.g * (u * s + v * c);
    });
    return (re * re + im * im) * p.scale;
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var p = waves(v.u, v.a), t = 0, e = 0, b = 0, i;
      p.all.forEach(function (w) { t += w.g * w.g * w.t; e += w.g * w.g * w.t * EPS * w.k * w.k; });
      for (i = 0; i < 400; i++) b += density(p, v.a, v.a + 0.05 * (i + 0.5), v.t) * 0.05;
      return { b: 100 * b, t: 100 * t / p.norm, e: e / t,
        say: Math.abs(v.u) < 0.05 ? "none" : v.t < 5 ? "before" : v.t < 17 ? "meets" : "after" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var p = waves(v.u, v.a), d = "", i, x;
      function sx(y) { return X0 + (X1 - X0) * (y + XM) / (2 * XM); }
      function su(u) { return 52 - 9 * u; }
      function sd(y) { return Y0 - 130 * y; }
      out.push('<rect class="soft" x="' + f(sx(0)) + '" y="' + f(sd(0.8)) + '" width="' + f(sx(v.a) - sx(0)) +
        '" height="' + f(Y0 - sd(0.8)) + '"/>');
      out.push('<path class="line" fill="none" d="M' + [[-XM, 0], [0, 0], [0, v.u], [v.a, v.u], [v.a, 0], [XM, 0]].map(
        function (q) { return f(sx(q[0])) + " " + f(su(q[1])); }).join("L") + '"/>');
      out.push(ln("ref", X0, su(1), X1, su(1)), tx("lab", X0 - 5, su(1) + 4, it("E"), "end"));
      out.push(tx("lab", X0, 14, vi ? "thế năng" : "potential energy", "start"));
      out.push(tx("lab", X0 + 4, sd(0.72), vi ? "mật độ" : "density", "start"));
      [0, 0.4, 0.8].forEach(function (y) {
        out.push(ln("grid", X0, sd(y), X1, sd(y)), tx("num", X0 - 5, sd(y) + 4, t.num(y, y ? 1 : 0), "end"));
      });
      for (i = 0; i <= 560; i++) {
        x = -XM + 2 * XM * i / 560;
        d += (i ? "L" : "M") + f(sx(x)) + " " + f(sd(density(p, v.a, x, v.t)));
      }
      out.push('<path class="path" fill="none" d="' + d + '"/>', ln("axis", X0, Y0, X1, Y0));
      [-10, -5, 0, 5, 10].forEach(function (y) {
        out.push(ln("tick", sx(y), Y0, sx(y), Y0 + 4), tx("num", sx(y), Y0 + 16, t.num(y, 0).replace("-", "\u2212")));
      });
      out.push(tx("lab", X1, Y0 + 16, "nm", "end"));
      out.push(tx("num", X1 - 4, sd(0.72), t.num(v.t, 1) + " fs", "end"));
      return out.join("");
    },
  };
})());
