/* F2, chapter 10, fig:gof-line-quad. The simulated rubber cord of sec:gof-model-choice, not a measured one: ten loads
   m = 0.05 k kg (k = 1 to 10), the true law L = 200 mm + (400 mm/kg) m plus a bend, and the scatter e_i of
   figs/F2/_f2_10.py (OP_E, random.Random(10001), written out here), each length rounded to 0.1 mm, with u = 1.0 mm.
   The bend is the parabola q(m) = -100 ((m - 0.275)^2 - 0.020625) mm of OP_Q, which has no part along 1 and m, 3.0 mm
   deep at the middle against its chord; the slider multiplies it by k from 0 to 2. At k = 0 the lengths are OP_Y1,
   the spring of the opening; at k = 1, the start, they are OP_Y2, the cord: the line leaves chi^2 = 50.186 for
   nu = 8, a probability of 3.8e-8 and 3 runs where 5.2 are expected (eq:gof-runs), and the quadratic 11.348 for
   nu = 7, so that Delta chi^2 = 38.838. The fits are those of the classes Line and Poly of figs/F2/_f2_10.py, in the
   same order of sums; the rounding to 0.1 mm is toFixed(1), which gives the same lengths as round(x, 1) of Python for
   every k of the slider (no length falls on an exact half). The probability of chi^2 or more for nu = 8 is
   exp(-x/2) (1 + x/2 + (x/2)^2/2 + (x/2)^3/6), exact for an even nu. The dots are the normalized residuals of the line
   with bars of +-1, the grey band is -1 to +1, the dashed curve is the true bend k q(m) and the accent curve is the
   quadratic minus the line. */
