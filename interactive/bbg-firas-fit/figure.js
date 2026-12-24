/* A1, chapter 12, fig:bbg-lab-fit, moving: the 43 points of the COBE FIRAS spectrum of the microwave background
   against Planck's law at a temperature T that the reader sets, from 2.60 to 2.85 K. The points are those of
   data/Q1/cobe-firas (Fixsen and others 1996, Table 4: wavenumber in 1/cm, radiance in MJy/sr, its standard
   uncertainty in kJy/sr), as in figs/A1/a1-12-lab-fit.py. Left: the points and the curve B_nu(T). Right: log10 chi^2
   against T, with the reader's chi^2 as a dot; chi^2 = sum ((I - B_nu(T)) / sigma)^2. The best temperature is found
   as in interactive/firas-fit, by two steps of the linearized least squares from 2.725 K: 2.725015 K, chi^2 = 45.1
   for 42 degrees of freedom, the numbers of the still picture. The peak of B_nu is at x = h nu / kT = 2.8214, so at
   2.725 K at 5.344 /cm, 383.7 MJy/sr; the curve passes 383.48 MJy/sr at 5.45 /cm, where the brightest point is
   383.478. Past a few tens of microkelvin from the best value chi^2 grows by orders of magnitude, so the right
   panel is drawn in log10. */
