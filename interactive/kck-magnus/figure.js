/* B1, chapter 1, fig:kck-curve. The path from above of a football (m = 0.43 kg, d = 0.22 m, air of 1.2 kg/m^3)
   under the Magnus force of eq:kck-magnus, as figs/B1/b1-01-curve.py, for one lift coefficient C_L and a spin axis
   tilted by the angle psi from the vertical, in the plane at right angles to the velocity. The axis stays at right
   angles to the velocity, so the size of the force does not change; its sideways part is F_M cos(psi) and its
   vertical part F_M sin(psi), down when the top of the axis leans toward the side of the turn. On a level path the
   radius in the top view is R = 2m/(rho C_L A cos(psi)) (eq:kck-curve-radius with the sideways part). The solid curve
   is the circle and the dashed curve the parabola y = x^2/(2R) (eq:kck-shift); the vertical lines are the wall at
   9.15 m and the goal line at 25 m. The small drawing shows the ball from behind, the spin axis and the force arrow,
   whose length grows with C_L. A circle that leaves the top of the plot is cut there. */
phbFigure("kck-magnus", (function () {
  var M = 0.43, D = 0.22, RHO = 1.2, AREA = Math.PI * D * D / 4, RAD = Math.PI / 180, V = 25, XW = 9.15, XG = 25;
  var W = 360, H = 224, X0 = 40, X1 = 340, YT = 26, YB = 192, XM = 27, YM = 8;
  function PX(x) { return X0 + (X1 - X0) * x / XM; }
  function PY(y) { return YB - (YB - YT) * y / YM; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, pts) { return '<polyline class="' + c + '" fill="none" points="' + pts.join(" ") + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {   // a line with a filled head at (x2, y2)
    var dx = x2 - x1, dy = y2 - y1, n = Math.sqrt(dx * dx + dy * dy) || 1, ux = dx / n, uy = dy / n;
    var bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<path class="' + c + ' head" d="M ' + f(x2) + " " + f(y2) + " L " + f(bx - 3 * uy) +
      " " + f(by + 3 * ux) + " L " + f(bx + 3 * uy) + " " + f(by - 3 * ux) + ' Z"/>';
  }
  function circleY(r, x) { return r - Math.sqrt(r * r - x * x); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.cos(v.psi * RAD), r = 2 * M / (RHO * v.cl * AREA * c), fm = 0.5 * RHO * v.cl * AREA * V * V;
      var yg = circleY(r, XG);
      return { r: r, yw: circleY(r, XW), yg: yg, fs: fm * c, fz: fm * Math.sin(v.psi * RAD),
        say: yg > 3.66 ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, vi = t.lang === "vi";
      for (k = 2; k <= YM; k += 2) out.push(ln("grid", X0, PY(k), X1, PY(k)));
      for (k = 0; k <= YM; k += 2) out.push(tx("num", X0 - 4, PY(k) + 3.5, String(k), "end"));
      for (k = 0; k <= 25; k += 5) out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 13, String(k)));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 4, YT - 8, '<tspan class="it">y</tspan> (m)', "start"));
      out.push(tx("lab", X1, YB + 26, '<tspan class="it">x</tspan> (m)', "end"));
      [[XW, vi ? "hàng rào" : "wall"], [XG, vi ? "vạch cầu môn" : "goal line"]].forEach(function (q) {
        out.push(ln("muted", PX(q[0]), YB, PX(q[0]), YT), tx("num", PX(q[0]), YT - 4, q[1]));
      });
      // the circle, cut at the top of the plot, and the parabola
      var pc = [], pp = [];
      for (k = 0; k <= 200; k++) {
        x = XM * k / 200;
        var yc = circleY(m.r, x), yp = x * x / (2 * m.r);
        if (yc <= YM) pc.push(f(PX(x)) + "," + f(PY(yc)));
        if (yp <= YM) pp.push(f(PX(x)) + "," + f(PY(yp)));
      }
      out.push(poly("alt", pp), poly("path", pc));
      out.push('<circle class="dot-a" cx="' + f(PX(XG)) + '" cy="' + f(PY(Math.min(m.yg, YM))) + '" r="2.8"/>');
      out.push(tx("lab a", PX(XG) - 5, PY(Math.min(m.yg, YM)) - 5, t.num(m.yg, 2) + " m", "end"));
      // the ball from behind: the spin axis tilted by psi, the top toward the side of the turn (to the left of the
      // drawing, which is the +y side), and the force at right angles to the axis
      var cx = X0 + 52, cy = YT + 50, rb = 15, s = Math.sin(v.psi * RAD), c = Math.cos(v.psi * RAD), L = 70 * v.cl;
      out.push(tx("num", cx, YT + 10, vi ? "nhìn từ phía sau" : "from behind"));
      out.push('<circle class="body" cx="' + f(cx) + '" cy="' + f(cy) + '" r="' + rb + '"/>');
      out.push(arrow("vel", cx + 24 * s, cy + 24 * c, cx - 26 * s, cy - 26 * c));
      out.push(tx("lab it", cx - 26 * s + 6, cy - 26 * c - 2, "ω", "start"));
      out.push(arrow("force", cx, cy, cx - (rb + L) * c, cy + (rb + L) * s));
      out.push(tx("lab a", cx - (rb + L) * c - 4, cy + (rb + L) * s + 13,
        '<tspan class="it">F</tspan><tspan class="sub" dy="3">M</tspan>', "start"));
      return out.join("");
    },
  };
})());
