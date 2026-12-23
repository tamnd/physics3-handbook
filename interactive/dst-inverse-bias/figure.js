/* A1, chapter 6, fig:dst-inverse-bias. The distance 1/varpi from a parallax with a normal error, as
   figs/A1/a1-06-inverse-bias.py with r_density of figs/A1/_a1_06.py: a star at 1 kpc, so its true parallax is
   varpi_0 = 1 mas, measured with the standard deviation sigma = f varpi_0. The reader sets the relative error f in
   percent. Panel (a) is the normal curve of the measured parallax in mas, with the band of one standard deviation on
   each side, 1 - f to 1 + f mas, and the part below zero shaded grey: those parallaxes give no distance. Panel (b) is
   the curve of the distance r = 1/varpi in kpc, N(1/r; 1, f)/r^2, with the same band carried over, from 1/(1 + f) to
   1/(1 - f) kpc, the part beyond 2 kpc shaded grey, the true distance dashed and the peak as a dot. Each curve is
   scaled to its own peak, as the still has no scale of the height. The peak of (b) is where N(p; 1, f) p^2 is largest
   in p = 1/r: p^2 - p - 2 f^2 = 0, so r = 2/(1 + sqrt(1 + 8 f^2)). The share of distances beyond 2 kpc is
   Phi(-0.5/f) - Phi(-1/f), the parallaxes between 0 and 0.5 mas, and the share of negative parallaxes is Phi(-1/f),
   with the normal integral Phi from the erfc of Numerical Recipes (relative error below 1.2e-7). The mean of 1/varpi
   by the series of sec:dst-gaia is (1 + f^2) kpc; the series goes on as 1 + f^2 + 3 f^4 + ..., and the figure says
   that it fails once the next term 3 f^4 is more than a tenth of f^2, above f = 18.3 percent. At the start value,
   f = 30 percent, the figure is the still: the band runs from 0.77 to 1.43 kpc and the peak is at 0.87 kpc. */
