/* M1, chapter 8, fig:v-equals-omega-r. As figs/M1/m1-08-v-equals-omega-r.py: (a) a disc of radius R = 0.15 m (the
   fan blade of ex:fan-tip) turning counterclockwise, with the points at 1/4, 1/2, 3/4 and all of R on the radii at 20
   and 140 degrees, each with its velocity at right angles to the radius, of length in proportion to v = omega r. The
   arrows are grey; the reader's point, at r on the radius at 20 degrees, has its arrow in the accent colour. At the
   start, 1200 turns per minute, the rim arrow is half the radius long, as in the still picture. (b) v against r: the
   line v = omega r through the origin, the four points of one radius on it and the reader's point. */
phbFigure("v-equals-omega-r", (function () {
  var RM = 0.15, W = 360, H = 186, OX = 92, OY = 94, RP = 66;
  var KP = 0.5 * RP / (1200 * Math.PI / 30 * RM);               // px per m/s: the rim arrow at the start is RP/2
  var FR = [0.25, 0.5, 0.75, 1];
  var L = 222, R = 336, T = 22, B = 150, VMAX = 26;             // (b): r from 0 to 1.1 R, v from 0 to 26 m/s
  function X(r) { return L + (R - L) * r / (1.1 * RM); }
  function Y(v) { return B - (B - T) * v / VMAX; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function head(c, x, y, ux, uy, h) {
    var w = 0.55 * h, bx = x - ux * h, by = y - uy * h;
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n);
    return ln(c, x1, y1, x2 - ux * h, y2 - uy * h) + head(c, x2, y2, ux, uy, h);
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.n * Math.PI / 30;
      return { n: v.n, rcm: Math.round(1000 * v.r) / 10, w: w, v: w * v.r, rim: w * RM, say: v.n === 0 ? "rest" : v.r === 0 ? "axis" : "turn" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a): the disc, the two radii, the points and their velocities
      out.push(circ("ground", OX, OY, RP));
      [20, 140].forEach(function (deg) {
        var a = deg * Math.PI / 180, ux = Math.cos(a), uy = -Math.sin(a);   // screen y points down
        out.push(ln("muted", OX, OY, OX + RP * ux, OY + RP * uy));
        FR.forEach(function (fr) {
          // on the reader's radius, a point closer than R/8 to the reader's point gives way to it
          if (deg === 20 && Math.abs(fr * RM - v.r) < RM / 8) return;
          var px = OX + fr * RP * ux, py = OY + fr * RP * uy, len = KP * m.w * fr * RM;
          if (len > 3) out.push(arrow("vel", px, py, px + len * uy, py - len * ux));
          out.push(circ("dot", px, py, 1.8));
        });
      });
      var a = 20 * Math.PI / 180, ux = Math.cos(a), uy = -Math.sin(a);
      var px = OX + RP * v.r / RM * ux, py = OY + RP * v.r / RM * uy, len = KP * m.v;
      if (len > 3) {
        out.push(arrow("force", px, py, px + len * uy, py - len * ux));
        out.push(tx("lab a", px + (len + 9) * uy, py - (len + 9) * ux + 4, '<tspan class="it" font-weight="700">v</tspan>'));
      }
      out.push(circ("dot-a", px, py, 3.2));
      if (v.r >= 0.03) out.push(tx("lab", OX + 0.5 * (px - OX) + 3, OY + 0.5 * (py - OY) + 13, it("r"), "start"));
      out.push(circ("body", OX, OY, 4.2), circ("dot", OX, OY, 1.6));
      if (m.w > 0) {                                                // the sense of the turn, outside the disc
        var rr = RP + 12, a1 = 200 * Math.PI / 180, a2 = 250 * Math.PI / 180;
        var x1 = OX + rr * Math.cos(a1), y1 = OY - rr * Math.sin(a1), x2 = OX + rr * Math.cos(a2), y2 = OY - rr * Math.sin(a2);
        var tux = -Math.sin(a2), tuy = -Math.cos(a2);
        out.push('<path class="line" fill="none" d="M' + f(x1) + " " + f(y1) + " A" + rr + " " + rr + " 0 0 0 " +
          f(x2 - 5 * tux) + " " + f(y2 - 5 * tuy) + '"/>', head("vel", x2, y2, tux, tuy, 6));
        var a3 = 225 * Math.PI / 180;
        out.push(tx("lab", OX + (rr + 6) * Math.cos(a3) - 2, OY - (rr + 6) * Math.sin(a3) + 8, it("ω"), "end"));
      }
      out.push(tx("lab", 6, 12, "(a)", "start"), tx("lab", L - 34, 12, "(b)", "start"));
      // (b): v against r
      out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, T - 6));
      [0.05, 0.1, 0.15].forEach(function (r) {
        out.push(ln("tick", X(r), B, X(r), B + 3), tx("num", X(r), B + 13, t.num(r, 2)));
      });
      [0, 10, 20].forEach(function (s) {
        out.push(ln("tick", L - 3, Y(s), L, Y(s)), tx("num", L - 5, Y(s) + 3.5, String(s), "end"));
      });
      out.push(tx("lab", R + 9, B + 4, it("r"), "start"), tx("num", (L + R) / 2, B + 27, "(m)"));
      out.push(tx("lab", L + 5, T - 4, it("v") + " (m/s)", "start"));
      out.push(ln("path", X(0), Y(0), X(1.1 * RM), Y(m.w * 1.1 * RM)));
      FR.forEach(function (fr) {
        out.push(ln("ref", X(fr * RM), B, X(fr * RM), Y(m.w * fr * RM)), circ("dot", X(fr * RM), Y(m.w * fr * RM), 2.2));
      });
      out.push(circ("dot-a", X(v.r), Y(m.v), 3.6));
      if (m.w > 0) {
        var ex = X(1.1 * RM), ey = Y(m.w * 1.1 * RM);
        out.push(tx("lab a", ex - 4, ey - 8, it("v") + " = " + it("ω") + it("r"), "end"));
      }
      return out.join("");
    },
  };
})());
