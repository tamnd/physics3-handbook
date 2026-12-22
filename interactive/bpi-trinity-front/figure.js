/* F1, chapter 5, fig:bpi-trinity-loglog. The radius of the Trinity fireball against the time, from Table 1 of
   Taylor (1950) (data/F1/taylor-trinity), on log-log axes as figs/F1/f1-05-trinity-loglog.py: t from 0.05 to 100 ms
   and R from 8 to 300 m. The first point, at 0.10 ms, is hollow. The line in the accent has the slope 2/5 of the
   blast-wave law, R = (E t^2/rho_0)^(1/5) with rho_0 = 1.2 kg/m^3 (eq:bpi-blast), and the energy of the geometric
   mean of the other 24 points, 8.15e13 J = 19.5 kt (ex:bpi-trinity-energy, figs/F1/_f1_05.py). The reader sets the
   time through lg(t/1 ms), from 0.1 to 63 ms, and the energy E in kt (1 kt = 4.184e12 J). The law with E is a thin
   dashed line, and a ring moves along it; at E = 19.5 kt it lies on the line of the still. On the left the front
   is a half circle on the ground to the scale 0.2 px/m, with a bar of 100 m. At the start values, 25.1 ms and
   19.5 kt, the graph is the still picture with the ring near the point (25 ms, 130 m). */
phbFigure("bpi-trinity-front", (function () {
  var W = 340, H = 236, PX0 = 132, PX1 = 330, PYT = 22, PYB = 196, KT = 4.184e12, RHO0 = 1.2;
  var XA = Math.log(0.05) / Math.LN10, XB = 2, YA = Math.log(8) / Math.LN10, YB = Math.log(300) / Math.LN10;
  var GX = 62, GY = 150, S = 0.2;
  // t (ms), R (m): data/F1/taylor-trinity
  var DATA = [[0.1, 11.1], [0.24, 19.9], [0.38, 25.4], [0.52, 28.8], [0.66, 31.9], [0.8, 34.2], [0.94, 36.3],
    [1.08, 38.9], [1.22, 41], [1.36, 42.8], [1.5, 44.4], [1.65, 46], [1.79, 46.9], [1.93, 48.7], [3.26, 59],
    [3.53, 61.1], [3.8, 62.9], [4.07, 64.3], [4.34, 65.6], [4.61, 67.3], [15, 106.5], [25, 130], [34, 145],
    [53, 175], [62, 185]];
  // the geometric mean of the energies rho_0 R^5/t^2 of the points from 19.9 m on
  var EMEAN = Math.pow(10, DATA.slice(1).reduce(function (s, p) {
    return s + Math.log(RHO0 * Math.pow(p[1], 5) / Math.pow(p[0] * 1e-3, 2)) / Math.LN10;
  }, 0) / 24);

  function law(E, tms) { return Math.pow(E * Math.pow(tms * 1e-3, 2) / RHO0, 0.2); }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function f(x) { return Number(x).toFixed(2); }
  function X(tms) { return PX0 + (PX1 - PX0) * (lg(tms) - XA) / (XB - XA); }
  function Y(r) { return PYB - (PYB - PYT) * (lg(r) - YA) / (YB - YA); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tms = Math.pow(10, v.e), R = law(v.E * KT, tms);
      return { t: tms, R: R, Emean: EMEAN, Ekt: EMEAN / KT, say: tms < 0.2 ? "early" : "law" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the front on the ground, with a bar of 100 m
      out.push('<rect class="ground" x="4" y="' + GY + '" width="' + (2 * GX - 8) + '" height="6"/>');
      var r = S * m.R;
      out.push('<path class="sun" d="M' + f(GX - r) + "," + GY + " A" + f(r) + "," + f(r) + " 0 0 1 " + f(GX + r) + "," + GY +
        ' Z"/>');
      out.push(ln("line", GX - 10, GY + 22, GX + 10, GY + 22, ' style="stroke-width:1"'));
      out.push(ln("line", GX - 10, GY + 19, GX - 10, GY + 25, ' style="stroke-width:1"'));
      out.push(ln("line", GX + 10, GY + 19, GX + 10, GY + 25, ' style="stroke-width:1"'));
      out.push(tx("lab", GX, GY + 38, "100 m"));
      out.push(tx("lab", GX, GY - r - 8, it("R") + " = " + t.num(m.R, 0) + " m"));
      // the graph, as the still
      [0.1, 1, 10, 100].forEach(function (x) {
        out.push(ln("grid", X(x), PYT, X(x), PYB), tx("num", X(x), PYB + 14, t.num(x, x < 1 ? 1 : 0)));
      });
      [10, 30, 100, 300].forEach(function (y) {
        out.push(ln("grid", PX0, Y(y), PX1, Y(y)), tx("num", PX0 - 4, Y(y) + 3.5, String(y), "end"));
      });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 8, it("R") + " (m)", "start"));
      out.push(tx("lab", PX1, PYB + 30, it("t") + " (ms)", "end"));
      out.push(ln("path", X(0.2), Y(law(EMEAN, 0.2)), X(70), Y(law(EMEAN, 70)), ' style="stroke-width:1.2"'));
      out.push(tx("lab a", X(5) - 6, Y(law(EMEAN, 5)) - 10, en ? "slope 2/5" : "độ dốc 2/5", "end"));
      DATA.forEach(function (p, i) {
        out.push('<circle class="' + (i === 0 ? "body" : "dot") + '" cx="' + f(X(p[0])) + '" cy="' + f(Y(p[1])) + '" r="' +
          (i === 0 ? 2.2 : 2.6) + '"' + (i === 0 ? ' style="stroke-width:1"' : "") + "/>");
      });
      // the law of the reader and the ring at its time
      var E = v.E * KT, x1 = 0.1, x2 = 63;
      out.push(ln("ref", X(x1), Y(Math.max(8, law(E, x1))), X(x2), Y(Math.min(300, law(E, x2)))));
      out.push('<circle class="path" cx="' + f(X(m.t)) + '" cy="' + f(Y(m.R)) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
