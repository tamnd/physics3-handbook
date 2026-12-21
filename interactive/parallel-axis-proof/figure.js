/* M1, chapter 8, fig:parallel-axis-proof. Left, the flat body of figs/M1/m1-08-parallel-axis-proof.py (SHAPE) with
   its centre of mass C at the origin and the piece dm at P = (-0.55, 0.75). The axis A lies on the line from C through
   the A of the still picture, (1.05, -0.45), at (d/(L/4)) times that vector, so that A is where the still picture
   draws it at d = L/4. Then r' = P - C, d = A - C and r = P - A = r' - d. rr is |r|^2 - (|r'|^2 - 2 r'.d + |d|^2),
   zero to the rounding. Right, the moment of inertia of a thin rod about an axis at right angles to it at the
   distance d from its centre, I = M L^2/12 + M d^2, in units of M L^2 and with d in units of L, with the marked
   points of the still picture at d = 0, L/4 and L/2 and the point of the reader's d. */
phbFigure("parallel-axis-proof", (function () {
  var SHAPE = [[-1.3, -0.7], [-0.2, -1.1], [1.1, -0.9], [1.7, -0.1], [1.4, 0.8], [0.3, 1.2], [-0.9, 1.0], [-1.6, 0.2]];
  var PA = [1.05, -0.45], PP = [-0.55, 0.75];
  var W = 360, H = 196, S = 40, CX = 74, CY = 92;              // panel (a): S px for one unit of the drawing
  var L = 214, R = 340, T = 22, B = 164;                        // panel (b): d from 0 to 0.5, I from 0 to 0.36
  function AX(x) { return CX + S * x; }
  function AY(y) { return CY - S * y; }
  function X(d) { return L + (R - L) * d / 0.5; }
  function Y(i) { return B - (B - T) * i / 0.36; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2, cut) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    if (cut) { x2 -= ux * cut; y2 -= uy * cut; n -= cut; }
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }
  // an axis at right angles to the page: a ring with a dot
  function axis(c, x, y) { return circ("body", x, y, 4.2) + circ(c, x, y, 1.6); }
  function frac(a, b) { return '<tspan class="it">' + a + "</tspan>/" + b; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.d / 0.25, ax = k * PA[0], ay = k * PA[1], rx = PP[0] - ax, ry = PP[1] - ay;
      var r2 = rx * rx + ry * ry, rp2 = PP[0] * PP[0] + PP[1] * PP[1];
      var md2 = v.d * v.d;
      return { d: v.d, ax: ax, ay: ay, md2: md2, i: 1 / 12 + md2, rr: r2 - (rp2 - 2 * (PP[0] * ax + PP[1] * ay) + ax * ax + ay * ay),
        say: v.d === 0 ? "centre" : v.d === 0.5 ? "end" : "moved" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a): the body, the piece dm, r' from C, r from A, and d from C to A
      out.push('<polygon class="ground" points="' + SHAPE.map(function (p) { return f(AX(p[0])) + "," + f(AY(p[1])); }).join(" ") + '"/>');
      var px = AX(PP[0]), py = AY(PP[1]), ax = AX(m.ax), ay = AY(m.ay);
      out.push(arrow("vel", CX, CY, px, py, 3.6));
      out.push(tx("lab", CX + 0.5 * (px - CX) - 8, CY + 0.5 * (py - CY) + 12, bold("r") + "′", "end"));
      if (v.d > 0) {
        out.push(arrow("vel", CX, CY, ax, ay));
        if (v.d >= 0.06) out.push(tx("lab", CX + 0.55 * (ax - CX) - 2, CY + 0.55 * (ay - CY) + 15, bold("d")));
      }
      if (Math.hypot(px - ax, py - ay) > 4) out.push(arrow("force", ax, ay, px, py, 3.6));
      var mx = (ax + px) / 2, my = (ay + py) / 2;
      out.push(tx("lab a", mx + 8, my - 2, bold("r"), "start"));
      out.push(circ("soft", px, py, 3.2), tx("lab", px - 7, py + 4, '<tspan class="it">d</tspan><tspan class="it">m</tspan>', "end"));
      out.push(axis("dot", CX, CY), axis("dot-a", ax, ay));
      out.push(tx("lab", CX - 6, CY + 15, "C", "end"), tx("lab a", ax + 6, ay + 15, "A", "start"));
      out.push(tx("lab", 4, 12, "(a)", "start"), tx("lab", L - 40, 12, "(b)", "start"));
      // (b): the parabola, the marked points of the still picture and the point of the reader's d
      out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, T - 6));
      [[0.25, frac("L", 4)], [0.5, frac("L", 2)]].forEach(function (k) {
        out.push(ln("tick", X(k[0]), B, X(k[0]), B + 3), tx("num", X(k[0]), B + 14, k[1]));
      });
      out.push(tx("num", L, B + 14, "0"));
      [[1 / 12, "1/12"], [1 / 3, "1/3"]].forEach(function (k) {
        out.push(ln("tick", L - 3, Y(k[0]), L, Y(k[0])), tx("num", L - 5, Y(k[0]) + 3.5, k[1], "end"));
      });
      out.push(tx("lab", R + 8, B + 4, '<tspan class="it">d</tspan>', "start"));
      out.push(tx("lab", L + 4, T - 6, '<tspan class="it">I</tspan> (<tspan class="it">M</tspan><tspan class="it">L</tspan>²)', "start"));
      var pts = [];
      for (var k = 0; k <= 50; k++) pts.push(f(X(k / 100)) + "," + f(Y(1 / 12 + k * k / 10000)));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", X(v.d), B, X(v.d), Y(m.i)), ln("ref", L, Y(m.i), X(v.d), Y(m.i)));
      [0, 0.25, 0.5].forEach(function (d) { out.push(circ("dot", X(d), Y(1 / 12 + d * d), 2.2)); });
      out.push(circ("dot-a", X(v.d), Y(m.i), 3.6));
      return out.join("");
    },
  };
})());
