/* F1, chapter 7, fig:scl-records. The world records of the total in weightlifting (data/F1/iwf-records, the lifted
   records of the classes with a limit) against the upper limit of the body-mass class, on log-log axes, as
   figs/F1/f1-07-records.py: men in ink and women in the accent, each with the solid line of its fit by least squares
   on the logarithms (figs/F1/_f1_07.py). The reader sets the slope k of the dashed line and the set it is laid on. The
   line passes through the mean point of that set, which is the best line of slope k. Thin lines show the residuals.
   The readouts give the sum of the squared residuals of log10 of the total, which is least at the slope of the fit,
   and the distance of k from that slope in standard uncertainties of the fit. At the start values, the slope 2/3 on the
   men, the picture is the still picture with the residuals added. */
phbFigure("scl-records", (function () {
  var W = 400, H = 250, X0 = 40, X1 = 388, Y0 = 214, Y1 = 26;
  var XR = [40, 120], YR = [180, 500];
  // [upper limit of the class in kg, record total in kg, limit of the class below or 0]
  var MEN = [[55, 294, 0], [61, 318, 55], [67, 339, 61], [73, 365, 67], [81, 378, 73], [89, 405, 81],
    [96, 417, 89], [102, 413, 96], [109, 435, 102]];
  var WOMEN = [[45, 200, 0], [49, 221, 45], [55, 234, 49], [59, 249, 55], [64, 264, 59], [71, 276, 64],
    [76, 279, 71], [81, 284, 76]];

  // the line y = a + b x by least squares, as fit() of figs/F1/_f1_04.py: b, the sd of b, a, the means and the points
  function fit(pts) {
    var xs = pts.map(function (p) { return Math.log10(p[0]); });
    var ys = pts.map(function (p) { return Math.log10(p[1]); });
    var n = xs.length, mx = 0, my = 0, sxx = 0, sxy = 0, s2 = 0, i;
    for (i = 0; i < n; i++) { mx += xs[i] / n; my += ys[i] / n; }
    for (i = 0; i < n; i++) { sxx += (xs[i] - mx) * (xs[i] - mx); sxy += (xs[i] - mx) * (ys[i] - my); }
    var b = sxy / sxx, a = my - b * mx;
    for (i = 0; i < n; i++) s2 += Math.pow(ys[i] - a - b * xs[i], 2) / (n - 2);
    return { b: b, sb: Math.sqrt(s2 / sxx), a: a, mx: mx, my: my, xs: xs, ys: ys };
  }
  var FM = fit(MEN), FW = fit(WOMEN);

  function f(x) { return Number(x).toFixed(2); }
  function X(m) { return X0 + (Math.log10(m) - Math.log10(XR[0])) / (Math.log10(XR[1]) - Math.log10(XR[0])) * (X1 - X0); }
  function Y(t) { return Y0 - (Math.log10(t) - Math.log10(YR[0])) / (Math.log10(YR[1]) - Math.log10(YR[0])) * (Y0 - Y1); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circle(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }

  function model(v) {
    var k = Math.abs(v.k - 2 / 3) < 0.0006 ? 2 / 3 : v.k;
    var F = v.set >= 0.5 ? FW : FM, n = F.xs.length, S = 0;
    for (var i = 0; i < n; i++) S += Math.pow(F.ys[i] - F.my - k * (F.xs[i] - F.mx), 2);
    var z = (k - F.b) / F.sb;
    return { k: k, S: 1000 * S, rms: 100 * (Math.pow(10, Math.sqrt(S / n)) - 1), b: F.b, z: z, za: Math.abs(z),
      say: Math.abs(z) <= 1 ? (v.set >= 0.5 ? "near-w" : "near-m") : z > 0 ? "steep" : "flat" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [45, 60, 80, 100].forEach(function (x) {
        out.push(ln("grid", X(x), Y0, X(x), Y1));
        out.push(ln("tick", X(x), Y0, X(x), Y0 + 4));
        out.push(tx("num", X(x), Y0 + 15, t.num(x, 0)));
      });
      [200, 300, 400].forEach(function (y) {
        out.push(ln("grid", X0, Y(y), X1, Y(y)));
        out.push(ln("tick", X0 - 4, Y(y), X0, Y(y)));
        out.push(tx("num", X0 - 7, Y(y) + 3.5, t.num(y, 0), "end"));
      });
      out.push(ln("axis", X0, Y0, X1, Y0));
      out.push(ln("axis", X0, Y0, X0, Y1));
      out.push(tx("lab", X1, Y0 + 31, it("M") + " (kg)", "end"));
      out.push(tx("lab", X0 + 4, Y1 - 10, (vi ? "tổng" : "total") + " (kg)", "start"));

      // the dashed line of slope k through the mean point of the chosen set, from 50 to 115 kg as in the still
      var F = v.set >= 0.5 ? FW : FM, pts = v.set >= 0.5 ? WOMEN : MEN;
      function kl(mm) { return Math.pow(10, F.my + m.k * (Math.log10(mm) - F.mx)); }
      pts.forEach(function (p) { out.push(ln("ref", X(p[0]), Y(p[1]), X(p[0]), Y(kl(p[0])), "stroke-width:.8")); });
      out.push(ln("alt", X(50), Y(kl(50)), X(115), Y(kl(115)), "stroke-width:.8"));

      [[FM, MEN, "line", "dot"], [FW, WOMEN, "path", "dot-a"]].forEach(function (s) {
        var G = s[0], P = s[1], m0 = P[0][0] - 3, m1 = P[P.length - 1][0] + 3;
        function g(mm) { return Math.pow(10, G.a + G.b * Math.log10(mm)); }
        out.push(ln(s[2], X(m0), Y(g(m0)), X(m1), Y(g(m1)), "stroke-width:1"));
        P.forEach(function (p) {
          if (p[2] > 0) out.push(ln(s[2], X(p[2]), Y(p[1]), X(p[0]), Y(p[1]), "stroke-width:.7"));
          out.push(circle(s[3], X(p[0]), Y(p[1]), 2.6));
        });
      });
      out.push(tx("lab", X(109) + 7, Y(435) + 4, vi ? "nam" : "men", "start"));
      out.push(tx("lab a", X(81) + 7, Y(284) + 4, vi ? "nữ" : "women", "start"));
      var ks = Math.abs(m.k - 2 / 3) < 1e-12 ? "2/3" : t.num(m.k, 3);
      out.push(tx("lab", X(60) - 6, Y(kl(60)) - 7, (vi ? "độ dốc " : "slope ") + ks, "end"));
      return out.join("");
    },
  };
})());
