/* R1, chapter 11, fig:emr-boost. A frame moves at beta c across a uniform magnetic field B, in a region where the
   frame at rest has no electric field, as figs/R1/r1-11-boost.py. On the left, the right triangle with the base B,
   the upright leg E'/c = gamma beta B (accent) and the hypotenuse B' = gamma B: the base stays the same, since
   B'^2 - E'^2/c^2 = B^2 (eq:emr-invariants). On the right, B'/B and E'/(cB) against beta from 0 to 1, with dots
   at the value of the slider and a dotted line at 1. The reader sets beta from 0 to 0.99. The start is 0.6c. */
phbFigure("emr-boost-fields", (function () {
  var W = 460, H = 330, TX = 60, TY = 300, S = 30;
  var GX0 = 220, GX1 = 420, GY0 = 290, GY1 = 60, YMAX = 7.5;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"' + (extra || "") + "/>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function gx(b) { return GX0 + (GX1 - GX0) * b; }
  function gy(a) { return GY0 - (GY0 - GY1) * a / YMAX; }
  var DOTTED = ' stroke-dasharray="1.5 2.5"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), e = g * b;
      return { gamma: g, B: g, E: e, inv: g * g - e * e, say: b < 1e-12 ? "rest" : "move" };
    },
    draw: function (v, m, t) {
      var out = [], k, x;
      var n = function (x, d) { return t.num(x, d); };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the triangle: base B, upright E'/c, hypotenuse B'
      var top = TY - S * m.E;
      out.push(ln("path", TX, TY, TX + S, TY));
      out.push(tx("lab", TX + S / 2, TY + 18, it("B")));
      if (m.E > 0.05) {
        out.push(ln("path a", TX + S, TY, TX + S, top), ln("line", TX, TY, TX + S, top));
        out.push(tx("lab a", TX + S + 6, (TY + top) / 2 + 4, it("E") + "′/" + it("c"), "start"));
        out.push(tx("lab", TX - 6, Math.min((TY + top) / 2 + 4, TY - 14), it("B") + "′", "end"));
      } else {
        out.push(tx("lab", TX + S / 2, TY - 10, it("B") + "′ = " + it("B")));
      }
      // the graph
      out.push(ln("axis", GX0, GY0, GX1 + 8, GY0), ln("axis", GX0, GY0, GX0, GY1 - 8));
      out.push(ln("muted", GX0, gy(1), GX1, gy(1), DOTTED));
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (a) {
        out.push(ln("tick", gx(a), GY0, gx(a), GY0 + 4), tx("num", gx(a), GY0 + 15, a === 0 || a === 1 ? String(a) : n(a, 1)));
      });
      [0, 2, 4, 6].forEach(function (a) {
        out.push(ln("tick", GX0 - 4, gy(a), GX0, gy(a)), tx("num", GX0 - 7, gy(a) + 3.5, String(a), "end"));
      });
      out.push(tx("lab", GX1 + 8, GY0 + 30, it("β"), "end"));
      var pb = [], pe = [];
      for (k = 0; k <= 200; k++) {
        x = 0.99 * k / 200;
        pb.push([gx(x), gy(1 / Math.sqrt(1 - x * x))]); pe.push([gx(x), gy(x / Math.sqrt(1 - x * x))]);
      }
      out.push(poly("line", pb), poly("path a", pe));
      out.push(dot("dot", gx(v.beta), gy(m.B), 3), dot("dot-a", gx(v.beta), gy(m.E), 4));
      out.push(tx("lab", GX0 + 8, gy(1) - 12, it("B") + "′/" + it("B"), "start"));
      out.push(tx("lab a", gx(0.8) + 6, 282, it("E") + "′/" + it("cB"), "start"));
      return out.join("");
    },
  };
})());
