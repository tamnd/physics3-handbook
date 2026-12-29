/* R1, chapter 9, fig:cld-peaks, moving: one region of the CMS spectrum of fig:cld-opening, from
   data/R1/cms-dimuons/extract/masses.csv [mccauley2017], in bins whose width the reader chooses, with the fit of
   figs/R1/r1-09-peaks.py scaled to that width. The reader chooses the peak (0 the J/psi, 1 the Upsilon states, 2 the
   Z) and the width of the bins (0 to 5, from narrow to wide).

   DATA holds the counts in fine bins, made by a script that reads the CSV and runs numpy.histogram: the J/psi from
   2.7995 to 3.3995 GeV in 600 bins of 1 MeV (8631 events), the Upsilon states from 8.595 to 10.995 GeV in 240 bins of
   10 MeV (13 193 events), and the Z from 78.975 to 102.975 GeV in 480 bins of 0.05 GeV (5280 events). The edges lie
   half a fine bin off the round values because the file gives each mass to 4 significant figures. The wide bins
   join 1, 2, 5, 10, 20 or 50 fine bins of the J/psi, 1, 2, 4, 8, 12 or 24 of the Upsilon states, and 1, 2, 5, 10, 30
   or 60 of the Z. FIT holds the fitted bell curves on a straight background of r1-09-peaks.py as counts per GeV:
   the amplitudes and the background there, divided by the width of its bins (10 MeV, 40 MeV and 0.5 GeV). The ticks
   up from the axis mark the masses of pdg-masses [navas2024]. The readouts are the width of a bin, the number of bins,
   the tallest bin, and the fit at the centre of the first peak. The start is the J/psi in bins of 10 MeV, as in the
   still figure. */
