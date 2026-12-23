/* F2, chapter 8, fig:cmb-g-methods. The sixteen values of G of data/F2/codata-g (CODATA 2018 and 2022), in units of
   1e-11 m^3 kg^-1 s^-2, with the three correlation coefficients that CODATA gives: 0.351 for NIST-82 and LANL-97, 0.134
   for HUST-05 and HUST-09, 0.068 for HUST-09 and HUST_T-18. Computed from a formula, not simulated. Each value is on
   (1) or off (0). For the values that are on, the uncertainty matrix V (with a covariance only when both values of a
   pair are on), the weights V^-1 1, the generalized weighted mean, its u = (1' V^-1 1)^(-1/2), chi^2 = r' V^-1 r of the
   residuals r, R_B = sqrt(chi^2/(n - 1)) (eq:cmb-birge) and the 95th percentile of R_B for n consistent results,
   sqrt(q/(n - 1)) with q the 0.95 quantile of the chi-square distribution with n - 1 degrees of freedom. The rows are
   grouped by method, from top to bottom as in the still picture figs/F2/f2-08-g-methods.py: fibre torsion balances in
   the dynamic mode (6) and with dynamic compensation (2), strip torsion balances (3), a cryogenic torsion balance (1),
   suspended bodies (2), a stationary body (1) and atom interferometry (1). The grey band is the CODATA value
   6.67430 +- 0.00015. With all sixteen on: 6.674300, u = 0.000038, chi^2 = 195.7 and R_B = 3.61. */