phbFigure("dst-inverse-bias", (function () {
  var W = 600, H = 270;
  var YB = 220, HT = 150;                       // the axis line; the height of each peak above it
  var AL = 38, A0 = -0.6, A1 = 2.1, SA = 80;    // panel (a): the left end, the range in mas, px per mas
  var BL = 330, B0 = 0.3, B1 = 3.1, SB = 90;    // panel (b): the left end, the range in kpc, px per kpc
  function XA(p) { return AL + (p - A0) * SA; }
  function XB(r) { return BL + (r - B0) * SB; }

  // the complementary error function (Numerical Recipes, erfcc), relative error below 1.2e-7
  function erfc(x) {
    var z = Math.abs(x), t = 1 / (1 + 0.5 * z);
    var r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 +
      t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 +
      t * 0.17087277)))))))));
    return x >= 0 ? r : 2 - r;
  }
  function Phi(x) { return 0.5 * erfc(-x / Math.SQRT2); }   // the normal integral up to x

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, closed) {
    return "<" + (closed ? "polygon" : "polyline") + ' class="' + c + '" points="' +
      pts.map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = v.f / 100;
      var neg = 100 * Phi(-1 / f), below = 100 * Phi(-0.5 / f);
      return {
        lo: 1 / (1 + f), hi: 1 / (1 - f), peak: 2 / (1 + Math.sqrt(1 + 8 * f * f)), mean: 1 + f * f,
        tail: below - neg, neg: neg, below: below,
        say: 30 * v.f * v.f > 10000 ? "tail" : "series",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = v.f / 100, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, p, r;

      // (a) the measured parallax: the normal curve scaled to its peak
      function ga(p) { var z = (p - 1) / f; return Math.exp(-z * z / 2); }
      function YA(p) { return YB - HT * ga(p); }
      function curveA(a, b, n) { var q = []; for (var k = 0; k <= n; k++) { var x = a + (b - a) * k / n; q.push([XA(x), YA(x)]); } return q; }
      for (i = -0.5; i <= 2; i += 0.5) out.push(ln("grid", XA(i), YB, XA(i), YB - 165));
      out.push(poly("fill-soft", [[XA(1 - f), YB]].concat(curveA(1 - f, 1 + f, 80), [[XA(1 + f), YB]]), true));
      if (Phi(-1 / f) > 1e-6) out.push(poly("fill-grid", [[XA(A0), YB]].concat(curveA(A0, 0, 60), [[XA(0), YB]]), true));
      out.push(poly("path", curveA(A0, A1, 540)));
      out.push(ln("axis", XA(A0), YB, XA(A1) + 6, YB), ln("axis", XA(0), YB, XA(0), YB - 172));
      for (i = -0.5; i <= 2; i += 0.5) out.push(ln("tick", XA(i), YB, XA(i), YB + 4), tx("num", XA(i), YB + 15, t.num(i, i % 1 ? 1 : 0)));
      out.push(tx("lab", XA(0.75), YB + 34, it("ϖ") + " (mas)"));
      out.push(tx("lab", XA(0.75), 20, vi ? "thị sai đo được" : "measured parallax"));
      if (m.neg >= 0.5) out.push(tx("lab", XA(0) - 5, YB - 50, vi ? "không cho" : "no", "end"),
        tx("lab", XA(0) - 5, YB - 37, vi ? "khoảng cách" : "distance", "end"));

      // (b) the distance 1/varpi: N(1/r; 1, f)/r^2 scaled to its peak
      function gb(r) { var z = (1 / r - 1) / f; return Math.exp(-z * z / 2) / (r * r); }
      var gpk = gb(m.peak);
      function YBb(r) { return YB - HT * gb(r) / gpk; }
      // the points: an even grid of the panel, and a fine grid in 1/r about the true parallax for a narrow curve
      var rs = [];
      for (i = 0; i <= 560; i++) rs.push(B0 + (B1 - B0) * i / 560);
      for (i = -400; i <= 400; i++) { p = 1 + 8 * f * i / 400; if (p > 1 / B1 && p < 1 / B0) rs.push(1 / p); }
      rs.sort(function (a, b) { return a - b; });
      function curveB(a, b) {
        var q = [[XB(a), YBb(a)]];
        rs.forEach(function (x) { if (x > a && x < b) q.push([XB(x), YBb(x)]); });
        q.push([XB(b), YBb(b)]);
        return q;
      }
      for (i = 0.5; i <= 3; i += 0.5) out.push(ln("grid", XB(i), YB, XB(i), YB - 165));
      out.push(poly("fill-soft", [[XB(m.lo), YB]].concat(curveB(m.lo, m.hi), [[XB(m.hi), YB]]), true));
      out.push(poly("fill-grid", [[XB(2), YB]].concat(curveB(2, B1), [[XB(B1), YB]]), true));
      out.push(poly("path", curveB(B0, B1)));
      out.push(ln("ref", XB(1), YB, XB(1), YB - 168));
      out.push(tx("lab", XB(1) + 4, YB - 172, vi ? "khoảng cách thật" : "true distance", "start"));
      out.push('<circle class="dot-a" cx="' + f2(XB(m.peak)) + '" cy="' + f2(YB - HT) + '" r="3"/>');
      out.push(tx("lab", XB(m.peak) - 7, YB - HT + 4, vi ? "đỉnh" : "peak", "end"));
      out.push(tx("lab", XB(2.55), YB - 52, vi ? "xa hơn 2 kpc" : "beyond 2 kpc"));
      out.push(tx("lab", XB(2.55), YB - 39, t.num(m.tail, 2) + "%"));
      out.push(ln("axis", XB(B0), YB, XB(B1) + 6, YB), ln("axis", XB(B0), YB, XB(B0), YB - 172));
      for (i = 0.5; i <= 3; i += 0.5) out.push(ln("tick", XB(i), YB, XB(i), YB + 4), tx("num", XB(i), YB + 15, t.num(i, i % 1 ? 1 : 0)));
      out.push(tx("lab", XB(1.7), YB + 34, it("d") + " = 1/" + it("ϖ") + " (kpc)"));
      out.push(tx("lab", XB(1.7), 20, vi ? "khoảng cách suy ra" : "distance that follows"));
      return out.join("");
    },
  };
})());