phbFigure("gof-wrong-model", (function () {
  var W = 400, H = 300, XL = 56, XR = 386, YT = 40, YB = 208, MLO = 0, MHI = 0.55, DLO = -9, DHI = 6;
  var AT = 200, BT = 400, N = 10, X0 = 0.275;
  var E = [-1.1558034759528237, 1.465370828449941, 0.9648011578759002, 0.8994768803276403, -0.7886328602905128,
    -1.002224606653759, 1.7485336956920015, 1.9555190000202847, 0.8461276279464788, 0.11300787961214243];
  var Q = [-3.0, -1.0, 0.49999999999999983, 1.4999999999999991, 1.999999999999999, 1.999999999999999,
    1.4999999999999991, 0.49999999999999983, -0.9999999999999989, -2.9999999999999973];
  var M = [], i;
  for (i = 1; i <= N; i++) M.push(0.050 * i);
  function f(x) { return Number(x).toFixed(2); }
  function X(m) { return XL + (m - MLO) / (MHI - MLO) * (XR - XL); }
  function Y(d) { return YB - (Math.max(DLO, Math.min(DHI, d)) - DLO) / (DHI - DLO) * (YB - YT); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the weighted line with u = 1 for every point, as the class Line of figs/F2/_f2_10.py
  function line(y) {
    var w = 0, sx = 0, sy = 0, sxx = 0, sxy = 0, j;
    for (j = 0; j < N; j++) w += 1;
    for (j = 0; j < N; j++) sx += M[j];
    for (j = 0; j < N; j++) sy += y[j];
    var xm = sx / w, ym = sy / w;
    for (j = 0; j < N; j++) sxx += (M[j] - xm) * (M[j] - xm);
    for (j = 0; j < N; j++) sxy += (M[j] - xm) * (y[j] - ym);
    var b = sxy / sxx, a = ym - b * xm, res = [], c = 0;
    for (j = 0; j < N; j++) { res.push(y[j] - a - b * M[j]); c += res[j] * res[j]; }
    return { A: a, B: b, res: res, chi2: c };
  }
  // the quadratic p0 + p1 t + p2 t^2 in t = m - 0.275, by the normal equations and Gauss elimination, as Poly
  function quad(y) {
    var t = M.map(function (m) { return m - X0; }), a = [], j, k, r, p = [0, 0, 0];
    for (j = 0; j < 3; j++) {
      a.push([]);
      for (k = 0; k < 3; k++) { var s = 0; for (r = 0; r < N; r++) s += Math.pow(t[r], j + k); a[j].push(s); }
      var v = 0;
      for (r = 0; r < N; r++) v += y[r] * Math.pow(t[r], j);
      a[j].push(v);
    }
    for (j = 0; j < 3; j++) {
      var piv = j;
      for (k = j + 1; k < 3; k++) if (Math.abs(a[k][j]) > Math.abs(a[piv][j])) piv = k;
      var tmp = a[j]; a[j] = a[piv]; a[piv] = tmp;
      for (k = j + 1; k < 3; k++) {
        var g = a[k][j] / a[j][j];
        for (r = j; r < 4; r++) a[k][r] -= g * a[j][r];
      }
    }
    for (j = 2; j >= 0; j--) {
      var s2 = 0;
      for (k = j + 1; k < 3; k++) s2 += a[j][k] * p[k];
      p[j] = (a[j][3] - s2) / a[j][j];
    }
    var c = 0;
    for (r = 0; r < N; r++) { var d = y[r] - (p[0] + p[1] * t[r] + p[2] * t[r] * t[r]); c += d * d; }
    return { p: p, chi2: c, at: function (m) { var u = m - X0; return p[0] + p[1] * u + p[2] * u * u; } };
  }
  function sf8(x) { var h = x / 2; return Math.exp(-h) * (1 + h + h * h / 2 + h * h * h / 6); }
  // a small probability as 3.8 × 10⁻⁸, with the superscript digits of Unicode
  function sci(t, x) {
    if (x >= 0.001) return t.num(x, 3);
    var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
    if (m >= 9.95) { m /= 10; e += 1; }
    var sup = "⁰¹²³⁴⁵⁶⁷⁸⁹", s = String(-e), out = "⁻";
    for (var j = 0; j < s.length; j++) out += sup.charAt(Number(s.charAt(j)));
    return t.num(m, 1) + " × 10" + out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var j = Math.max(0, Math.min(20, Math.round(10 * v.k))), k = j / 10, y = [], n;
      for (n = 0; n < N; n++) y.push(Number((AT + BT * M[n] + k * Q[n] + E[n]).toFixed(1)));
      var L = line(y), P2 = quad(y), runs = 1, np = 0;
      for (n = 0; n < N; n++) if (L.res[n] > 0) np += 1;
      for (n = 1; n < N; n++) if ((L.res[n] > 0) !== (L.res[n - 1] > 0)) runs += 1;
      var P = sf8(L.chi2), out = { k: k, bend: 3 * k, A: L.A, B: L.B, chi: L.chi2, P: P, runs: runs,
        rmean: 1 + 2 * np * (N - np) / N, chiq: P2.chi2, dchi: L.chi2 - P2.chi2,
        say: j === 0 ? "straight" : P >= 0.05 ? "hidden" : "fails" };
      for (n = 0; n < N; n++) { out["y" + (n + 1)] = y[n]; out["d" + (n + 1)] = L.res[n]; }
      out.quad = P2;
      return out;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], n, s, pts = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 15, vi ? "Dây cao su mô phỏng: phần dư chuẩn hóa của đường thẳng"
        : "Simulated rubber cord: the normalized residuals of the line", "start"));
      // the band from -1 to +1 and the zero level
      out.push('<rect class="fill-grid" x="' + f(XL) + '" y="' + f(Y(1)) + '" width="' + f(XR - XL) + '" height="' +
        f(Y(-1) - Y(1)) + '"/>');
      out.push(ln("ref", XL, Y(0), XR, Y(0)));
      // the axes
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      for (n = 0; n <= 5; n++) {
        out.push(ln("tick", X(0.1 * n), YB, X(0.1 * n), YB + 4), tx("num", X(0.1 * n), YB + 15, t.num(0.1 * n, 1)));
      }
      for (n = DLO; n <= DHI; n += 3) {
        out.push(ln("tick", XL - 4, Y(n), XL, Y(n)), tx("num", XL - 6, Y(n) + 3.5, t.num(n, 0), "end"));
      }
      out.push(tx("num", XR - 36, YB + 28, it("m") + " (kg)", "start"),
        tx("num", XL + 6, YT - 6, it("d") + sub("i") + "/" + it("u"), "start"));
      // the true bend k q(m), dashed, and the quadratic minus the line, in the accent colour
      var bend = [], qd = [];
      for (n = 0; n <= 60; n++) {
        var mm = 0.03 + 0.49 * n / 60, q = -100 * ((mm - X0) * (mm - X0) - 0.020625);
        bend.push(f(X(mm)) + "," + f(Y(m.k * q)));
        qd.push(f(X(mm)) + "," + f(Y(m.quad.at(mm) - m.A - m.B * mm)));
      }
      out.push('<polyline class="alt" points="' + bend.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + qd.join(" ") + '"/>');
      // the residuals with bars of +-1
      for (n = 0; n < N; n++) {
        var d = m["d" + (n + 1)], px = X(M[n]);
        out.push(ln("muted", px, Y(d - 1), px, Y(d + 1)));
        pts.push('<circle class="dot" cx="' + f(px) + '" cy="' + f(Y(d)) + '" r="2.8"/>');
      }
      out.push(pts.join(""));
      // the results
      s = vi ? "đường thẳng: " : "line: ";
      out.push(tx("lab a", 8, 246, s + it("χ") + "² = " + t.num(m.chi, 1) + (vi ? " với " : " for ") + it("ν") +
        " = 8, " + it("P") + " = " + sci(t, m.P), "start"));
      out.push(tx("num", 8, 262, m.runs + (vi ? " loạt, kì vọng " : " runs, expected ") + t.num(m.rmean, 1) + "; " +
        (vi ? "bậc hai: " : "quadratic: ") + it("χ") + "² = " + t.num(m.chiq, 1) +
        (vi ? " với " : " for ") + it("ν") + " = 7; Δ" + it("χ") + "² = " + t.num(m.dchi, 1), "start"));
      out.push(tx("num", 8, 278, (vi ? "độ cong thật ở giữa: " : "true bend at the middle: ") + t.num(m.bend, 1) +
        " mm (" + t.num(m.k, 1) + (vi ? " lần độ cong của dây cao su)" : " times that of the cord)"), "start"));
      out.push(tx("num", 8, 294, vi ? "nét đứt: độ cong thật; đường màu: bậc hai trừ thẳng; dải xám: ±1"
        : "dashed: true bend; coloured: quadratic minus line; grey band: ±1", "start"));
      return out.join("");
    },
  };
})());
