/* Chapter 13, fig:rpt-coverage. The coverage probability of the interval -k to +k for Student's t with nu degrees
   of freedom, beside that of the Gaussian. The first slider sets the coverage factor k, the second nu = 10^x,
   rounded to a whole number. The probability is p_t = 1 - I_{nu/(nu + k^2)}(nu/2, 1/2), with the regularized
   incomplete beta function I computed by the continued fraction of betai() in figs/F2/_f2_13.py; the factor t_95(nu)
   that gives 95 percent is found by bisection, as t_factor() there. The figure draws the density of t (solid) with
   the area from -k to k shaded, and the Gaussian density (dashed). */
phbFigure("rpt-coverage", (function () {
  var W = 400, H = 300, XL = 40, XR = 360, YT = 40, YB = 200, X0 = -5, X1 = 5, YMAX = 0.42;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // log Gamma by the Lanczos series (g = 7, nine terms), for x > 0
  var LC = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059,
    12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
  function lgamma(x) {
    if (x < 0.5) return Math.log(Math.PI / Math.abs(Math.sin(Math.PI * x))) - lgamma(1 - x);
    x -= 1;
    var a = LC[0], t = x + 7.5, k;
    for (k = 1; k < 9; k++) a += LC[k] / (x + k);
    return 0.5 * Math.log(2 * Math.PI) + (x + 0.5) * Math.log(t) - t + Math.log(a);
  }
  function betacf(a, b, x) {
    var tiny = 1e-300, qab = a + b, qap = a + 1, qam = a - 1, c = 1, d = 1 - qab * x / qap, h, m, m2, aa, de;
    d = 1 / (Math.abs(d) > tiny ? d : tiny);
    h = d;
    for (m = 1; m < 400; m++) {
      m2 = 2 * m;
      aa = m * (b - m) * x / ((qam + m2) * (a + m2));
      d = 1 + aa * d; d = 1 / (Math.abs(d) > tiny ? d : tiny);
      c = 1 + aa / c; c = Math.abs(c) > tiny ? c : tiny;
      h *= d * c;
      aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2));
      d = 1 + aa * d; d = 1 / (Math.abs(d) > tiny ? d : tiny);
      c = 1 + aa / c; c = Math.abs(c) > tiny ? c : tiny;
      de = d * c;
      h *= de;
      if (Math.abs(de - 1) < 1e-15) break;
    }
    return h;
  }
  function betai(a, b, x) {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    var lbt = lgamma(a + b) - lgamma(a) - lgamma(b) + a * Math.log(x) + b * Math.log(1 - x);
    if (x < (a + 1) / (a + b + 2)) return Math.exp(lbt) * betacf(a, b, x) / a;
    return 1 - Math.exp(lbt) * betacf(b, a, 1 - x) / b;
  }
  function tcover(k, nu) { return 1 - betai(nu / 2, 0.5, nu / (nu + k * k)); }
  // erf by the series for small x and the continued fraction of erfc for large x
  function erf(x) {
    var s = x < 0 ? -1 : 1, z = Math.abs(x), sum, term, n, b, k;
    if (z < 3) {
      sum = z; term = z;
      for (n = 1; n < 200; n++) {
        term *= -z * z / n;
        sum += term / (2 * n + 1);
        if (Math.abs(term) < 1e-17) break;
      }
      return s * 2 / Math.sqrt(Math.PI) * sum;
    }
    b = 0;
    for (k = 60; k >= 1; k--) b = k / 2 / (z + b);
    return s * (1 - Math.exp(-z * z) / Math.sqrt(Math.PI) / (z + b));
  }
  function tfactor(p, nu) {
    var lo = 0, hi = 1000, mid, i;
    for (i = 0; i < 200; i++) {
      mid = (lo + hi) / 2;
      if (tcover(mid, nu) < p) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }
  function tpdf(x, nu) {
    return Math.exp(lgamma((nu + 1) / 2) - lgamma(nu / 2) - 0.5 * Math.log(nu * Math.PI) -
      (nu + 1) / 2 * Math.log(1 + x * x / nu));
  }
  function npdf(x) { return Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI); }
  function X(x) { return XL + (x - X0) / (X1 - X0) * (XR - XL); }
  function Y(y) { return YB - Math.min(y, YMAX) / YMAX * (YB - YT); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.max(0, Math.min(4, v.k)), lg = Math.max(0, Math.min(3, v.lg));
      var nu = Math.max(1, Math.round(Math.pow(10, lg))), pt = tcover(k, nu), pn = erf(k / Math.SQRT2);
      return { k: k, lg: lg, nu: nu, pt: pt, pn: pn, k95: tfactor(0.95, nu), say: pt >= 0.95 ? "enough" : "short" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, x, cv = [], nv = [], area = [], kk = Math.min(m.k, X1);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, (vi ? "Mật độ của " : "Density of ") + it("t") + (vi ? " với " : " with ") +
        it("ν") + " = " + m.nu + (vi ? " và của phân bố chuẩn" : " and of the normal law"), "start"));
      area.push(f(X(-kk)) + "," + f(Y(0)));
      for (i = 0; i <= 200; i++) {
        x = X0 + (X1 - X0) * i / 200;
        cv.push(f(X(x)) + "," + f(Y(tpdf(x, m.nu))));
        nv.push(f(X(x)) + "," + f(Y(npdf(x))));
      }
      for (i = 0; i <= 100; i++) {
        x = -kk + 2 * kk * i / 100;
        area.push(f(X(x)) + "," + f(Y(tpdf(x, m.nu))));
      }
      area.push(f(X(kk)) + "," + f(Y(0)));
      out.push('<polygon class="fill-soft" points="' + area.join(" ") + '"/>');
      out.push('<polyline class="ref" points="' + nv.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + cv.join(" ") + '"/>');
      out.push(ln("axis", XL, YB, XR, YB));
      for (i = -4; i <= 4; i += 2) {
        out.push(ln("tick", X(i), YB, X(i), YB + 4), tx("num", X(i), YB + 15, t.num(i, 0)));
      }
      out.push(tx("lab", XR + 8, YB + 4, it("x"), "start"));
      out.push(ln("line", X(-kk), YB, X(-kk), YB - 8), ln("line", X(kk), YB, X(kk), YB - 8));
      out.push(tx("num", 8, 244, it("k") + " = " + t.num(m.k, 2) + ",  " + it("ν") + " = " + m.nu, "start"));
      out.push(tx("num", 8, 260, (vi ? "phủ của " : "coverage of ") + it("t") + ": " + t.num(m.pt, 4) +
        (vi ? ",  của phân bố chuẩn: " : ",  of the normal law: ") + t.num(m.pn, 4), "start"));
      out.push(tx("num", 8, 276, (vi ? "hệ số cho 95 %: " : "factor for 95 %: ") + it("t") + "\u2089\u2085(" +
        it("ν") + ") = " + t.num(m.k95, 3), "start"));
      return out.join("");
    },
  };
})());
