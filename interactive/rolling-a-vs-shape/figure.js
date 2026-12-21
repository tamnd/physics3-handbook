/* M1, chapter 8, fig:rolling-a-vs-shape. As figs/M1/m1-08-rolling-a-vs-shape.py: a/(g sin theta) = 1/(1 + beta)
   against beta = I_cm/MR^2 from 0 to 1.1, the block (hollow) at beta = 0 and the four racers of the opening on the
   curve, with the ratios of figs/M1/_m1_08.py (the full can 0.0968..., the empty can 0.8716...). The reader's shape is
   the point in the accent colour, marked on both axes. a, t and v are for the board of ex:ball-ring-race, L = 1.0 m at 10 degrees, with
   g = 9.81 m/s^2 as in _m1_08.py: a = g sin(10 deg) frac, t = sqrt(2L/a), v = a t. */
phbFigure("rolling-a-vs-shape", (function () {
  var G = 9.81, LB = 1.0, GS = G * Math.sin(10 * (Math.PI / 180));
  var RACERS = [
    ["full can", "lon đầy", 0.09684684684684684, 6, -7, "start"],
    ["solid ball", "quả cầu đặc", 0.4, 6, -7, "start"],
    ["empty can", "lon rỗng", 0.8716216216216216, -6, 15, "end"],
    ["ring", "vành", 1.0, 0, -9, "middle"],
  ];
  var W = 360, H = 204, L = 52, R = 330, T = 30, B = 166;
  function X(b) { return L + (R - L) * b / 1.1; }
  function Y(q) { return B - (B - T) * q / 1.1; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var frac = 1 / (1 + v.b), a = GS * frac, t = Math.sqrt(2 * LB / a);
      return { b: v.b, frac: frac, a: a, t: t, v: a * t, say: v.b === 0 ? "block" : v.b === 1 ? "ring" : "roll" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, T - 6));
      [0.2, 0.4, 0.6, 0.8, 1.0].forEach(function (b) {
        out.push(ln("tick", X(b), B, X(b), B + 3), tx("num", X(b), B + 13, t.num(b, 1)));
      });
      out.push(tx("num", L, B + 13, "0"));
      [0.5, 1.0].forEach(function (q) {
        out.push(ln("tick", L - 3, Y(q), L, Y(q)), tx("num", L - 5, Y(q) + 3.5, t.num(q, 1), "end"));
      });
      out.push(tx("lab", (L + R) / 2, B + 30, it("I") + '<tspan class="sub" dy="3">cm</tspan><tspan dy="-3">\u2009\u200a/</tspan>' +
        it("M") + it("R") + "²"));
      out.push(tx("lab", L - 20, 12, it("a") + "/(" + it("g") + " sin " + it("θ") + ")", "start"));
      var pts = [];
      for (var k = 0; k <= 110; k++) pts.push(f(X(k / 100)) + "," + f(Y(1 / (1 + k / 100))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(circ("body", X(0), Y(1), 3), tx("lab", X(0) + 7, Y(1) - 7, vi ? "khối" : "block", "start"));
      RACERS.forEach(function (r) {
        var x = X(r[2]), y = Y(1 / (1 + r[2]));
        out.push(circ("dot", x, y, 2.4), tx("lab", x + r[3], y + r[4], vi ? r[1] : r[0], r[5]));
      });
      var px = X(v.b), py = Y(m.frac);
      // the reader's point, marked on the two axes (no lines across the labels)
      out.push(ln("path", px, B - 5, px, B + 5), ln("path", L - 5, py, L + 5, py));
      out.push(circ("dot-a", px, py, 3.8));
      return out.join("");
    },
  };
})());
