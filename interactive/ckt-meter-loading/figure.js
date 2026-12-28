/* E2, chapter 1, fig:ckt-meter-loading. A meter of input resistance R_in on a divider of two equal resistors R across
   10.0 V, as the still program figs/E2/e2-01-meter-loading.py. The true voltage across the lower resistor is 5.00 V
   for every R; the meter puts R_in in parallel with it and reads V = 10.0 R'/(R + R') with R' = R R_in/(R + R_in).
   The curve is the reading against R on a log scale, from 1 kohm to 100 Mohm, for the R_in that the reader sets, and
   the dot is the divider of the slider. The start values, R = 1 Mohm and R_in = 10 Mohm, give 4.76 V, the reading of
   Example ex:ckt-meter-divider. */
phbFigure("ckt-meter-loading", (function () {
  var W = 400, H = 240, X0 = 52, X1 = 352, Y0 = 196, Y1 = 30, VMAX = 6, VS = 10;
  var NAMES = [[1, " kΩ"], [10, " kΩ"], [100, " kΩ"], [1, " MΩ"], [10, " MΩ"], [100, " MΩ"]];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(lg) { return X0 + (X1 - X0) * (lg - 3) / 5; }
  function Y(v) { return Y0 - (Y0 - Y1) * v / VMAX; }
  // The labels that move take the first of their places that keeps clear of the lines and of the labels already
  // placed. CH and TH are the width of a character and the height of a line of text, in the units of the view.
  var CH = 6.2, TH = 10;
  function plain(s) { return s.replace(/<[^>]*>/g, "").replace(/&#?\w+;/g, "x"); }
  function boxOf(x, y, s, anchor) {
    var w = plain(s).length * CH, a = anchor === "end" ? x - w : anchor === "start" ? x : x - w / 2;
    return [a, y - TH + 1, a + w, y + 2];
  }
  function placer(x0, y0, x1, y1) {
    var pts = [], boxes = [];
    function hits(b) {
      var k, o;
      if (b[0] < x0 || b[2] > x1 || b[1] < y0 || b[3] > y1) { return true; }
      for (k = 0; k < pts.length; k++) {
        if (pts[k][0] > b[0] - 2 && pts[k][0] < b[2] + 2 && pts[k][1] > b[1] - 2 && pts[k][1] < b[3] + 2) { return true; }
      }
      for (k = 0; k < boxes.length; k++) {
        o = boxes[k];
        if (b[0] < o[2] + 2 && o[0] < b[2] + 2 && b[1] < o[3] + 2 && o[1] < b[3] + 2) { return true; }
      }
      return false;
    }
    return {
      line: function (xa, ya, xb, yb) {
        var n = Math.ceil(Math.max(Math.abs(xb - xa), Math.abs(yb - ya)) / 2) + 1, k;
        for (k = 0; k <= n; k++) { pts.push([xa + (xb - xa) * k / n, ya + (yb - ya) * k / n]); }
      },
      take: function (b) { boxes.push(b); },
      // cands is a list of [x, y, anchor]; the first free one is taken, else null
      find: function (s, cands) {
        var k, b;
        for (k = 0; k < cands.length; k++) {
          b = boxOf(cands[k][0], cands[k][1], s, cands[k][2]);
          if (!hits(b)) { boxes.push(b); return cands[k]; }
        }
        return null;
      },
    };
  }
  // the places round a point, the nearest first: to the right with text-anchor start, to the left with end
  function around(x, y) {
    var c = [], dx = [8, 20, 35, 50, 70, -8, -20, -35], dy = [4, -8, 16, -20, 28, -32, 40], i, j;
    for (i = 0; i < dx.length; i++) {
      for (j = 0; j < dy.length; j++) { c.push([x + dx[i], y + dy[j], dx[i] > 0 ? "start" : "end", Math.hypot(dx[i], dy[j] - 4)]); }
    }
    return c.sort(function (a, b) { return a[3] - b[3]; });
  }
  // the reading (V) for R = 10^lg ohm and R_in in ohm
  function reading(lg, rin) {
    var r = Math.pow(10, lg), rp = r * rin / (r + rin);
    return VS * rp / (r + rp);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rin = 1e6 * v.rin, V = reading(v.lg, rin), err = 100 * (V / 5 - 1);
      return { R: Math.pow(10, v.lg - 6), V: V, err: err, say: err > -1 ? "good" : err > -10 ? "fair" : "poor" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j, pts = [];
      var rin = 1e6 * v.rin;
      out.push(ln("axis", X0, Y0, X1 + 10, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      for (k = 3; k <= 8; k++) {
        out.push(ln("tick", X(k), Y0, X(k), Y0 + 4), tx("num", X(k), Y0 + 15, t.num(NAMES[k - 3][0], 0) + NAMES[k - 3][1]));
        if (k < 8) {
          for (j = 2; j <= 9; j++) { out.push(ln("tick", X(k + Math.log10(j)), Y0, X(k + Math.log10(j)), Y0 + 2)); }
        }
      }
      for (k = 0; k <= 6; k++) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 6, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", X0 - 6, Y1 - 14, it("V") + " (V)", "start"), tx("lab", X1 + 10, Y0 + 32, it("R"), "end"));
      var P = placer(X0 + 2, 2, W - 2, Y0 - 2), q;
      // the true voltage, dashed
      var tv = vi ? "hiệu điện thế thật" : "true voltage";
      out.push(ln("alt", X(3), Y(5), X(8), Y(5)), tx("lab", X(3.1), Y(5) - 6, tv, "start"));
      P.line(X(3), Y(5), X(8), Y(5));
      P.take(boxOf(X(3.1), Y(5) - 6, tv, "start"));
      // the reading against R for this R_in
      for (k = 0; k <= 100; k++) {
        var lg = 3 + 5 * k / 100;
        pts.push(f(X(lg)) + "," + f(Y(reading(lg, rin))));
        if (k > 0) { P.line(X(lg - 0.05), Y(reading(lg - 0.05, rin)), X(lg), Y(reading(lg, rin))); }
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // R = R_in, where the reading is a third of the source
      var lgin = Math.log10(rin);
      if (lgin <= 8) {
        out.push(ln("ref", X(lgin), Y0, X(lgin), Y(VMAX)));
        P.line(X(lgin), Y0, X(lgin), Y(VMAX));
      }
      // the divider of the slider: its label to the right of the point, or above it when the reading is low
      out.push(circ("dot-a", X(v.lg), Y(m.V), 3.6));
      P.take([X(v.lg) - 4, Y(m.V) - 4, X(v.lg) + 4, Y(m.V) + 4]);
      var lab = t.num(m.V, 2) + " V", c = around(X(v.lg), Y(m.V));
      if (m.V < 1) { c = c.filter(function (d) { return d[1] < Y(m.V); }).concat(c); }
      q = P.find(lab, c) || c[0];
      out.push(tx("lab a", q[0], q[1], lab, q[2]));
      // the name of the line of R = R_in, to its left where there is room, else left out
      var nm = it("R") + " = " + it("R") + '<tspan class="sub" dx="1.5" dy="3">in</tspan>';
      q = lgin <= 8 ? P.find(nm, [[X(lgin) - 4, Y(VMAX) + 4, "end"], [X(lgin) - 4, Y(VMAX) + 18, "end"]]) : null;
      if (q) { out.push(tx("lab", q[0], q[1], nm, q[2])); }
      return out.join("");
    },
  };
})());
