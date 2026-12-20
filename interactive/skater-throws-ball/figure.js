/* M1, chapter 5, fig:skater-throws-ball. A person of mass m_p on a skateboard holds a ball of mass m_b, 0.4 m in
   front of the middle of the board (x = 0), and throws it forward at v. The momentum of the two stays zero, so the
   person rolls back at v_p = m_b v/m_p. One second after the throw the person is at x_p = -v_p (1 s) and the ball at
   x_b = 0.4 m + v (1 s), as in figs/M1/m1-05-skater-throws-ball.py, and the centre of mass, (m_p x_p + m_b x_b)/(m_p +
   m_b), is where it was before the throw, m_b (0.4 m)/(m_p + m_b). The arrows give the two velocities at 10 px for
   each m/s, with their values; the dashed line is the centre of mass. */
phbFigure("skater-throws-ball", (function () {
  var HAND = 0.4, W = 360, H = 136, GY = 104, S = 28, OX = 160, KV = 10;   // S px for 1 m; x = 0 at OX
  function X(x) { return OX + S * x; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vp = v.mb * v.v / v.mp, xp = -vp, xb = HAND + v.v;
      return { vp: vp, p: v.mb * v.v, xp: xp, xb: xb, xcm: v.mb * HAND / (v.mp + v.mb),
        xcm1: (v.mp * xp + v.mb * xb) / (v.mp + v.mb), say: "back" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      // the ground, with the scale of x
      out.push(ln("axis", X(-5), GY, X(6), GY));
      for (k = -5; k <= 6; k++) {
        out.push(ln("tick", X(k), GY, X(k), GY + 4));
        if (k % 2 === 0) out.push(tx("num", X(k), GY + 14, t.num(k, 0).replace("-", "−")));
      }
      out.push(tx("num", X(6), GY + 26, '<tspan class="it">x</tspan> (m)', "end"));
      // the centre of mass, where it was before the throw
      var xc = X(m.xcm);
      out.push(ln("ref", xc, GY, xc, GY - 74), tx("lab", xc, GY - 79, vi ? "khối tâm" : "centre of mass"));
      // the person on the board, one second after the throw, with the arm still forward
      var px = X(m.xp);
      out.push('<rect class="body" x="' + f(px - 14) + '" y="' + (GY - 7) + '" width="28" height="3"/>');
      out.push(circ("dot", px - 9, GY - 2, 2), circ("dot", px + 9, GY - 2, 2));
      out.push('<polyline class="line" points="' + f(px - 6) + "," + (GY - 7) + " " + f(px) + "," + (GY - 27) + " " +
        f(px + 6) + "," + (GY - 7) + '"/>');
      out.push(ln("line", px, GY - 27, px, GY - 46), ln("line", px, GY - 42, px + 12, GY - 35));
      out.push(circ("body", px, GY - 52, 5.5));
      // its velocity, back, with the value left of the arrow, or over it near the left edge
      var lp = KV * m.vp, tip = px - 2 - lp;
      if (lp >= 3) out.push(arrow("vel", px - 2, GY - 66, tip, GY - 66));
      var lx = Math.min(tip, px - 2) - 4, ptext = t.num(m.vp, 2) + " m/s";
      out.push(lx > 48 ? tx("lab", lx, GY - 62, ptext, "end") : tx("lab", px - 2 - lp / 2, GY - 71, ptext));
      // the ball, its size growing with the mass, and its velocity
      var bx = X(m.xb), r = 3 + 4 * Math.pow(v.mb / 30, 1 / 3);
      out.push(circ("soft", bx, GY - 36, r));
      out.push(arrow("force", bx - KV * v.v / 2, GY - 36 - r - 8, bx + KV * v.v / 2, GY - 36 - r - 8));
      out.push(tx("lab a", bx, GY - 36 - r - 14, t.num(v.v, 1) + " m/s"));
      return out.join("");
    },
  };
})());
