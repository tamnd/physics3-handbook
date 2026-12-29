/* E2, chapter 6, fig:fbk-margin. The loop of two poles of der:fbk-two-pole, L = 1/(i x (1 + i x/x2)), with the
   frequency x = f/f_u and the second pole x2 = f_2/f_u, as the still program figs/E2/e2-06-margin.py. The reader moves
   the second pole by its power of ten. The crossing x_x solves |L| = 1, x_x^2 = x2^2 (sqrt(1 + 4/x2^2) - 1)/2; the
   phase margin is 90 - arctan(x_x/x2) degrees; the closed loop has Q = 1/sqrt(x2) (eq:fbk-two-pole) and, for
   Q > 1/2, the overshoot exp(-pi z/sqrt(1 - z^2)) with z = 1/(2Q). The start, x2 = 10^-0.15 = 0.708, is near the
   still figure: a margin of 45 degrees and an overshoot of 23 %. */
phbFigure("fbk-margin", (function () {
  var W = 400, H = 310, X0 = 62, X1 = 372;
  var TY0 = 128, TY1 = 22, BY0 = 270, BY1 = 160;
  var NAMES = ["0.01", "0.1", "1", "10"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, rest) {
    return '<tspan class="sub" dx="1" dy="3">' + s + '</tspan><tspan dx="' + (rest ? 3 : 0) + '" dy="-3">' +
      (rest || "\u200b") + "</tspan>";
  }
  // x is log10 (f/f_u) from -2 to 1; the top plot is log10 |L| from -2 to 2, the bottom the phase from -190 to -80
  function X(lg) { return X0 + (X1 - X0) * (lg + 2) / 3; }
  function TY(lg) { return TY0 - (TY0 - TY1) * (lg + 2) / 4; }
  function BY(d) { return BY0 - (BY0 - BY1) * (d + 190) / 110; }
  function size(x, x2) { return 1 / (x * Math.sqrt(1 + x * x / (x2 * x2))); }
  function phase(x, x2) { return -90 - 180 / Math.PI * Math.atan(x / x2); }
  function cross(x2) { return Math.sqrt(x2 * x2 * (Math.sqrt(1 + 4 / (x2 * x2)) - 1) / 2); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x2 = Math.pow(10, v.lg2), xx = cross(x2), pm = 90 - 180 / Math.PI * Math.atan(xx / x2);
      var q = 1 / Math.sqrt(x2), z = 1 / (2 * q);
      var os = z < 1 ? 100 * Math.exp(-Math.PI * z / Math.sqrt(1 - z * z)) : 0;
      return { f2: x2, fx: xx, pm: pm, q: q, os: os, say: pm < 30 ? "ring" : pm < 60 ? "over" : "calm" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j;
      var x2 = m.f2, lx = Math.log10(m.fx), l2 = Math.log10(x2);
      // the two frames, with decade lines and the names of the decades under the lower one
      out.push(ln("axis", X0, TY0, X1 + 8, TY0), ln("axis", X0, TY0, X0, TY1 - 6));
      out.push(ln("axis", X0, BY0, X1 + 8, BY0), ln("axis", X0, BY0, X0, BY1 - 6));
      for (k = -2; k <= 1; k++) {
        out.push(ln("grid", X(k), TY0, X(k), TY1), ln("grid", X(k), BY0, X(k), BY1));
        out.push(ln("tick", X(k), BY0, X(k), BY0 + 4), tx("num", X(k), BY0 + 15, NAMES[k + 2]));
        out.push(ln("tick", X(k), TY0, X(k), TY0 + 4));
        if (k < 1) {
          for (j = 2; j <= 9; j++) { out.push(ln("tick", X(k + Math.log10(j)), BY0, X(k + Math.log10(j)), BY0 + 2)); }
        }
      }
      var TN = ["0.01", "0.1", "1", "10", "100"];
      for (k = -2; k <= 2; k++) {
        out.push(ln("tick", X0 - 4, TY(k), X0, TY(k)), tx("num", X0 - 6, TY(k) + 3.5, TN[k + 2], "end"));
      }
      [-180, -135, -90].forEach(function (d) {
        out.push(ln("tick", X0 - 4, BY(d), X0, BY(d)), tx("num", X0 - 6, BY(d) + 3.5, t.num(d, 0) + "°", "end"));
      });
      out.push(tx("lab", X0 - 6, TY1 - 10, "|" + it("L") + "|", "start"));
      out.push(tx("lab", X0 - 6, BY1 - 10, "arg " + it("L"), "start"));
      out.push(tx("lab", X1 + 8, BY0 + 30, it("f") + "/" + it("f") + sub("u"), "end"));
      // the level 1, the slope of the first pole alone, and the phase of -180 degrees, dashed
      out.push(ln("alt", X0, TY(0), X1, TY(0)), ln("alt", X(-2), TY(2), X(1), TY(-1)));
      out.push(ln("alt", X0, BY(-180), X1, BY(-180)));
      // the size, cut where it leaves the frame at the bottom, and the phase
      var ps = [], pp = [];
      for (k = 0; k <= 300; k++) {
        var lg = -2 + 3 * k / 300, x = Math.pow(10, lg), y = Math.log10(size(x, x2));
        if (y >= -2) { ps.push(f(X(lg)) + "," + f(TY(y))); }
        pp.push(f(X(lg)) + "," + f(BY(phase(x, x2))));
      }
      out.push('<polyline class="path" points="' + ps.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + pp.join(" ") + '"/>');
      // the second pole, the crossing, and the margin between the phase there and -180 degrees
      if (l2 >= -2 && l2 <= 1) {
        // the name of f_2 beside its tick, on the side away from the line of f_x, and inside the frame at its right end
        var right = l2 > lx && l2 < 0.8;
        out.push(ln("tick", X(l2), TY0, X(l2), TY0 - 6),
                 tx("lab", X(l2) + (right ? 4 : -4), TY0 - 4, it("f") + sub("2", ""), right ? "start" : "end"));
      }
      out.push(ln("line", X(lx), TY0, X(lx), TY1), ln("line", X(lx), BY0, X(lx), BY1));
      out.push(circ("dot-a", X(lx), TY(0), 3.2), circ("dot-a", X(lx), BY(m.pm - 180), 3.2));
      out.push(tx("lab", X(lx) + 4, TY1 + 8, it("f") + sub("x", ""), "start"));
      var xm = X(lx) + 10;
      out.push(ln("line", xm, BY(m.pm - 180), xm, BY(-180)));
      out.push(tx("lab a", X1 + 8, BY1 - 10, it("φ") + sub("m", "= " + t.num(m.pm, 1) + "°"), "end"));
      out.push(tx("lab a", X1 + 8, TY1 - 10, it("Q") + " = " + t.num(m.q, 2), "end"));
      return out.join("");
    },
  };
})());
