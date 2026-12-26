/* Q2, chapter 1, fig:wfn-histogram. N simulated electrons behind two slits, sorted into 50 strips, each a tenth of a
   stripe wide. The generator, the seed and the rejection are of throw() in figs/Q2/_q2_01.py, so N = 6235 gives
   the still picture. The height of a bar is its part n/N of the electrons. The curve is the probability p of a strip,
   and the band is p plus and minus sqrt(p (1 - p)/N), eq:wfn-scatter. p is integrated over each strip by
   Simpson's rule. */
phbFigure("wfn-counts", (function () {
  var LAM = 6.62607015e-34 / Math.sqrt(2 * 9.1093837139e-31 * 600 * 1.602176634e-19) * 1e12, D = 272, A = 62;
  var GAP = LAM / D, R = 2.5 * GAP, B = GAP / 10, W = 400, H = 240, X0 = 44, X1 = 388, Y0 = 200, Y1 = 26, TOP = 0.08;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  function both(q) {
    var u = Math.PI * A * q / LAM, s = Math.abs(u) < 1e-9 ? 1 : Math.sin(u) / u;
    return 4 * s * s * Math.pow(Math.cos(Math.PI * q / GAP), 2);
  }
  function area(a, b) {
    var h = (b - a) / 8, s = both(a) + both(b);
    for (var k = 1; k < 8; k++) s += (k % 2 ? 4 : 2) * both(a + k * h);
    return s * h / 3;
  }
  var P = [], whole = 0, k0;
  for (k0 = 0; k0 < 50; k0++) { P.push(area(-R + k0 * B, -R + (k0 + 1) * B)); whole += P[k0]; }
  P = P.map(function (p) { return p / whole; });
  function counts(n) {
    var s = 2013, c = P.map(function () { return 0; }), got = 0, q;
    function draw() { s = s * 16807 % 2147483647; return s / 2147483647; }
    while (got < n) {
      q = (2 * draw() - 1) * R;
      if (4 * draw() < both(q)) { c[Math.min(49, Math.floor((q + R) / B))] += 1; got += 1; draw(); }
    }
    return c;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = counts(v.n), good = 0, e = v.n * P[25], s = Math.sqrt(e * (1 - P[25]));
      c.forEach(function (q, k) {
        if (Math.abs(q - v.n * P[k]) <= Math.sqrt(v.n * P[k] * (1 - P[k]))) good += 1;
      });
      return { c: c, e: e, s: s, part: 100 * s / e, good: good, got: c[25],
        say: v.n < 600 ? "few" : v.n < 3000 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var up = "", down = "", mid = "", w = (X1 - X0) / 50;
      function sy(q) { return Y0 - (Y0 - Y1) * Math.min(Math.max(q, 0), TOP) / TOP; }
      [0, 0.02, 0.04, 0.06, 0.08].forEach(function (q) {
        out.push(ln("grid", X0, sy(q), X1, sy(q)), tx("num", X0 - 5, sy(q) + 4, t.num(q, q ? 2 : 0), "end"));
      });
      m.c.forEach(function (q, k) {
        var y = sy(q / v.n);
        out.push('<rect class="fill-soft" x="' + f(X0 + k * w + 0.4) + '" y="' + f(y) + '" width="' + f(w - 0.8) +
          '" height="' + f(Y0 - y) + '"/>');
      });
      P.forEach(function (p, k) {
        var x = f(X0 + (k + 0.5) * w), s = Math.sqrt(p * (1 - p) / v.n);
        up += (k ? "L" : "M") + x + " " + f(sy(p + s));
        down += (k ? "L" : "M") + x + " " + f(sy(p - s));
        mid += (k ? "L" : "M") + x + " " + f(sy(p));
      });
      out.push('<path class="ref" d="' + up + '"/>', '<path class="ref" d="' + down + '"/>',
        '<path class="path" d="' + mid + '"/>');
      out.push(ln("axis", X0, Y0, X1 + 6, Y0));
      [-0.4, -0.2, 0, 0.2, 0.4].forEach(function (q) {
        var x = X0 + (X1 - X0) * (q + R) / (2 * R);
        out.push(ln("tick", x, Y0, x, Y0 + 4), tx("num", x, Y0 + 15, t.num(q, q ? 1 : 0)));
      });
      out.push(tx("lab", X1 + 6, Y0 + 30, it("θ") + " (mrad)", "end"));
      out.push(tx("lab", 8, 14,
        vi ? "phần số electron trong mỗi dải" : "part of the electrons in each strip", "start"));
      return out.join("");
    },
  };
})());
