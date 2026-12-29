/* F6 Chapter 7, fig:hyp-alpha-beta. The two errors of a count test. The background is b = 4.2 counts; the sliders
   set the signal s and the critical count c, and the test rejects the background when n >= c. (a) The Poisson
   probabilities of n on b, with the bars of c and more in the accent colour: their sum is the size alpha. (b) The
   same on b + s, with the bars below c in the accent colour: their sum is beta, and the rest is the power 1 - beta.
   The dashed line is the cut. The readout gives alpha, beta, the power and the significance Z of the cut, the Z
   whose one-sided Gaussian tail is alpha. The tails are summed upward from c, so that a small alpha keeps its
   digits; Phi comes from the erfc of Numerical Recipes (relative error below 1.2e-7) and Z from bisection. */
phbFigure("hyp-power", (function () {
  var W = 400, H = 220, B = 4.2, NMAX = 32, YTOP = 0.21;
  var PX = [[34, 196], [232, 394]], Y0 = 180, Y1 = 36;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function pmf(mu, kmax) {                                // P(k | mu) for k = 0..kmax
    var p = [Math.exp(-mu)];
    for (var k = 1; k <= kmax; k++) p.push(p[k - 1] * mu / k);
    return p;
  }
  function tail(c, mu) {                                  // P(n >= c | mu), summed upward
    if (c <= 0) return 1;
    var p = pmf(mu, c + 200), s = 0;
    for (var k = p.length - 1; k >= c; k--) s += p[k];
    return s;
  }
  function erfc(x) {                                      // Numerical Recipes, erfcc
    var z = Math.abs(x), t = 1 / (1 + 0.5 * z);
    var r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 +
      t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 +
      t * 0.17087277)))))))));
    return x >= 0 ? r : 2 - r;
  }
  function upper(z) { return 0.5 * erfc(z / Math.SQRT2); } // 1 - Phi(z)
  function zOf(p) {                                       // the Z with 1 - Phi(Z) = p
    var lo = -10, hi = 10;
    for (var i = 0; i < 100; i++) {
      var mid = (lo + hi) / 2;
      if (upper(mid) > p) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = clamp(v.s, 0, 20), c = Math.round(clamp(v.c, 1, 25));
      var alpha = tail(c, B), power = tail(c, B + s), beta = 1 - power;
      return {
        s: s, c: c, alpha: alpha, beta: beta, power: power, z: zOf(alpha),
        p0: pmf(B, NMAX), p1: pmf(B + s, NMAX),
        say: alpha > 0.05 ? "loose" : power < 0.5 ? "miss" : alpha <= 2.87e-7 ? "five" : "finds",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function y(p) { return Y0 - (Y0 - Y1) * Math.min(p, YTOP) / YTOP; }
      [0, 1].forEach(function (j) {
        var x0 = PX[j][0], x1 = PX[j][1], p = j ? m.p1 : m.p0, k;
        function x(n) { return x0 + (x1 - x0) * (n + 0.6) / (NMAX + 1.2); }
        var title = j ? (vi ? "(b) nền và tín hiệu, " : "(b) background and signal, ") + it("b") + " + " + it("s") +
          " = " + t.num(B + m.s, 1) : (vi ? "(a) chỉ có nền, " : "(a) background only, ") + it("b") + " = " + t.num(B, 1);
        out.push(tx("lab", x0 - 26, 14, title, "start"));
        out.push(ln("axis", x0, Y0, x1, Y0), ln("axis", x0, Y0, x0, Y1));
        [0, 0.1, 0.2].forEach(function (q) {
          out.push(ln("tick", x0 - 4, y(q), x0, y(q)), tx("num", x0 - 6, y(q) + 3, t.num(q, 1), "end"));
        });
        [0, 10, 20, 30].forEach(function (n) {
          out.push(ln("tick", x(n), Y0, x(n), Y0 + 4), tx("num", x(n), Y0 + 14, t.num(n, 0)));
        });
        out.push(tx("num", (x0 + x1) / 2, Y0 + 28, (vi ? "số đếm " : "count ") + it("n")));
        for (k = 0; k <= NMAX; k++) {
          var hot = j ? k < m.c : k >= m.c, w = (x1 - x0) / (NMAX + 1.2) * 0.8;
          out.push('<rect class="' + (hot ? "fill-a" : "fill-grid") + '" x="' + f(x(k) - w / 2) + '" y="' + f(y(p[k])) +
            '" width="' + f(w) + '" height="' + f(Y0 - y(p[k])) + '"/>');
        }
        var xc = x(m.c - 0.5);
        out.push('<line class="ref" x1="' + f(xc) + '" y1="' + f(Y0) + '" x2="' + f(xc) + '" y2="' + f(Y1 - 4) + '"/>');
        var lab = j ? it("β") + " = " + t.num(m.beta, 3) : it("α") + " = " + t.num(m.alpha, m.alpha < 0.001 ? 6 : 3);
        out.push(tx("lab a", x1, Y1 + 4, lab, "end"));
      });
      return out.join("");
    },
  };
})());
