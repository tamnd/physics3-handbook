/* F2, chapter 3, fig:rep-law-fails. Three ways the 1/sqrt(n) law fails, in units of the scatter sigma of a single
   reading. The root-mean-square error of the mean of n readings is computed, not simulated:
   1  a display with a step D = 4 sigma, and a true value x spread evenly over one step. Each reading is
      D round((x + e)/D) with a normal e. For each x the readings have the mean g(x) and the variance v(x) (sums over
      the steps with the normal distribution function), and the mean square error of the mean of n is the average
      over x of (g(x) - x)^2 + v(x)/n, by the midpoint rule with 400 values of x. For large n it levels off at the
      floor, the root-mean-square of g(x) - x.
   2  a centre that drifts by d = sigma/10 from one reading to the next: reading k (k = 1 to n) has the centre
      x0 + d k, and the error is taken from the value at the start x0. The mean then has the bias d (n + 1)/2, so the
      mean square error is sigma^2/n + (d (n + 1)/2)^2; the curve is lowest near n = 6 and then turns up.
   3  errors in which each keeps 80 percent of the last, e_k = 0.8 e_(k-1) + sqrt(0.36) z_k, with the variance
      sigma^2 and the correlation 0.8^m between readings m apart. The variance of the mean is
      (sigma^2/n) [(1 + p)/(1 - p) - 2 p (1 - p^n) / (n (1 - p)^2)] with p = 0.8, which tends to 9 sigma^2/n: the
      curve lies above the law by a factor near 3.
   The reader picks the case and n. The curve of the case is drawn in colour, the other two in grey, with the line
   sigma/sqrt(n). The still picture is figs/F2/f2-03-law-fails.py, which shows the three cases in three panels with
   2000 simulated means. */
phbFigure("law-fails", (function () {
  var W = 360, H = 268, D = 4, DRIFT = 0.1, P = 0.8, NX = 400;
  var XL = 48, XR = 340, YB = 228, TB = 30;            // n from 1 to 1000, error from 0.01 to 10 sigma
  function f(x) { return Number(x).toFixed(2); }
  function XN(n) { return XL + Math.log(n) / Math.LN10 / 3 * (XR - XL); }
  function YS(s) { return YB - (Math.log(s) / Math.LN10 + 2) / 3 * (YB - TB); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the normal distribution function, from erf by Abramowitz and Stegun 7.1.26 (error below 1.5e-7)
  function Phi(z) {
    var x = Math.abs(z) / Math.SQRT2, u = 1 / (1 + 0.3275911 * x);
    var e = 1 - u * (0.254829592 + u * (-0.284496736 + u * (1.421413741 + u * (-1.453152027 + u * 1.061405429)))) *
      Math.exp(-x * x);
    return z >= 0 ? 0.5 * (1 + e) : 0.5 * (1 - e);
  }
  // case 1: the averages over x of the squared bias and of the variance of one reading
  var BIAS2 = 0, VAR1 = 0;
  (function () {
    for (var i = 0; i < NX; i += 1) {
      var x = (i + 0.5) * D / NX, g = 0, g2 = 0;
      for (var j = -3; j <= 4; j += 1) {
        var p = Phi(D * (j + 0.5) - x) - Phi(D * (j - 0.5) - x);
        g += j * D * p;
        g2 += j * D * j * D * p;
      }
      BIAS2 += (g - x) * (g - x) / NX;
      VAR1 += (g2 - g * g) / NX;
    }
  })();
  function rms(kind, n) {
    if (kind === 1) return Math.sqrt(BIAS2 + VAR1 / n);
    if (kind === 2) return Math.sqrt(1 / n + Math.pow(DRIFT * (n + 1) / 2, 2));
    return Math.sqrt((1 + P) / (1 - P) / n - 2 * P * (1 - Math.pow(P, n)) / (n * n * (1 - P) * (1 - P)));
  }
  var NAMES = {
    en: ["", "display step 4σ", "drift σ/10 per reading", "each error keeps 80 %"],
    vi: ["", "bước hiển thị 4σ", "trôi σ/10 mỗi lần đọc", "mỗi sai số giữ 80 %"],
  };

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var kind = Math.max(1, Math.min(3, Math.round(v.kind))), n = Math.max(1, Math.min(1000, Math.round(v.n)));
      var r = rms(kind, n), law = 1 / Math.sqrt(n);
      return { kind: kind, n: n, rms: r, law: law, ratio: r / law, floor: Math.sqrt(BIAS2),
        say: ["", "floor", "drift", "corr"][kind] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, kind, n;
      out.push('<defs><clipPath id="law-fails-clip"><rect x="' + XL + '" y="' + TB + '" width="' + (XR - XL) +
        '" height="' + (YB - TB) + '"/></clipPath></defs>');
      out.push('<g clip-path="url(#law-fails-clip)">');
      out.push(ln("ref", XN(1), YS(1), XN(1000), YS(1 / Math.sqrt(1000))));
      for (kind = 1; kind <= 3; kind += 1) {
        var pts = [];
        for (k = 0; k <= 150; k += 1) {
          n = Math.pow(1000, k / 150);
          pts.push(f(XN(n)) + "," + f(YS(rms(kind, Math.round(n)))));
        }
        out.push('<polyline class="' + (kind === m.kind ? "path" : "muted") + '" points="' + pts.join(" ") + '"/>');
      }
      out.push('<circle class="dot-a" cx="' + f(XN(m.n)) + '" cy="' + f(YS(m.rms)) + '" r="3.6"/>');
      out.push("</g>");
      out.push(ln("axis", XL, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 6));
      var NT = [1, 10, 100, 1000], ST = [0.01, 0.1, 1, 10];
      for (k = 0; k < NT.length; k += 1) {
        out.push(ln("tick", XN(NT[k]), YB, XN(NT[k]), YB + 4), tx("num", XN(NT[k]), YB + 15, String(NT[k])));
      }
      for (k = 0; k < ST.length; k += 1) {
        out.push(ln("tick", XL - 4, YS(ST[k]), XL, YS(ST[k])));
        out.push(tx("num", XL - 6, YS(ST[k]) + 3.5, t.num(ST[k], Math.max(0, 2 - k)), "end"));
      }
      out.push(tx("num", XR + 4, YB + 30, it("n"), "end"));
      out.push(tx("lab", 8, 16, (vi ? "sai số căn quân phương của trung bình, theo " :
        "root-mean-square error of the mean, in ") + it("σ"), "start"));
      out.push(tx("num", XN(2), YS(1 / Math.sqrt(2)) + 16, it("σ") + "/√" + it("n"), "start"));
      out.push(tx("lab a", XR - 2, TB + 12, NAMES[vi ? "vi" : "en"][m.kind], "end"));
      out.push(tx("num", XR - 2, TB + 26, it("n") + " = " + m.n, "end"));
      return out.join("");
    },
  };
})());
