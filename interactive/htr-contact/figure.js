/* T1, chapter 5, fig:htr-contact. Two thick bodies touch at x = 0. The contact temperature is the mean weighted with
   b = sqrt(k rho c) (eq:htr-contact). On each side T = Tc + (Ti - Tc) erf(|x| / sqrt(4 D t)) with D = k/(rho c), drawn
   after 0.1, 1 and 3 s as in the still program figs/T1/t1-05-contact.py, which has skin at 33 °C on steel and on oak at
   20 °C. The reader sets the two materials by a number from 1 to 8 and the two temperatures. */
phbFigure("htr-contact", (function () {
  // name in English and in Vietnamese, k in W/(m K), density in kg/m^3, specific heat capacity in J/(kg K)
  var MAT = [["skin", "da", 0.37, 1109, 3391], ["foam", "xốp", 0.027, 55, 1210], ["cork", "bần", 0.039, 120, 1800],
    ["oak", "gỗ sồi", 0.17, 545, 2385], ["concrete", "bê tông", 1.4, 2300, 880],
    ["stainless steel", "thép không gỉ", 14.9, 7900, 477], ["aluminium", "nhôm", 237, 2702, 903],
    ["copper", "đồng", 401, 8933, 385]];
  var TIMES = [[0.1, "path"], [1, "line"], [3, "alt"]];
  var W = 380, H = 236, GX0 = 42, GX1 = 368, YB = 194, YT = 28, XM = 3;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function erf(x) {
    // Abramowitz and Stegun 7.1.26, good to 1.5e-7 for x >= 0
    var u = 1 / (1 + 0.3275911 * x);
    return 1 - u * (0.254829592 + u * (-0.284496736 + u * (1.421413741 + u * (-1.453152027 + u * 1.061405429)))) *
      Math.exp(-x * x);
  }
  function b(m) { return Math.sqrt(m[2] * m[3] * m[4]); }
  function X(x) { return GX0 + (GX1 - GX0) * (x + XM) / (2 * XM); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b1 = b(MAT[v.m1 - 1]), b2 = b(MAT[v.m2 - 1]), say;
      if (v.T1 === v.T2) say = "level";
      else if (v.m1 === v.m2) say = "same";
      else say = b1 > b2 ? "left" : "right";
      return { tc: (b1 * v.T1 + b2 * v.T2) / (b1 + b2), b1: b1, b2: b2, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var lo = Math.min(v.T1, v.T2) - 2, hi = Math.max(v.T1, v.T2) + 2, step, k, i;
      if (hi - lo < 10) { lo -= 3; hi += 3; }
      step = hi - lo > 80 ? 20 : hi - lo > 30 ? 10 : hi - lo > 12 ? 5 : 2;
      function Y(T) { return YB - (YB - YT) * (T - lo) / (hi - lo); }
      function side(mat, T, sign, s) {
        var pts = [], j, x, a = 1000 * Math.sqrt(4 * mat[2] / (mat[3] * mat[4]) * s);
        for (j = 0; j <= 90; j++) {
          x = XM * j / 90;
          pts.push(f(X(sign * x)) + "," + f(Y(m.tc + (T - m.tc) * erf(x / a))));
        }
        return pts;
      }
      out.push('<rect class="fill-grid" x="' + f(X(0)) + '" y="' + YT + '" width="' + f(GX1 - X(0)) + '" height="' +
        (YB - YT) + '"/>');
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 8), ln("axis", X(0), YB, X(0), YT));
      for (k = -XM; k <= XM; k++) out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      for (k = step * Math.ceil(lo / step); k <= hi; k += step) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      for (i = 0; i < TIMES.length; i++) {
        out.push('<polyline class="' + TIMES[i][1] + '" points="' +
          side(MAT[v.m1 - 1], v.T1, -1, TIMES[i][0]).reverse().concat(side(MAT[v.m2 - 1], v.T2, 1, TIMES[i][0])).join(" ") +
          '"/>');
        out.push(ln(TIMES[i][1], GX0 + 150 + 62 * i, 12, GX0 + 172 + 62 * i, 12));
        out.push(tx("lab", GX0 + 176 + 62 * i, 16, t.num(TIMES[i][0], i ? 0 : 1) + " s", "start"));
      }
      out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(m.tc)) + '" r="3.4"/>');
      out.push(tx("lab", GX0 - 6, YT - 14, '<tspan class="it">T</tspan> (°C)', "start"));
      out.push(tx("lab", GX1, YB + 30, '<tspan class="it">x</tspan> (mm)', "end"));
      out.push(tx("lab", X(-1.5), YB + 30, MAT[v.m1 - 1][vi]), tx("lab", X(1.5), YB + 30, MAT[v.m2 - 1][vi]));
      return out.join("");
    },
  };
})());
