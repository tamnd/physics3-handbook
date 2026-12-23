/* F2, chapter 8, fig:cmb-three-means. Three independent values of g with their standard uncertainties, computed from
   a formula, not simulated. The weights w_i = 1/u_i^2 (eq:cmb-weights), the weighted mean and its standard uncertainty
   (eq:cmb-wmean, eq:cmb-u-wmean), the chi-square of the residuals (eq:cmb-chi2), the Birge ratio sqrt(chi^2/2)
   (eq:cmb-birge) and the chance exp(-chi^2/2) of a larger chi-square with 2 degrees of freedom. The three rows are the
   phone pendulum, the classmate's pendulum and the phone at rest, on a line from 9.65 to 9.90 m/s^2; the shaded band
   is the weighted mean +-u, the dashed line the plain mean. At the start, 9.8085 (0.0193), 9.8160 (0.0108) and 9.7790
   (0.0350) m/s^2, the figure is the still picture figs/F2/f2-08-three-means.py: 9.8118 +- 0.0091 and the plain mean
   9.8012. */
phbFigure("weighted-mean", (function () {
  var W = 400, H = 212, X0 = 162, X1 = 388, LO = 9.65, HI = 9.90;
  var ROWS = [44, 70, 96], YT = 120;
  var NAMES = { en: ["phone pendulum", "classmate's pendulum", "phone at rest"],
    vi: ["con lắc điện thoại", "con lắc của bạn", "điện thoại nằm yên"] };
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
    return ln(c, a, y, b, y) + ln(c, a, y - 4, a, y + 4) + ln(c, b, y - 4, b, y + 4);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = [v.x1, v.x2, v.x3], u = [v.u1, v.u2, v.u3], w = [], sw = 0, swx = 0, chi2 = 0, i;
      for (i = 0; i < 3; i++) { w.push(1 / (u[i] * u[i])); sw += w[i]; swx += w[i] * x[i]; }
      var wm = swx / sw;
      for (i = 0; i < 3; i++) chi2 += w[i] * (x[i] - wm) * (x[i] - wm);
      var p = Math.exp(-chi2 / 2);
      return { wm: wm, uwm: 1 / Math.sqrt(sw), pm: (x[0] + x[1] + x[2]) / 3, chi2: chi2, rb: Math.sqrt(chi2 / 2),
        p: p, s1: 100 * w[0] / sw, s2: 100 * w[1] / sw, s3: 100 * w[2] / sw, say: p >= 0.05 ? "agree" : "disagree" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", names = vi ? NAMES.vi : NAMES.en, out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Ba giá trị của " + it("g") + ", mỗi giá trị ± " + it("u")
        : "Three values of " + it("g") + ", each ± " + it("u"), "start"));
      // the band of the weighted mean, its line, and the plain mean
      var a = X(m.wm - m.uwm), b = X(m.wm + m.uwm);
      out.push('<rect class="fill-soft" x="' + f(a) + '" y="28" width="' + f(Math.max(0.5, b - a)) + '" height="' +
        f(YT - 32) + '"/>');
      out.push(ln("path", X(m.wm), 28, X(m.wm), YT - 4), ln("alt", X(m.pm), 28, X(m.pm), YT - 4));
      // the three values and their shares of the weight
      [[v.x1, v.u1, m.s1], [v.x2, v.u2, m.s2], [v.x3, v.u3, m.s3]].forEach(function (row, i) {
        var y = ROWS[i];
        out.push(tx("num", 8, y + 4, names[i] + " (" + t.num(row[2], 1) + " %)", "start"));
        out.push(bar("line", X(row[0] - row[1]), X(row[0] + row[1]), y),
          '<circle class="dot" cx="' + f(X(row[0])) + '" cy="' + y + '" r="3"/>');
      });
      out.push(ln("axis", X0, YT, X1, YT));
      for (var k = 0; k <= 5; k++) {
        var gx = LO + 0.05 * k;
        out.push(ln("tick", X(gx), YT, X(gx), YT + 4), tx("num", X(gx), YT + 15, t.num(gx, 2)));
      }
      out.push(tx("num", X1, YT + 28, "m/s²", "end"));
      out.push(tx("num", 8, YT + 15, vi ? "(phần trọng số)" : "(share of the weight)", "start"));
      // the results in words
      out.push(tx("lab a", 8, 168, (vi ? "trung bình có trọng số " : "weighted mean ") + t.num(m.wm, 4) + " ± " +
        t.num(m.uwm, 4), "start"));
      out.push(tx("num", 8, 184, (vi ? "nét đứt: trung bình thường " : "dashed: plain mean ") + t.num(m.pm, 4), "start"));
      out.push(tx("lab", 8, 202, it("χ") + "² = " + t.num(m.chi2, 2) + ", " + it("R") + sub("B") + " = " +
        t.num(m.rb, 2) + (vi ? ", xác suất " : ", chance ") + t.num(m.p, 3), "start"));
      return out.join("");
    },
  };
})());