phbFigure("bbg-firas-fit", (function () {
  var H = 6.62607015e-34, C = 299792458.0, K_B = 1.380649e-23, MJY = 1e-20, XP = 2.821439372122079;
  var RAW = [
    [2.27, 200.723, 14], [2.72, 249.508, 19], [3.18, 293.024, 25], [3.63, 327.770, 23], [4.08, 354.081, 22],
    [4.54, 372.079, 21], [4.99, 381.493, 18], [5.45, 383.478, 18], [5.90, 378.901, 16], [6.35, 368.833, 14],
    [6.81, 354.063, 13], [7.26, 336.278, 12], [7.71, 316.076, 11], [8.17, 293.924, 10], [8.62, 271.432, 11],
    [9.08, 248.239, 12], [9.53, 225.940, 14], [9.98, 204.327, 16], [10.44, 183.262, 18], [10.89, 163.830, 22],
    [11.34, 145.750, 22], [11.80, 128.835, 23], [12.25, 113.568, 23], [12.71, 99.451, 23], [13.16, 87.036, 22],
    [13.61, 75.876, 21], [14.07, 65.766, 20], [14.52, 57.008, 19], [14.97, 49.223, 19], [15.43, 42.267, 19],
    [15.88, 36.352, 21], [16.34, 31.062, 23], [16.79, 26.580, 26], [17.24, 22.644, 28], [17.70, 19.255, 30],
    [18.15, 16.391, 32], [18.61, 13.811, 33], [19.06, 11.716, 35], [19.51, 9.921, 41], [19.97, 8.364, 55],
    [20.42, 7.087, 88], [20.87, 5.801, 155], [21.33, 4.523, 282]];
  // frequency (Hz), radiance and its uncertainty (SI), wavenumber (1/cm), radiance (MJy/sr)
  var PTS = RAW.map(function (r) { return [r[0] * 100 * C, r[1] * MJY, (r[2] / 1000) * MJY, r[0], r[1]]; });
  function bnu(nu, t) {
    var x = H * nu / (K_B * t);
    return x > 700 ? 0 : 2 * H * Math.pow(nu, 3) / Math.pow(C, 2) / Math.expm1(x);
  }
  function chi2(t) {
    return PTS.reduce(function (a, p) { var z = (p[1] - bnu(p[0], t)) / p[2]; return a + z * z; }, 0);
  }
  var TB = 2.725, k;
  for (k = 0; k < 2; k++) {
    var J = PTS.map(function (p) {
      var x = H * p[0] / (K_B * TB);
      return bnu(p[0], TB) * x * Math.exp(x) / Math.expm1(x) / TB;
    });
    var A = 0, num = 0;
    PTS.forEach(function (p, i) { A += J[i] * J[i] / (p[2] * p[2]); });
    PTS.forEach(function (p, i) { num += J[i] * (p[1] - bnu(p[0], TB)) / (p[2] * p[2]); });
    TB += num / A;
  }
  var CMIN = chi2(TB);
  var W = 400, HT = 236, TOP = 24, BOT = 192;
  var L = { x0: 46, x1: 222, a: 0, b: 22, y0: 0, y1: 420 }, R = { x0: 274, x1: 392, a: 2.6, b: 2.85, y0: 1, y1: 9 };
  var SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹" };
  function f(x) { return Number(x).toFixed(2); }
  // chi^2 as "49.2", or "2.4 × 10⁸" past 10 000; vi puts a decimal comma
  function big(x, vi) {
    var s;
    if (x < 1e4) s = x.toFixed(1);
    else {
      var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
      if (Number(m.toFixed(1)) >= 10) { m /= 10; e += 1; }
      s = m.toFixed(1) + " × 10" + String(e).split("").map(function (c) { return SUP[c]; }).join("");
    }
    return vi ? s.replace(".", ",") : s;
  }
  function px(P, v) { return P.x0 + (P.x1 - P.x0) * (v - P.a) / (P.b - P.a); }
  function py(P, v) { return BOT - (BOT - TOP) * (v - P.y0) / (P.y1 - P.y0); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function frame(P, xt, yt, xl, yl, dx, dy) {
    var o = [ln("axis", P.x0, BOT, P.x1, BOT), ln("axis", P.x0, BOT, P.x0, TOP)];
    xt.forEach(function (v) { o.push(ln("tick", px(P, v), BOT, px(P, v), BOT + 3), tx("num", px(P, v), BOT + 13, dx(v))); });
    yt.forEach(function (v) {
      o.push(ln("tick", P.x0 - 3, py(P, v), P.x0, py(P, v)), tx("num", P.x0 - 5, py(P, v) + 3.5, dy(v), "end"));
    });
    o.push(tx("lab", P.x1, BOT + 28, xl, "end"), tx("lab", P.x0 - 4, TOP - 10, yl, "start"));
    return o;
  }
  // the log10 chi^2 curve: an even grid over the slider, and a fine one near the best value, where it dips
  var CURVE = null;
  function curve() {
    if (CURVE) return CURVE;
    var ts = [], i;
    for (i = 0; i <= 250; i++) ts.push(2.6 + 0.001 * i);
    for (i = -40; i <= 40; i++) ts.push(TB + 2e-5 * i * Math.abs(i) / 40);
    ts.sort(function (a, b) { return a - b; });
    CURVE = '<polyline class="path" points="' + ts.map(function (t) {
      return f(px(R, t)) + "," + f(py(R, Math.log10(chi2(t))));
    }).join(" ") + '"/>';
    return CURVE;
  }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var t = v.T, c = chi2(t), kp = XP * K_B * t / (H * C) / 100;
      return {
        T: t, chi2: c, dchi: c - CMIN, tbest: TB, cmin: CMIN, kpeak: kp, ipeak: bnu(XP * K_B * t / H, t) / MJY,
        i545: bnu(545 * C, t) / MJY,
        T_en: t.toFixed(4), T_vi: t.toFixed(4).replace(".", ","), c_en: big(c, false), c_vi: big(c, true),
        say: c - CMIN < 10 ? "best" : t < TB ? "cold" : "hot",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var n0 = function (q) { return t.num(q, 0); };
      // the spectrum
      out = out.concat(frame(L, [0, 5, 10, 15, 20], [0, 100, 200, 300, 400],
        "1/" + it("λ") + " (cm" + '<tspan class="sup" dy="-4">−1</tspan><tspan dy="4">)</tspan>',
        it("I") + '<tspan class="sub" dy="3">ν</tspan><tspan dy="-3"> (MJy/sr)</tspan>', n0, n0));
      var pts = [], x;
      for (k = 0; k <= 220; k++) {
        x = 0.05 + 21.95 * k / 220;
        pts.push(f(px(L, x)) + "," + f(py(L, bnu(x * 100 * C, m.T) / MJY)));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      PTS.forEach(function (p) { out.push('<circle class="dot" cx="' + f(px(L, p[3])) + '" cy="' + f(py(L, p[4])) + '" r="1.8"/>'); });
      out.push(tx("num", px(L, 21.5), py(L, 395), it("T") + " = " + t.num(m.T, 4) + " K", "end"));
      out.push(tx("num", px(L, 21.5), py(L, 350), it("χ") + '<tspan class="sup" dy="-4">2</tspan><tspan dy="4"> = ' +
        m[vi ? "c_vi" : "c_en"] + "</tspan>", "end"));
      // log10 chi^2 against T
      out = out.concat(frame(R, [2.6, 2.7, 2.8], [2, 4, 6, 8], it("T") + " (K)",
        "log" + '<tspan class="sub" dy="3">10</tspan><tspan dy="-3"> </tspan>' + it("χ") +
          '<tspan class="sup" dy="-4">2</tspan>', function (q) { return t.num(q, 1); }, n0));
      out.push(curve());
      out.push(tx("num", px(R, TB) + 4, py(R, Math.log10(CMIN)) + 4, t.num(CMIN, 1), "start"));
      out.push('<circle class="dot-a" cx="' + f(px(R, v.T)) + '" cy="' + f(py(R, Math.log10(m.chi2))) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
