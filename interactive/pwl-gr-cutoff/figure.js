/* F1, chapter 9, fig:pwl-b-cutoff. The b-value by the maximum likelihood, eq:pwl-b-mle, from the earthquakes of
   magnitude M_c or more of the five years of data/F1/usgs-comcat, against M_c from 4.0 to 7.0 in tenths, as
   figs/F1/f1-09-b-cutoff.py, with the bars of plus and minus the standard uncertainty b/sqrt(n). The reader sets M_c.
   The dot of that M_c is in the accent, with its b-value below it, and the readouts give the number n of the
   earthquakes, their mean magnitude and b with its uncertainty, as b_mle() of figs/F1/_f1_09.py: the magnitudes are
   in classes of 0.1, so the lower edge of the lowest class is M_c - 0.05. At the start value, 5.5, the graph is the
   still picture. */
phbFigure("pwl-gr-cutoff", (function () {
  var W = 340, H = 236, X0 = 44, X1 = 330, Y0 = 200, Y1 = 26, XR = [3.85, 7.15], YR = [0.6, 1.6];
  // the number of earthquakes of each magnitude class, 4.0 to 8.2, the five years 2019 to 2023 together
  var COUNT = [3526, 5850, 8404, 10148, 10748, 9746, 7967, 4565, 3321, 3668, 2215, 1637, 1149, 833, 629, 541, 379,
    327, 236, 197, 155, 131, 81, 78, 50, 30, 36, 26, 19, 23, 18, 12, 5, 9, 3, 5, 7, 3, 2, 0, 1, 2, 1];

  // n, the mean magnitude, b and its standard uncertainty from the classes of k/10 and more
  function bmle(k) {
    var n = 0, s = 0, i;
    for (i = k - 40; i < COUNT.length; i++) { n += COUNT[i]; s += COUNT[i] * (40 + i) / 10; }
    var mean = s / n, b = Math.LOG10E / (mean - (k / 10 - 0.05));
    return [n, mean, b, b / Math.sqrt(n)];
  }
  var ALL = [];
  for (var k = 40; k <= 70; k++) ALL.push([k / 10].concat(bmle(k)));

  function f(x) { return Number(x).toFixed(2); }
  function X(m) { return X0 + (m - XR[0]) / (XR[1] - XR[0]) * (X1 - X0); }
  function Y(b) { return Y0 - (b - YR[0]) / (YR[1] - YR[0]) * (Y0 - Y1); }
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.mc * 10), r = bmle(k);
      return { mc: k / 10, n: r[0], mean: r[1], b: r[2], u: r[3],
        say: k < 45 ? "incomplete" : k < 52 ? "unsteady" : k <= 67 ? "steady" : "few" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [4, 5, 6, 7].forEach(function (x) {
        out.push(ln("grid", X(x), Y0, X(x), Y1), ln("tick", X(x), Y0, X(x), Y0 + 4));
        out.push(tx("num", X(x), Y0 + 15, String(x)));
      });
      [0.6, 0.8, 1.0, 1.2, 1.4, 1.6].forEach(function (y) {
        out.push(ln("grid", X0, Y(y), X1, Y(y)), ln("tick", X0 - 4, Y(y), X0, Y(y)));
        out.push(tx("num", X0 - 7, Y(y) + 3.5, t.num(y, 1), "end"));
      });
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1));
      out.push(tx("lab", X1, Y0 + 31, it("M") + '<tspan class="sub" dy="3">c</tspan>', "end"));
      out.push(tx("lab", X0 + 4, Y1 - 10, it("b"), "start"));
      ALL.forEach(function (r) {
        var c = Math.abs(r[0] - m.mc) < 1e-9;
        out.push(ln(c ? "path" : "line", X(r[0]), Y(r[3] - r[4]), X(r[0]), Y(r[3] + r[4]), "stroke-width:.8"));
        out.push(circle(c ? "dot-a" : "dot", X(r[0]), Y(r[3]), 2.2));
      });
      // the value of b in the accent: below the dot as in the still, or the first place that is clear of the dots
      // and bars (the label is about 24 by 11 px)
      var x = X(m.mc), y = Y(m.b), lo = Y(m.b - m.u), hi = Y(m.b + m.u);
      var spots = [[x, y + 22], [x, lo + 13], [x + 18, y + 4], [x - 18, y + 4], [x, hi - 6]];
      [26, 36, 46].forEach(function (d) { spots.push([x + d, y + 4], [x - d, y + 4], [x, lo + d - 10], [x, hi - d + 6]); });
      function hits(s) {
        return ALL.filter(function (r) {
          var rx = X(r[0]), top = Y(r[3] + r[4]) - 3, bot = Y(r[3] - r[4]) + 3;
          return !(rx < s[0] - 15 || rx > s[0] + 15 || bot < s[1] - 11 || top > s[1] + 3);
        }).length + (s[1] > Y0 - 3 || s[1] < Y1 + 9 || s[0] > X1 - 12 || s[0] < X0 + 14 ? 99 : 0);
      }
      var s0 = spots.reduce(function (best, s) { return hits(s) < hits(best) ? s : best; }, spots[0]);
      out.push(tx("lab a", s0[0], s0[1], t.num(m.b, 2)));
      return out.join("");
    },
  };
})());
