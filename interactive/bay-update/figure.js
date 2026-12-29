/* F6 Chapter 4, fig:bay-update. A gamma prior of a Poisson mean meets counts one interval at a time. The sliders set
   the mean m of the prior and the number n of intervals seen. The prior is the gamma density of shape 4m and rate 4,
   so its weight is that of four intervals of data. The counts are the 20 of UpdateCounts in examples/F6/posterior,
   drawn with the true mean 6 per interval; they add up to 122. After n intervals the posterior is the gamma density
   of shape 4m plus the sum of the counts and rate 4 + n, as GammaUpdate gives. Its mean is the weighted mean of m and
   of the mean count, with the weight w = 4/(4 + n) for the prior. */
phbFigure("bay-update", (function () {
  var W = 400, H = 300, XL = 44, XR = 388, B = 4, TRUE = 6;
  var COUNTS = [5, 5, 6, 8, 5, 4, 5, 7, 9, 4, 7, 7, 6, 7, 10, 5, 5, 4, 6, 7];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  // log Gamma by the Lanczos series (g = 7, nine terms), for x >= 0.5
  var LC = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059,
    12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
  function lgamma(x) {
    x -= 1;
    var a = LC[0], t = x + 7.5, k;
    for (k = 1; k < 9; k++) a += LC[k] / (x + k);
    return 0.5 * Math.log(2 * Math.PI) + (x + 0.5) * Math.log(t) - t + Math.log(a);
  }
  function gammaPdf(mu, a, b) {
    return Math.exp(a * Math.log(b) + (a - 1) * Math.log(mu) - b * mu - lgamma(a));
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = clamp(v.m, 2, 10), n = Math.round(clamp(v.n, 0, 20)), sum = 0, i;
      for (i = 0; i < n; i++) sum += COUNTS[i];
      var shape = B * m + sum, rate = B + n;
      return {
        m: m, n: n, sum: sum, shape: shape, rate: rate, mean: shape / rate, sd: Math.sqrt(shape) / rate,
        weight: 100 * B / rate, say: n < B ? "prior" : (n === B ? "even" : "data")
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, x, y, pts, X0 = 0, X1 = 12, YT = 88, YB = 236, Y1 = 1;
      function X(x) { return XL + (x - X0) / (X1 - X0) * (XR - XL); }
      function Y(y) { return YB - y / Y1 * (YB - YT); }
      function curve(cls, a, b) {
        pts = [];
        for (i = 1; i <= 360; i++) {
          x = X0 + (X1 - X0) * i / 360;
          y = gammaPdf(x, a, b);
          pts.push(f(X(x)) + "," + f(Y(Math.min(y, Y1))));
        }
        return '<polyline class="' + cls + '" points="' + pts.join(" ") + '"/>';
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Tiên nghiệm và hậu nghiệm của một trung bình Poisson" :
        "The prior and the posterior of a Poisson mean", "start"));
      // the counts seen so far, one number for each interval
      out.push(tx("lab", 8, 38, vi ? "Số đếm trong các khoảng đã thấy:" : "Counts in the intervals seen:", "start"));
      for (i = 0; i < m.n; i++) out.push(tx("num", 30 + i * 17.5, 58, t.num(COUNTS[i], 0)));
      out.push(ln("ref", X(TRUE), YT, X(TRUE), YB, ' style="stroke-dasharray:1.5 2.5"'));
      out.push(curve("alt", B * m.m, B));
      out.push(curve("path", m.shape, m.rate));
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT));
      for (x = 0; x <= 12; x += 2) out.push(ln("tick", X(x), YB, X(x), YB + 4), tx("num", X(x), YB + 15, t.num(x, 0)));
      for (y = 0; y <= 1; y += 0.5) {
        out.push(ln("tick", XL - 4, Y(y), XL, Y(y)), tx("num", XL - 6, Y(y) + 4, t.num(y, 1), "end"));
      }
      out.push(tx("lab", XR, YB + 28, it("μ"), "end"));
      out.push(tx("lab", XL + 6, YT - 6, vi ? "mật độ" : "density", "start"));
      out.push(tx("num", 8, 280, (vi ? "nét đứt: tiên nghiệm, trung bình " : "dashed: prior, mean ") + t.num(m.m, 1) +
        (vi ? ";  liền: hậu nghiệm sau " : ";  solid: posterior after ") + t.num(m.n, 0) +
        (vi ? " khoảng;  chấm: μ thật = 6" : (m.n === 1 ? " interval" : " intervals") + ";  dotted: true μ = 6"), "start"));
      return out.join("");
    },
  };
})());