phbFigure("cld-peaks", (function () {
  var W = 460, H = 300, X0 = 60, X1 = 430, Y0 = 200, Y1 = 40;
  var DATA = [
    [5,1,6,2,5,5,1,3,4,3,6,6,4,4,2,8,6,3,3,3,3,6,6,3,7,1,2,4,5,4,2,2,2,1,3,3,5,0,4,3,3,5,2,4,4,9,3,3,9,5,3,3,4,1,3,4,4,5,5,5,6,4,4,5,3,6,2,3,0,7,5,4,4,5,8,5,5,8,7,6,5,5,5,2,11,3,3,3,5,3,6,4,5,2,5,2,7,1,1,3,7,4,5,5,5,5,4,4,4,3,5,2,6,4,5,1,5,8,1,4,7,2,2,1,6,9,3,3,7,4,5,4,4,3,5,4,6,3,4,1,5,8,8,4,4,2,2,5,6,6,5,3,4,6,3,7,5,2,2,5,2,4,4,2,5,8,8,3,2,6,4,5,8,5,6,3,4,1,2,5,2,9,6,4,5,5,8,0,2,5,9,6,2,8,9,5,5,4,5,11,4,5,9,8,9,8,11,5,16,5,4,12,10,4,10,15,12,11,9,15,8,10,11,12,10,9,20,16,17,17,18,19,15,20,15,13,19,21,11,20,29,25,33,27,23,20,21,27,28,26,45,31,45,29,39,29,29,45,47,35,44,57,49,52,56,38,55,65,50,57,59,71,73,75,89,89,77,75,73,97,88,81,88,81,92,95,90,91,77,91,106,91,97,91,105,122,88,80,88,103,68,112,102,83,77,80,78,86,79,66,79,71,74,63,76,82,69,60,60,65,65,49,57,57,60,42,46,44,45,34,47,35,32,29,30,36,37,27,26,35,20,21,28,19,23,19,17,25,20,19,27,22,17,12,14,14,11,12,11,14,27,14,17,8,16,6,6,6,8,11,12,9,7,7,5,9,10,3,5,6,3,6,8,5,4,4,8,8,5,4,9,5,0,2,5,4,4,4,8,5,3,4,5,2,2,4,3,6,6,8,2,1,6,3,5,5,2,5,5,1,5,4,0,3,2,3,4,0,4,1,1,4,4,1,2,3,1,5,1,5,1,2,1,1,2,2,1,3,3,2,1,2,1,0,1,4,3,3,2,3,3,4,2,4,1,7,3,1,3,4,1,4,2,1,3,2,3,5,4,2,1,1,5,0,0,1,5,3,3,3,3,4,2,2,0,3,2,2,3,4,1,4,1,4,2,3,4,2,4,1,2,3,1,4,4,0,2,3,3,0,2,1,3,2,3,1,2,3,4,2,0,6,1,1,2,0,1,3,2,0,3,3,3,2,2,3,0,0,2,3,3,2,0,3,0,0,3,4,2,2,0,2,3,2,4,2,1,3,0,0,2,3,2,0,2,3,3,0,2,1,2,3,2,4,3,2,2,0,4,1,3,1,3,0,5,3,0,2,1,3],
    [21,34,15,23,28,25,22,22,26,23,27,20,33,13,19,26,35,22,24,20,27,26,25,27,22,31,26,29,29,23,35,26,24,32,29,32,27,29,36,34,27,23,31,21,33,35,35,30,37,39,28,39,41,29,30,47,33,33,47,47,37,53,40,41,39,52,50,54,56,63,53,59,60,71,80,71,99,111,108,131,118,118,143,128,117,145,139,158,117,121,113,108,107,86,82,84,75,81,67,73,75,50,60,49,45,51,48,40,44,44,49,48,36,54,48,46,43,41,56,51,38,50,41,55,41,58,52,53,54,43,58,66,63,59,69,63,71,84,61,80,75,71,86,71,79,69,79,59,68,68,75,63,45,67,68,59,57,59,69,52,56,55,62,67,71,60,62,66,64,66,69,61,62,79,78,70,82,55,85,57,66,78,52,67,55,67,63,63,65,34,64,49,49,38,43,48,50,53,58,41,50,56,55,39,47,61,69,50,49,49,52,48,44,55,49,53,49,52,52,51,59,44,46,48,49,51,50,55,61,57,49,61,46,57,53,40,47,56,47,41],
    [1,0,1,5,4,2,3,4,1,3,0,1,2,5,2,1,2,3,3,2,2,1,1,0,3,5,2,4,5,3,3,5,5,4,3,2,6,3,1,2,7,2,3,2,4,0,5,1,2,3,0,3,7,2,2,5,2,3,5,4,4,5,0,2,5,4,5,1,6,1,6,1,3,1,3,7,2,7,3,2,7,5,7,6,2,10,1,4,3,3,3,8,4,5,6,5,5,3,1,6,4,3,3,6,4,5,3,9,2,4,6,4,3,6,3,9,8,8,2,5,4,4,5,2,11,5,3,5,9,5,4,5,4,9,10,6,15,6,5,9,9,7,8,12,8,10,4,9,8,4,8,11,7,8,8,10,8,18,6,10,7,11,12,13,13,8,11,17,12,13,7,13,13,15,16,9,21,12,16,19,11,20,10,14,22,14,16,15,19,27,29,25,28,24,22,29,16,26,26,24,21,24,38,39,34,29,29,41,30,29,34,33,30,37,43,42,27,31,37,38,39,37,40,37,43,41,40,41,40,41,34,36,34,39,50,44,50,44,41,34,38,48,52,47,57,42,42,35,46,44,58,48,29,35,49,40,46,50,37,34,33,36,42,31,28,32,28,33,39,30,24,33,30,21,20,31,35,28,28,19,25,16,29,18,22,14,12,14,25,10,19,16,15,15,10,17,14,9,6,12,15,13,18,17,9,13,16,17,6,8,12,6,9,10,10,5,11,13,14,13,8,9,5,6,3,2,5,6,10,4,5,3,9,4,3,5,3,5,6,6,4,13,5,8,2,1,3,2,5,3,7,3,1,4,3,5,4,1,2,4,2,4,1,1,3,7,5,0,1,2,2,4,5,1,1,3,3,4,2,4,2,3,1,4,3,3,1,3,5,2,2,2,3,0,0,3,1,1,4,3,0,2,3,0,0,1,1,1,1,1,4,2,2,3,0,3,2,2,2,1,2,0,3,0,3,0,6,0,2,0,2,0,1,0,2,0,2,0,3,0,5,0,1,0,3,0,2,0,0,0,1,0,3,0,2,0,3,0,2,0,1,0,2,0,0,0,1,0,0,0,2,0,2,0,0,0,1,0,2,0]
  ];
  var REG = [
    { lo: 2.8, base: 0.001, join: [1, 2, 5, 10, 20, 50], sigma: 0.0310086, ticks: [2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4],
      review: [3.0969], name: 'J/<tspan class="it">ψ</tspan>' },
    { lo: 8.6, base: 0.01, join: [1, 2, 4, 8, 12, 24], sigma: 0.101713, ticks: [9, 9.5, 10, 10.5, 11],
      review: [9.4604, 10.0234, 10.3551], name: "Υ" },
    { lo: 79, base: 0.05, join: [1, 2, 5, 10, 30, 60], sigma: 2.08591, ticks: [80, 85, 90, 95, 100],
      review: [91.188], name: "Z" },
  ];
  function gauss(x, mu, sg) { return Math.exp(-0.5 * Math.pow((x - mu) / sg, 2)); }
  var FIT = [
    function (x) { return (836.444 * gauss(x, 3.09356, 0.0310086) + 33.1589 - 44.9036 * (x - 3.1)) / 0.01; },
    function (x) {
      var s = 0.101713;
      return (370.717 * gauss(x, 9.44681, s) + 131.339 * gauss(x, 10.0034, s * 10.0034 / 9.44681) +
        109.514 * gauss(x, 10.3427, s * 10.3427 / 9.44681) + 156.616 + 41.2256 * (x - 10)) / 0.04;
    },
    function (x) { return (379.108 * gauss(x, 90.8284, 2.08591) + 26.5086 - 1.14959 * (x - 91)) / 0.5; },
  ];
  var CENTRE = [3.09356, 9.44681, 90.8284];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function pl(c, pts, close) {
    return "<" + (close ? "polygon" : "polyline") + ' class="' + c + '" points="' +
      pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  function bins(v) {
    var r = REG[v.pk], d = DATA[v.pk], j = r.join[v.bk], out = [], k, i, s;
    for (k = 0; k + j <= d.length; k += j) {
      for (s = 0, i = k; i < k + j; i++) { s += d[i]; }
      out.push(s);
    }
    return out;
  }
  function step(top) {          // a round step for about four ticks up to top
    var e = Math.pow(10, Math.floor(Math.log10(top / 4))), q = top / 4 / e;
    return e * (q < 1.5 ? 1 : (q < 3.5 ? 2 : (q < 7.5 ? 5 : 10)));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = REG[v.pk], w = r.base * r.join[v.bk], c = bins(v);
      var ratio = w / r.sigma, say = ratio < 0.25 ? "narrow" : (ratio > 1 ? "wide" : "fair");
      return { w: w, nb: c.length, top: Math.max.apply(null, c), fit: FIT[v.pk](CENTRE[v.pk]) * w, ratio: ratio,
        sigma: r.sigma, say: say };
    },
    draw: function (v, m, t) {
      var out = [], r = REG[v.pk], c = bins(v), w = m.w, k, vi = t.lang === "vi";
      var lo = r.lo, hi = r.lo + r.base * DATA[v.pk].length;
      var ymax = 1.12 * Math.max(m.top, m.fit), dy = step(ymax);
      var gx = function (x) { return X0 + (X1 - X0) * (x - lo) / (hi - lo); };
      var gy = function (y) { return Y0 + (Y1 - Y0) * y / ymax; };
      var n = function (x, d) { return t.num(x, d); };    // every number here is positive
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the bars, as one outline
      var pts = [[gx(lo), gy(0)]];
      for (k = 0; k < c.length; k++) { pts.push([gx(lo + k * w), gy(c[k])], [gx(lo + (k + 1) * w), gy(c[k])]); }
      pts.push([gx(hi), gy(0)]);
      out.push(pl("fill-grid", pts, true), pl("line", pts.slice(1, -1)));
      // the fit, scaled to the width of the bins
      var fp = [];
      for (k = 0; k <= 300; k++) { var x = lo + (hi - lo) * k / 300; fp.push([gx(x), gy(FIT[v.pk](x) * w)]); }
      out.push(pl("path", fp));
      // the axes, the ticks, the masses of the Review and the names
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      r.ticks.forEach(function (x) {
        var d = v.pk === 2 ? 0 : 1;
        out.push(ln("tick", gx(x), Y0, gx(x), Y0 + 4), tx("num", gx(x), Y0 + 15, n(x, d)));
      });
      for (k = 0; k <= ymax; k += dy) {
        out.push(ln("tick", X0 - 4, gy(k), X0, gy(k)), tx("num", X0 - 7, gy(k) + 3.5, String(Math.round(k)), "end"));
      }
      r.review.forEach(function (x) { out.push(ln("path", gx(x), Y0 - 1, gx(x), Y0 - 10)); });   // up, clear of the numbers
      out.push(tx("lab", X1, Y0 + 30, it("Mc") + sup("2") + " (GeV)", "end"));
      out.push(tx("lab", X0 - 4, Y1 - 18, it("N") + (vi ? " trong mỗi khoảng" : " in each bin"), "start"));
      var xc = gx(CENTRE[v.pk]), yc = gy(Math.max(m.top, m.fit));
      out.push(tx("lab a", xc + 10, Math.max(Y1 - 4, yc - 6), r.name, "start"));
      // the numbers
      var c1 = 20, c2 = 250;
      out.push(tx("lab", c1, 250, (vi ? "độ rộng một khoảng: " : "width of a bin: ") + n(w * (w < 1 ? 1000 : 1), w < 1 ? 0 : 1) +
        (w < 1 ? " MeV" : " GeV"), "start"));
      out.push(tx("lab", c2, 250, (vi ? "số khoảng: " : "bins: ") + m.nb, "start"));
      out.push(tx("lab", c1, 268, (vi ? "khoảng cao nhất: " : "tallest bin: ") + m.top, "start"));
      out.push(tx("lab a", c2, 268, (vi ? "đường khớp ở tâm: " : "fit at the centre: ") + n(m.fit, 0), "start"));
      out.push(tx("lab", c1, 286, (vi ? "độ rộng của đỉnh: " : "width of the peak: ") + it("σ") + " = " +
        n(r.sigma * (r.sigma < 1 ? 1000 : 1), r.sigma < 1 ? 0 : 2) + (r.sigma < 1 ? " MeV" : " GeV"), "start"));
      return out.join("");
    },
  };
})());