phbFigure("birge-ratio", (function () {
  // key, id, G, u; in the order of the rows; a group ends after the rows in ENDS
  var DATA = [
    ["nist82", "NIST-82", 6.67248, 0.00043], ["trd96", "TR&amp;D-96", 6.6729, 0.0005],
    ["lanl97", "LANL-97", 6.67398, 0.0007], ["hust05", "HUST-05", 6.67222, 0.00087],
    ["hust09", "HUST-09", 6.67349, 0.00018], ["hustt18", "HUST_T-18", 6.674184, 0.000078],
    ["uwash00", "UWash-00", 6.674255, 0.000092], ["husta18", "HUST_A-18", 6.674484, 0.000077],
    ["bipm01", "BIPM-01", 6.67559, 0.00027], ["msl03", "MSL-03", 6.67387, 0.00027],
    ["bipm14", "BIPM-14", 6.67554, 0.00016], ["uci14", "UCI-14", 6.67435, 0.00013],
    ["uwup02", "UWup-02", 6.67422, 0.00098], ["jila18", "JILA-18", 6.6726, 0.00025],
    ["uzur06", "UZur-06", 6.67425, 0.00012], ["lens14", "LENS-14", 6.67191, 0.00099]];
  var ENDS = [5, 7, 10, 11, 13, 14];
  var CORR = [["nist82", "lanl97", 0.351], ["hust05", "hust09", 0.134], ["hust09", "hustt18", 0.068]];
  var CODATA = 6.6743, UCODATA = 0.00015;
  var W = 400, H = 340, X0 = 76, X1 = 390, LO = 6.6708, HI = 6.6762, Y0 = 34, DY = 14.4;
  var YT = Y0 + 16 * DY + 4;

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return Math.max(X0 - 4, Math.min(X1 + 4, X0 + (x - LO) / (HI - LO) * (X1 - X0))); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function bar(c, a, b, y) {
    return ln(c, a, y, b, y) + ln(c, a, y - 3.5, a, y + 3.5) + ln(c, b, y - 3.5, b, y + 3.5);
  }

  // solve V z = b by the Cholesky factor of V (V symmetric and positive definite)
  function cholesky(V) {
    var n = V.length, L = [], i, j, k, s;
    for (i = 0; i < n; i++) L.push(new Array(n).fill(0));
    for (i = 0; i < n; i++) {
      for (j = 0; j <= i; j++) {
        s = V[i][j];
        for (k = 0; k < j; k++) s -= L[i][k] * L[j][k];
        L[i][j] = i === j ? Math.sqrt(s) : s / L[j][j];
      }
    }
    return L;
  }
  function solve(L, b) {
    var n = L.length, y = [], z = new Array(n), i, k, s;
    for (i = 0; i < n; i++) { s = b[i]; for (k = 0; k < i; k++) s -= L[i][k] * y[k]; y.push(s / L[i][i]); }
    for (i = n - 1; i >= 0; i--) { s = y[i]; for (k = i + 1; k < n; k++) s -= L[k][i] * z[k]; z[i] = s / L[i][i]; }
    return z;
  }
  // the regularized lower incomplete gamma P(a, x), by its series or its continued fraction (Numerical Recipes)
  function lngamma(x) {
    var c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2,
      -0.5395239384953e-5], y = x, tmp = x + 5.5, ser = 1.000000000190015;
    tmp -= (x + 0.5) * Math.log(tmp);
    for (var j = 0; j < 6; j++) ser += c[j] / ++y;
    return -tmp + Math.log(2.5066282746310005 * ser / x);
  }
  function gammp(a, x) {
    if (x <= 0) return 0;
    var gl = lngamma(a), n, del, sum, ap, b, c, d, h, an;
    if (x < a + 1) {
      ap = a; sum = del = 1 / a;
      for (n = 0; n < 500; n++) { ap += 1; del *= x / ap; sum += del; if (Math.abs(del) < Math.abs(sum) * 1e-15) break; }
      return sum * Math.exp(-x + a * Math.log(x) - gl);
    }
    b = x + 1 - a; c = 1e300; d = 1 / b; h = d;
    for (n = 1; n < 500; n++) {
      an = -n * (n - a); b += 2; d = an * d + b; if (Math.abs(d) < 1e-300) d = 1e-300;
      c = b + an / c; if (Math.abs(c) < 1e-300) c = 1e-300;
      d = 1 / d; del = d * c; h *= del; if (Math.abs(del - 1) < 1e-15) break;
    }
    return 1 - Math.exp(-x + a * Math.log(x) - gl) * h;
  }
  // the 0.95 quantile of the chi-square distribution with nu degrees of freedom, by bisection
  function q95(nu) {
    var lo = 0, hi = 10 * nu + 50;
    for (var i = 0; i < 200; i++) { var mid = (lo + hi) / 2; if (gammp(nu / 2, mid / 2) < 0.95) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var on = [], i, j;
      for (i = 0; i < DATA.length; i++) if (v[DATA[i][0]] >= 0.5) on.push(i);
      var n = on.length;
      if (n === 0) return { n: 0, wm: 0, uwm: 0, chi2: 0, rb: 0, rb95: 0, say: "none" };
      if (n === 1) return { n: 1, wm: DATA[on[0]][2], uwm: DATA[on[0]][3], chi2: 0, rb: 0, rb95: 0, say: "one" };
      var V = [];
      for (i = 0; i < n; i++) {
        V.push([]);
        for (j = 0; j < n; j++) V[i].push(i === j ? DATA[on[i]][3] * DATA[on[i]][3] : 0);
      }
      CORR.forEach(function (c) {
        var a = -1, b = -1;
        for (i = 0; i < n; i++) { if (DATA[on[i]][0] === c[0]) a = i; if (DATA[on[i]][0] === c[1]) b = i; }
        if (a >= 0 && b >= 0) V[a][b] = V[b][a] = c[2] * DATA[on[a]][3] * DATA[on[b]][3];
      });
      var L = cholesky(V), ones = [], x = [];
      for (i = 0; i < n; i++) { ones.push(1); x.push(DATA[on[i]][2]); }
      var w = solve(L, ones), sw = 0, swx = 0;
      for (i = 0; i < n; i++) { sw += w[i]; swx += w[i] * x[i]; }
      var wm = swx / sw, res = x.map(function (xi) { return xi - wm; }), z = solve(L, res), chi2 = 0;
      for (i = 0; i < n; i++) chi2 += res[i] * z[i];
      var rb = Math.sqrt(chi2 / (n - 1)), rb95 = Math.sqrt(q95(n - 1) / (n - 1));
      return { n: n, wm: wm, uwm: 1 / Math.sqrt(sw), chi2: chi2, rb: rb, rb95: rb95,
        say: rb <= rb95 ? "consistent" : "scatter" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(tx("lab", 8, 16, vi ? "Mười sáu giá trị của " + it("G") + ", mỗi giá trị ± " + it("u")
        : "Sixteen values of " + it("G") + ", each ± " + it("u"), "start"));
      // the band of CODATA and the weighted mean of the values that are on
      var a = X(CODATA - UCODATA), b = X(CODATA + UCODATA);
      out.push('<rect class="fill-grid" x="' + f(a) + '" y="' + f(Y0 - 10) + '" width="' + f(b - a) + '" height="' +
        f(16 * DY + 6) + '"/>');
      if (m.n > 0) out.push(ln("path", X(m.wm), Y0 - 10, X(m.wm), YT - 4));
      DATA.forEach(function (d, i) {
        var y = Y0 + i * DY, on = v[d[0]] >= 0.5;
        out.push(tx("num", 8, y + 3.5, d[1], "start"));
        out.push(bar(on ? "line" : "muted", X(d[2] - d[3]), X(d[2] + d[3]), y));
        out.push(on ? '<circle class="dot" cx="' + f(X(d[2])) + '" cy="' + f(y) + '" r="2.8"/>'
          : '<circle class="body" cx="' + f(X(d[2])) + '" cy="' + f(y) + '" r="2.4"/>');
        if (ENDS.indexOf(i) >= 0) out.push(ln("grid", 8, y + DY / 2, X1, y + DY / 2));
      });
      out.push(ln("axis", X0, YT, X1, YT));
      for (var k = 0; k <= 5; k++) {
        var gx = 6.671 + 0.001 * k;
        out.push(ln("tick", X(gx), YT, X(gx), YT + 4), tx("num", X(gx), YT + 15, t.num(gx, 3)));
      }
      out.push(tx("num", X1, YT + 28, it("G") + (vi ? " theo " : " in ") + "10<tspan class=\"sup\" dy=\"-4\">−11</tspan>" +
        '<tspan dy="4"> m</tspan><tspan class="sup" dy="-4">3</tspan><tspan dy="4"> kg</tspan>' +
        '<tspan class="sup" dy="-4">−1</tspan><tspan dy="4"> s</tspan><tspan class="sup" dy="-4">−2</tspan>' +
        '<tspan dy="4">\u200b</tspan>', "end"));
      var line = m.n === 0 ? (vi ? "không có giá trị nào được bật" : "no value is on")
        : (vi ? "trung bình có trọng số " : "weighted mean ") + t.num(m.wm, 6) + " ± " + t.num(m.uwm, 6) + ", " +
          it("n") + " = " + m.n;
      out.push(tx("lab a", 8, H - 22, line, "start"));
      if (m.n > 1) {
        out.push(tx("lab", 8, H - 6, it("R") + sub("B") + " = " + t.num(m.rb, 2) + (vi ? "; 95 % bộ nhất quán: dưới " :
          "; 95 % of consistent sets: below ") + t.num(m.rb95, 2), "start"));
      }
      return out.join("");
    },
  };
})());
