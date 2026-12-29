/* F7, chapter 1, fig:rdp-stars, moving: dating the catalogue by precession from the stars within a latitude b of the
   ecliptic, in the model of the still program figs/F7/f7-01-stars.py and of Section 3. The 21 bright stars of
   data/F7/almagest-stars (Peters and Knobel 1915, Catalogue I; the Bright Star Catalogue; the precession of Capitaine
   and others 2003): name, Ptolemy's longitude and latitude, the longitude for the equinox of J2000 with the star moved
   back to AD 137.5, and the error of Ptolemy's longitude at the epoch AD 137.5, all in degrees. A star is used when
   Ptolemy's latitude is less than b in size. The model gives the number of stars, the mean shift D = lambda_2000 -
   lambda_P, its standard error, the year 2000 - D / p with the mean rate p = 50.08 seconds of arc a year from AD
   137.5 to 2000 (Section 3), the standard error in years, and the mean error at the epoch. Filled dots: the stars
   used; hollow dots: the others. The accent line is the mean error of the stars used. At the start value b = 15 the
   stars used are the 15 of Section 3 and the picture is the still picture. */
phbFigure("rdp-dating", (function () {
  var W = 640, H = 310, X0 = 60, X1 = 480, YT = 16, YB = 262, P = 50.08;
  var STARS = [
    ["Hamal", 10.667, 10.000, 37.595, -1.052], ["Aldebaran", 42.667, -5.167, 69.771, -1.186],
    ["Elnath", 55.667, 5.000, 82.569, -0.994], ["Sirius", 77.667, -39.167, 104.367, -0.841],
    ["Castor", 83.333, 9.667, 110.321, -1.061], ["Pollux", 86.667, 6.250, 113.533, -0.944],
    ["Procyon", 89.167, -16.167, 116.065, -1.019], ["Regulus", 122.500, 0.167, 149.950, -1.538],
    ["Denebola", 144.500, 11.833, 171.834, -1.369], ["Spica", 176.667, -2.000, 203.856, -1.286],
    ["Arcturus", 177.000, 31.500, 204.381, -1.331], ["Zubenelgenubi", 198.000, 0.667, 225.125, -1.213],
    ["Zubeneschamali", 202.167, 8.833, 229.418, -1.316], ["Acrab", 216.333, 1.333, 243.191, -0.945],
    ["Antares", 222.667, -4.000, 249.766, -1.195], ["Vega", 257.333, 62.000, 285.056, -1.937],
    ["Sadalsuud", 296.500, 8.833, 323.386, -1.006], ["Deneb Algedi", 296.333, -2.000, 323.465, -1.213],
    ["Sadalmelik", 306.333, 11.000, 333.344, -1.142], ["Fomalhaut", 307.000, -20.333, 333.730, -0.734],
    ["Deneb", 309.167, 60.000, 335.325, -0.637]];
  var PRED_A = -1.003;    // the catalogue of Hipparchus moved by 2 degrees 40 minutes, Section 3
  // the names that the still writes, and where the words sit
  var NAMES = {Vega: [8, 4, "start"], Deneb: [0, -8, "middle"], Regulus: [0, 16, "middle"]};

  function f(x) { return Number(x).toFixed(2); }
  function X(l) { return X0 + l / 360 * (X1 - X0); }
  function Y(e) { return YB - (e + 2.2) / 2.4 * (YB - YT); }
  function ln(c, x1, y1, x2, y2, st) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (st ? ' style="' + st + '"' : "") + "/>";
  }
  function tx(c, x, y, s, a) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s +
      "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function used(s, b) { return Math.abs(s[2]) < b; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var D = [], E = [], hi = 0, i, s;
      for (i = 0; i < STARS.length; i++) {
        s = STARS[i];
        if (!used(s, v.b)) continue;
        D.push(s[3] - s[1]);
        E.push(s[4]);
        if (Math.abs(s[2]) > 15) hi += 1;
      }
      var n = D.length, md = 0, me = 0, ss = 0;
      for (i = 0; i < n; i++) { md += D[i] / n; me += E[i] / n; }
      for (i = 0; i < n; i++) ss += (D[i] - md) * (D[i] - md);
      var se = Math.sqrt(ss / (n - 1)) / Math.sqrt(n);
      return { n: n, D: md, se: se, yr: 2000 - md * 3600 / P, syr: se * 3600 / P, me: me, hi: hi,
               say: hi > 0 ? "high" : n === 15 ? "table" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(ln("axis", X0, YB, X1 + 10, YB), ln("axis", X0, YB, X0, YT - 6));
      [0, 90, 180, 270, 360].forEach(function (l) {
        out.push(ln("tick", X(l), YB, X(l), YB + 4), tx("num", X(l), YB + 17, String(l)));
      });
      [-2, -1.5, -1, -0.5, 0].forEach(function (e) {
        out.push(ln("tick", X0 - 4, Y(e), X0, Y(e)), tx("num", X0 - 7, Y(e) + 4, t.num(e, e === 0 ? 0 : 1).replace("-", "−"), "end"));
      });
      out.push(tx("lab", (X0 + X1) / 2, YB + 36, '<tspan class="it">λ</tspan><tspan class="sub" dy="3">P</tspan><tspan dy="-3"> (°)</tspan>'));
      out.push(tx("lab", X0 + 8, YT + 2, 'Δ<tspan class="it">λ</tspan> (°)', "start"));
      out.push(ln("muted", X(0), Y(0), X(360), Y(0)), tx("lab", X(360) + 4, Y(0) + 4,
        vi ? "thực, năm 137,5" : "true at AD 137.5", "start"));
      out.push(ln("alt", X(0), Y(PRED_A), X(360), Y(PRED_A)), tx("lab", X(360) + 4, Y(PRED_A) + 4,
        "Hipparchus + 2°40′", "start"));
      out.push(ln("path", X(0), Y(m.me), X(360), Y(m.me)), tx("lab a", X(360) + 4, Math.max(Y(m.me) + 4, Y(PRED_A) + 17),
        vi ? "trung bình của " + m.n + " sao" : "mean of " + m.n, "start"));
      STARS.forEach(function (s) {
        var x = X(s[1]), y = Y(s[4]);
        out.push(used(s, v.b) ? circ("dot", x, y, 3.4) : '<circle class="body" style="stroke-width:1.2" cx="' + f(x) +
          '" cy="' + f(y) + '" r="3"/>');
        var k = NAMES[s[0]];
        if (k) out.push(tx("lab", x + k[0], y + k[1], s[0], k[2]));
      });
      return out.join("");
    },
  };
})());
