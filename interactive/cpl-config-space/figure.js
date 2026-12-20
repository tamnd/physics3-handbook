/* M2, chapter 4, fig:cpl-config-space. The point (x1, x2) of the blocks of ex:cpl-modes (omega1 = 10.0 rad/s,
   omega2 = sqrt(140) rad/s) that start at rest at (x10, x20): q1 = x1 + x2 = q10 cos(omega1 t) and q2 = x1 - x2 =
   q20 cos(omega2 t) (eq:cpl-general). The dashed diagonals are the axes of the two modes, and the dashed rectangle
   is |q1| <= |q10|, |q2| <= |q20|. The grey curve is the path over 20 s, panel (b) of the still picture
   figs/M2/m2-04-config-space.py; the red curve is the path up to the time of the slider, panel (a) at the start
   values (2 cm, 0, 1.7 s). The two small dots on the diagonals are the parts of the point along the two axes, the
   motion of each mode by itself. All the names stand to the right of the plane, where no path goes. */
phbFigure("cpl-config-space", (function () {
  var W1 = 10, W2 = Math.sqrt(140), TMAX = 20;
  var W = 340, H = 240, CX = 128, CY = 122, S = 42, R = 2.5;   // the centre of the plane, px per cm, the half range

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x1) { return CX + S * x1; }
  function Y(x2) { return CY - S * x2; }
  function at(q10, q20, t) {
    var q1 = q10 * Math.cos(W1 * t), q2 = q20 * Math.cos(W2 * t);
    return [(q1 + q2) / 2, (q1 - q2) / 2];
  }
  function path(c, q10, q20, t1, n) {
    var pts = [];
    for (var k = 0; k <= n; k++) { var p = at(q10, q20, t1 * k / n); pts.push(f(X(p[0])) + "," + f(Y(p[1]))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q10 = v.x10 + v.x20, q20 = v.x10 - v.x20, p = at(q10, q20, v.t);
      var e = 1e-9, say = Math.abs(q10) < e && Math.abs(q20) < e ? "rest" : Math.abs(q20) < e ? "mode1"
        : Math.abs(q10) < e ? "mode2" : "mix";
      return { q10: q10, q20: q20, x1: p[0], x2: p[1], t: v.t, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the axes x1 and x2 with their ticks at -2 and 2 cm, and the two diagonals of the modes
      out.push(ln("axis", X(-R), Y(0), X(R), Y(0)), ln("axis", X(0), Y(-R), X(0), Y(R)));
      [-2, 2].forEach(function (g) {
        var s = (g < 0 ? "−" : "") + Math.abs(g);
        out.push(ln("tick", X(g), Y(0), X(g), Y(0) + 3), tx("num", X(g), Y(0) + 14, s));
        out.push(ln("tick", X(0) - 3, Y(g), X(0), Y(g)), tx("num", X(0) - 5, Y(g) + 3.5, s, "end"));
      });
      out.push(ln("ref", X(-R), Y(-R), X(R), Y(R)), ln("ref", X(-R), Y(R), X(R), Y(-R)));
      out.push(tx("lab", X(R) + 6, Y(0) + 4, '<tspan class="it">x</tspan><tspan class="sub" dy="3">1</tspan>' +
        '<tspan dy="-3"> (cm)</tspan>', "start"));
      out.push(tx("lab", X(0) + 6, Y(R) + 4, '<tspan class="it">x</tspan><tspan class="sub" dy="3">2</tspan>' +
        '<tspan dy="-3"> (cm)</tspan>', "start"));
      out.push(tx("lab", X(R) + 6, Y(R) + 4, t.lang === "vi" ? "trục mode 1" : "axis of mode 1", "start"));
      out.push(tx("lab", X(R) + 6, Y(-R) + 4, t.lang === "vi" ? "trục mode 2" : "axis of mode 2", "start"));
      // the rectangle |q1| <= |q10|, |q2| <= |q20|, with its sides along the two diagonals: a corner (q1, q2) is the
      // point x1 = (q1 + q2)/2, x2 = (q1 - q2)/2
      var a = Math.abs(m.q10) / 2, b = Math.abs(m.q20) / 2;
      var corners = [[a + b, a - b], [a - b, a + b], [-a - b, b - a], [b - a, -a - b]];
      out.push('<polygon class="ref" points="' + corners.map(function (p) {
        return f(X(p[0])) + "," + f(Y(p[1]));
      }).join(" ") + '"/>');
      // the path over 20 s in the light grey of the grid, so that the red path stays clear on it, then the path up
      // to t in red; the start and the point now come last
      out.push(path("grid", m.q10, m.q20, TMAX, 4000));
      if (v.t > 0) out.push(path("path", m.q10, m.q20, v.t, Math.max(2, Math.ceil(200 * v.t))));
      // the parts of the point along the two axes: its feet on the diagonals, joined to it by thin lines
      var h1 = m.q10 * Math.cos(W1 * v.t) / 2, h2 = m.q20 * Math.cos(W2 * v.t) / 2;
      out.push(ln("muted", X(m.x1), Y(m.x2), X(h1), Y(h1)), ln("muted", X(m.x1), Y(m.x2), X(h2), Y(-h2)));
      out.push('<circle class="dot" cx="' + f(X(h1)) + '" cy="' + f(Y(h1)) + '" r="2.2"/>');
      out.push('<circle class="dot" cx="' + f(X(h2)) + '" cy="' + f(Y(-h2)) + '" r="2.2"/>');
      out.push('<circle class="dot" cx="' + f(X(v.x10)) + '" cy="' + f(Y(v.x20)) + '" r="2.2"/>');
      out.push('<circle class="dot-a" cx="' + f(X(m.x1)) + '" cy="' + f(Y(m.x2)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
