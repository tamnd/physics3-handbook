/* S14, chapter 6, fig:inr-galileo-ramps. Galileo's two ramps with no friction and no air [galilei1914, p. 217]: a
   ball starts from rest at the height h = 0.30 m on the first ramp and rolls up the second ramp to the same height,
   whatever its slope. The reader sets the slope of the second ramp as its rise s for each metre along it (no angle):
   from S1 = 0.6, the slope of the first ramp, to 0, a flat ramp. Along the second ramp the ball rolls d = h / s before
   it stops, and the ramp rises 1 cm for each n = 1/s cm; with s = 0 there is no such point, and the ball rolls on.
   The exercise on fig:inr-galileo-ramps (GAL_H and GAL_SLOPES of figs/S14/_s14_06c.py) gives s = 0.25, 0.05 and
   0.001: 1.2 m, 6 m and 300 m.
   The drawing is to scale (PX px for each metre). The first ramp, a wedge of the floor, goes down to the bottom at
   XB; the second ramp is a line from there; the dashed line is the height of the start, as in the still
   figs/S14/s14-06-galileo-ramps.py. The ramps of the exercise and the ramp as steep as the first are drawn thin, as
   the other ramps of the still; the gentlest is left out when the ramp set is as gentle. A ball stops on the dashed line where the ramp reaches it; when that point is off
   the drawing, a note at the right gives its distance. On a flat ramp the ball has an open arrow: it rolls on. */
phbFigure("inr-galileo-ramps", (function () {
  var HM = 0.30, S1 = 0.6, TOL = 1e-9;
  var W = 500, H = 152, PX = 260, GY = 130, R = 7;
  var HP = HM * PX, XL = 70, XB = XL + PX * HM * Math.sqrt(1 - S1 * S1) / S1, XE = 490, DY = GY - HP - R;
  var GHOSTS = [0.6, 0.25, 0.05];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // a name of two lines, the second on the height y
  function name(c, x, y, lines, anchor) {
    var s = "";
    lines.forEach(function (l, i) { s += '<tspan x="' + f(x) + '" y="' + f(y - 13 * (lines.length - 1 - i)) + '">' + l +
      "</tspan>"; });
    return '<text class="' + c + '" text-anchor="' + (anchor || "start") + '">' + s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, n), w = 3, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function ball(c, x, y) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + R + '"/>'; }
  // the second ramp of slope s: the point at the distance L px along it from the bottom
  function along(s, L) { return [XB + L * Math.sqrt(1 - s * s), GY - L * s]; }
  // the end of a drawn ramp: a little past the height of the start, or the edge of the drawing
  function end(s) {
    var c = Math.sqrt(1 - s * s), L = s > TOL ? 1.12 * HP / s : Infinity;
    return along(s, Math.min(L, (XE - XB) / c));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.s, flat = s < TOL;
      return { s: s, h: HM, n: flat ? null : 1 / s, d: flat ? null : HM / s,
        say: flat ? "flat" : Math.abs(s - S1) < TOL ? "same" : "slope" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, s = v.s, c = Math.sqrt(1 - s * s);
      // the floor and the first ramp, a wedge of it
      out.push('<polygon class="ground" points="' + f(XL) + "," + f(GY - HP) + " " + f(XB) + "," + f(GY) + " " + f(XL) +
        "," + f(GY) + '"/>');
      out.push(ln("line", XL, GY, XE, GY));
      for (i = XL + 6; i <= XE; i += 9) out.push(ln("tick", i, GY, i - 5, GY + 6));
      // the height of the start, with its size
      out.push(ln("alt", XL - 6, DY, XE, DY));
      out.push(arrow("vel", XL - 16, GY - HP / 2, XL - 16, GY - HP), arrow("vel", XL - 16, GY - HP / 2, XL - 16, GY));
      out.push(name("lab", XL - 22, GY - HP / 2 + 10, ['<tspan class="it">h</tspan> =', t.num(HM, 2) + " m"], "end"));
      out.push(tx("num", XB - 50, DY - 6, vi ? "cùng độ cao" : "same height", "start"));
      // the ball at the start, on the first ramp
      var c1 = Math.sqrt(1 - S1 * S1), p = [XL + 0.05 * (XB - XL), GY - HP + 0.05 * HP];
      var b0 = [p[0] + R * S1, p[1] - R * c1];
      out.push(ball("fill-ink", b0[0], b0[1]), tx("lab", b0[0], b0[1] - R - 5, vi ? "xuất phát" : "start"));
      // the other ramps of the still and of the exercise, thin
      GHOSTS.forEach(function (g) {
        if (Math.abs(g - s) < 1e-6 || (g < 0.1 && s < 0.1)) return;
        var e = end(g);
        out.push(ln("muted", XB, GY, e[0], e[1]));
      });
      // the second ramp that the reader sets, and the ball where it stops
      if (m.say === "flat") {
        out.push(ln("line", XB, GY, XE, GY, ' style="stroke-width:2.2"'));
        var bx = 392, by = GY - R;
        out.push(ball("soft", bx, by));
        var hl = 7, x0 = bx + R + 5, x1 = x0 + 40, y = by;
        out.push('<polygon class="soft" points="' + [[x0, y - 2.4], [x1 - hl, y - 2.4], [x1 - hl, y - 5.5], [x1, y],
          [x1 - hl, y + 5.5], [x1 - hl, y + 2.4], [x0, y + 2.4]].map(function (q) { return f(q[0]) + "," + f(q[1]); })
          .join(" ") + '"/>');
        out.push(tx("lab", bx, by - R - 6, vi ? "lăn mãi" : "rolls on", "end"));
      } else {
        var e = end(s), stop = along(s, HP / s), bc = [stop[0] + R * s, stop[1] - R * c];
        out.push(ln("line", XB, GY, e[0], e[1], ' style="stroke-width:2.2"'));
        if (bc[0] + R <= XE + 1) {
          out.push(ball("soft", bc[0], bc[1]));
        } else {
          out.push(name("lab", XE, DY - 8, vi ? ["bóng dừng ở " + t.num(m.d, 2) + " m", "dọc theo máng, ngoài hình →"]
            : ["the ball stops " + t.num(m.d, 2) + " m", "along the ramp, off the picture →"], "end"));
        }
      }
      return out.join("");
    }
  };
})());
