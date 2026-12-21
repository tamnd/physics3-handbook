/* F3, chapter 2, fig:ser-parabola-minimum. The well U = (1 - e^{-(x - 1)})^2 (ink) for x from 0.3 to 4 and its
   parabola (1/2) k (x - 1)^2 with k = 2 (dashed), as in the still program figs/F3/f3-02-parabola-minimum.py. The
   line of the energy E is in the accent colour; the grey band under it is the range of motion in the well, between
   the turning points (accent dots); the rings are the turning points of the parabola, 1 -+ sqrt(E). With m = 1,
   omega0 = sqrt 2 and the well gives omega0 sqrt(1 - E). At E = 0.1 it is the still picture. */
phbFigure("parabola-minimum", (function () {
  var X0 = 1, KS = 2, XL = 0.3, XR = 4.0, YTOP = 1.25;
  var W = 380, H = 232, GX0 = 34, GX1 = 368, YB = 204, YT = 30;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function well(x) { var u = 1 - Math.exp(-(x - X0)); return u * u; }
  function parabola(x) { return KS / 2 * (x - X0) * (x - X0); }
  function X(x) { return GX0 + (GX1 - GX0) * x / 4.2; }
  function Y(u) { return YB - (YB - YT) * u / YTOP; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.sqrt(v.E), q = Math.sqrt(1 - v.E);
      return { a: X0 - Math.log(1 + s), b: X0 - Math.log(1 - s), w: Math.SQRT2 * q, p: Math.SQRT2,
        r: 100 * (1 - q), say: v.E <= 0.2 ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, pts = [], band = [];
      var s = Math.sqrt(v.E), pl = Math.max(0, X0 - Math.sqrt(2 * YTOP / KS)), pr = X0 + Math.sqrt(2 * YTOP / KS);
      // the band of the range of motion, under the line of E and above the well
      for (k = 0; k <= 80; k++) { x = m.a + (m.b - m.a) * k / 80; band.push(f(X(x)) + "," + f(Y(well(x)))); }
      out.push('<polygon class="fill-grid" points="' + band.join(" ") + '"/>');
      // the axes, x0 and the level of E
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      out.push(tx("lab it", GX1, YB + 16, "x", "end"), tx("lab it", GX0 - 6, YT - 2, "U", "end"));
      out.push(ln("tick", X(X0), YB, X(X0), YB + 4), tx("lab", X(X0), YB + 17,
        '<tspan class="it">x</tspan><tspan class="sub" dy="3">0</tspan>'));
      out.push(ln("ref", X(X0), YB, X(X0), Y(v.E)));
      // the parabola and the well
      for (k = 0, pts = []; k <= 160; k++) { x = pl + (pr - pl) * k / 160; pts.push(f(X(x)) + "," + f(Y(parabola(x)))); }
      out.push('<polyline class="alt" points="' + pts.join(" ") + '"/>');
      for (k = 0, pts = []; k <= 240; k++) { x = XL + (XR - XL) * k / 240; pts.push(f(X(x)) + "," + f(Y(well(x)))); }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", X(3.6), Y(well(3.6)) + 16, '<tspan class="it">U</tspan>(<tspan class="it">x</tspan>)'));
      out.push(tx("lab", X(2.17), Y(1.2), '<tspan class="it">U</tspan>(<tspan class="it">x</tspan><tspan class="sub" dy="3">0</tspan><tspan dx="1.5" dy="-3">) + ½</tspan><tspan class="it">k</tspan>(<tspan class="it">x</tspan> − <tspan class="it">x</tspan><tspan class="sub" dy="3">0</tspan><tspan dx="1.5" dy="-3">)²</tspan>', "start"));
      // the energy, the turning points of the well and of the parabola
      out.push(ln("path", GX0, Y(v.E), GX1, Y(v.E)), ln("tick", GX0 - 4, Y(v.E), GX0, Y(v.E)));
      out.push(tx("lab a it", GX0 - 6, Y(v.E) + 4, "E", "end"));
      out.push(circ("soft", X(X0 - s), Y(v.E), 2.8), circ("soft", X(X0 + s), Y(v.E), 2.8));
      out.push(circ("dot-a", X(m.a), Y(v.E), 3.2), circ("dot-a", X(m.b), Y(v.E), 3.2));
      return out.join("");
    },
  };
})());
