/* E1, chapter 3, fig:gau-ball-enclosed. A Gaussian sphere of radius r inside a uniform ball of radius R. With
   x = r/R it encloses the charge Q x^3, its area is 4 pi R^2 x^2, and Gauss's law gives the field E = (kQ/R^2) x,
   their ratio. Left, the cut through the ball, as in the still picture, figs/E1/e1-03-ball-enclosed.py, which is
   the state at x = 0.62. Right, the three curves against x, with a dot on each at the live x. */
phbFigure("gauss-ball-radius", (function () {
  var W = 404, H = 192, CX = 86, CY = 96, RB = 72;
  var GX0 = 204, GX1 = 362, GY0 = 168, GY1 = 28;          // the graph: x from 0 to 1, the fractions from 0 to 1
  function GX(x) { return GX0 + (GX1 - GX0) * x; }
  function GY(y) { return GY0 + (GY1 - GY0) * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r, more) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (more || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function curve(c, g, more) {
    var pts = [];
    for (var k = 0; k <= 100; k++) pts.push(f(GX(k / 100)) + "," + f(GY(g(k / 100))));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"' + (more || "") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x;
      return { x: x, q: x * x * x, A: x * x, E: x, say: x >= 1 ? "surface" : "inside" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x = v.x, r = RB * x;
      // the cut through the ball and the Gaussian sphere, dashed, with the enclosed charge darker
      out.push(circ("soft", CX, CY, RB));
      out.push(circ("fill-a", CX, CY, r, ' opacity="0.25"'));
      out.push(circ("path", CX, CY, r, ' stroke-dasharray="4 3"'));
      out.push(ln("axis", CX, CY, CX - RB, CY), tx("lab", CX - 0.75 * RB, CY + 14, it("R")));
      out.push(ln("force", CX, CY, CX + 0.6 * r, CY - 0.8 * r));
      out.push(tx("lab a", CX + 0.3 * r + 5, CY - 0.4 * r + 2, it("r"), "start"));
      if (x >= 0.3) out.push(tx("lab", CX + 3, CY + 0.52 * r + 4, it("q") + '<tspan class="sub" dy="3">enc</tspan>'));
      // the graph
      [0.25, 0.5, 0.75, 1].forEach(function (s) {
        out.push(ln("grid", GX(s), GY(0), GX(s), GY(1.05)), ln("grid", GX(0), GY(s), GX(1.05), GY(s)));
      });
      out.push(ln("axis", GX(0), GY(0), GX(1) + 14, GY(0)), ln("axis", GX(0), GY(0), GX(0), GY(1) - 14));
      [0, 0.25, 0.5, 0.75, 1].forEach(function (s) {
        var lab = s === 0 ? "0" : (s === 1 ? "1" : t.num(s, s === 0.5 ? 1 : 2));
        out.push(ln("tick", GX(s), GY(0), GX(s), GY(0) - 3), tx("num", GX(s), GY(0) + 12, lab));
        out.push(ln("tick", GX(0), GY(s), GX(0) + 3, GY(s)), tx("num", GX(0) - 4, GY(s) + 3.5, lab, "end"));
      });
      out.push(tx("lab", GX(1) + 16, GY(0) + 4, it("r") + "/" + it("R"), "start"));
      out.push(ln("ref", GX(x), GY(0), GX(x), GY(x)));
      out.push(curve("line", function (s) { return s * s * s; }));
      out.push(curve("line", function (s) { return s * s; }, ' stroke-dasharray="4 3"'));
      out.push(curve("path", function (s) { return s; }));
      out.push(circ("dot", GX(x), GY(m.q), 3), circ("dot", GX(x), GY(m.A), 3), circ("dot-a", GX(x), GY(m.E), 3.6));
      // the names of the curves, where the still picture has them
      out.push(tx("lab", GX(0.88) + 5, GY(0.88 * 0.88 * 0.88) + 4, it("q") + '<tspan class="sub" dy="3">enc</tspan>' +
        '<tspan dy="-3">/</tspan>' + it("Q"), "start"));
      out.push(tx("lab", GX(0.7) + 4, GY(0.49) + 14, it("A") + "/(4π" + it("R") + '<tspan class="sup" dy="-4">2</tspan>' +
        '<tspan dy="4">)</tspan>', "start"));
      out.push(tx("lab a", GX(0.4) - 6, GY(0.4) - 9, it("E") + "/(" + it("kQ") + "/" + it("R") +
        '<tspan class="sup" dy="-4">2</tspan><tspan dy="4">)</tspan>', "end"));
      return out.join("");
    },
  };
})());
