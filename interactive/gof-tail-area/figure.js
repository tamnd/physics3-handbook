/* F2, chapter 10, fig:gof-tail. The chi-square density for nu degrees of freedom (eq:gof-tail), computed from a
   formula, not simulated. Two observed values of chi-square: the dark area is the tail above the large value,
   P(chi^2 >= large), and the light area lies below the small value, P(chi^2 <= small). The dashed lines are the 2.5th
   and 97.5th percentiles. The incomplete gamma function and the percentiles are those of figs/F2/_f2_10.py
   (_gamma_pq, chi2_sf, chi2_cdf and chi2_quantile), written out here with the same steps, and ln Gamma(nu/2) is a sum
   of logarithms, exact for whole and half-whole arguments. The start, nu = 8 with the values 18 and 1.6, is the still
   picture figs/F2/f2-10-tail.py: the dark tail 0.021, the light area 0.009 and the percentiles 2.18 and 17.53. The
   axis runs from 0 to 30 at the start and grows to hold nu + 5 sqrt(2 nu) and both values. */
phbFigure("gof-tail-area", (function () {
  var W = 400, H = 300, XL = 52, XR = 386, YT = 40, YB = 222, NS = 400;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  var CHI2 = it("χ") + sup("2");

  // ln Gamma(a) for a whole or half-whole a > 0, as a sum of logarithms
  function lgam(a) {
    var s = 0, k;
    if (Math.abs(a - Math.round(a)) < 1e-9) {
      for (k = 2; k < Math.round(a); k++) s += Math.log(k);
      return s;
    }
    s = 0.5 * Math.log(Math.PI);
    for (k = 0.5; k < a - 0.25; k += 1) s += Math.log(k);
    return s;
  }
  // the regularized incomplete gamma functions (P, Q), as _gamma_pq of figs/F2/_f2_10.py
  function gammaPQ(a, x) {
    if (x <= 0) return [0, 1];
    var lead = Math.exp(-x + a * Math.log(x) - lgam(a));
    if (x < a + 1) {
      var term = 1 / a, total = 1 / a, k = a;
      while (Math.abs(term) > 1e-17 * Math.abs(total)) { k += 1; term *= x / k; total += term; }
      var p = total * lead;
      return [p, 1 - p];
    }
    var b = x + 1 - a, c = 1e300, d = 1 / (x + 1 - a), h = d, i, an;
    for (i = 1; i < 1000; i++) {
      an = -i * (i - a);
      b += 2;
      d = an * d + b;
      d = Math.abs(d) > 1e-300 ? 1 / d : 1e300;
      c = Math.abs(c) > 1e-300 ? b + an / c : 1e-300;
      h *= d * c;
      if (Math.abs(d * c - 1) < 1e-16) break;
    }
    var q = lead * h;
    return [1 - q, q];
  }
  function sf(x, nu) { return gammaPQ(nu / 2, x / 2)[1]; }
  function cdf(x, nu) { return gammaPQ(nu / 2, x / 2)[0]; }
  function pdf(x, nu) {
    if (x <= 0) return nu > 2 ? 0 : (nu === 2 ? 0.5 : Infinity);
    return Math.exp((nu / 2 - 1) * Math.log(x) - x / 2 - (nu / 2) * Math.log(2) - lgam(nu / 2));
  }
  function quantile(p, nu) {
    var lo = 0, hi = 10 * nu + 100, i, mid;
    for (i = 0; i < 200; i++) { mid = (lo + hi) / 2; if (cdf(mid, nu) < p) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var nu = Math.max(1, Math.round(v.nu)), hi = Math.max(0, v.hi), lo = Math.max(0, v.lo);
      var phi = sf(hi, nu), plo = cdf(lo, nu), q025 = quantile(0.025, nu), q975 = quantile(0.975, nu);
      var outHi = phi < 0.025, outLo = plo < 0.025;
      return { nu: nu, hi: hi, lo: lo, phi: phi, plo: plo, rhi: hi / nu, rlo: lo / nu, q025: q025, q975: q975,
        say: outHi && outLo ? "both" : outHi ? "high" : outLo ? "low" : "neither" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], nu = m.nu, k;
      var xmax = Math.max(30, Math.ceil(Math.max(nu + 5 * Math.sqrt(2 * nu), m.hi, m.lo) / 10 - 1e-9) * 10);
      var xstep = xmax <= 30 ? 5 : xmax <= 60 ? 10 : 20;
      var peak = nu > 2 ? pdf(nu - 2, nu) : 0.5;
      var ystep = peak > 0.2 ? 0.1 : peak > 0.08 ? 0.05 : peak > 0.04 ? 0.02 : 0.01;
      var ymax = nu > 2 ? Math.ceil(1.1 * peak / ystep - 1e-9) * ystep : 0.5;
      function X(x) { return XL + x / xmax * (XR - XL); }
      function Y(y) { return YB - Math.min(y, ymax) / ymax * (YB - YT); }
      function curve(a, b) {
        var pts = [], n = Math.max(2, Math.ceil(NS * (b - a) / xmax)), i, x;
        for (i = 0; i <= n; i++) {
          x = a + (b - a) * i / n;
          if (x <= 0 && nu <= 2) x = xmax / (50 * NS);
          pts.push(f(X(x)) + "," + f(Y(pdf(x, nu))));
        }
        return pts;
      }
      function area(c, a, b) {
        if (b <= a) return "";
        return '<polygon class="' + c + '" points="' + f(X(a)) + "," + f(YB) + " " + curve(a, b).join(" ") + " " +
          f(X(b)) + "," + f(YB) + '"/>';
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, (vi ? "Mật độ khi bình phương, " : "The chi-square density, ") + it("ν") + " = " +
        t.num(nu, 0), "start"));
      // the two areas, the light grey one first, then the dark tail
      out.push(area("fill-grid", 0, Math.min(m.lo, xmax)), area("fill-a", Math.min(m.hi, xmax), xmax));
      // the axes
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      for (k = 0; k * xstep <= xmax + 1e-9; k++) {
        out.push(ln("tick", X(k * xstep), YB, X(k * xstep), YB + 4), tx("num", X(k * xstep), YB + 15,
          t.num(k * xstep, 0)));
      }
      for (k = 0; k * ystep <= ymax + 1e-9; k++) {
        out.push(ln("tick", XL - 4, Y(k * ystep), XL, Y(k * ystep)), tx("num", XL - 6, Y(k * ystep) + 3.5,
          t.num(k * ystep, 2), "end"));
      }
      out.push(tx("num", XR, YB + 28, CHI2, "end"), tx("num", XL - 6, YT - 8, it("φ") + sub("ν"), "start"));
      // the density, then the percentiles as dashed lines
      out.push('<polyline class="line" points="' + curve(0, xmax).join(" ") + '"/>');
      [m.q025, m.q975].forEach(function (q) { out.push(ln("ref", X(q), YB, X(q), YT)); });
      // the two observed values, marked on the axis
      out.push('<circle class="body" cx="' + f(X(m.lo)) + '" cy="' + f(YB) + '" r="3"/>',
        '<circle class="dot-a" cx="' + f(X(m.hi)) + '" cy="' + f(YB) + '" r="3"/>');
      // the results in words
      out.push(tx("lab a", 8, 268, (vi ? "tô đậm: " : "dark: ") + it("P") + "(" + CHI2 + " ≥ " + t.num(m.hi, 1) +
        ") = " + t.num(m.phi, 3) + (vi ? "; tô nhạt: " : "; light: ") + it("P") + "(" + CHI2 + " ≤ " +
        t.num(m.lo, 1) + ") = " + t.num(m.plo, 3), "start"));
      out.push(tx("num", 8, 286, (vi ? "nét đứt: phân vị thứ 2,5 và 97,5, " : "dashed: 2.5th and 97.5th percentiles, ") +
        t.num(m.q025, 2) + (vi ? " và " : " and ") + t.num(m.q975, 2), "start"));
      return out.join("");
    },
  };
})());
