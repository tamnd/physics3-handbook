/* F3, chapter 1, fig:vec-dot-angles. a (length 2) along x and b (length 1.5) at the angle of the slider, as in the
   still program figs/F3/f3-01-dot-angles.py. Left: the two arrows, the angle, the component b cos(theta) of b along a
   as a shaded bar on the line of a, and a dashed line from the tip of b to its foot. Right: a.b = 3 cos(theta) for 0 to
   180 degrees, grey dots at the four angles of the still picture (0, 60, 90, 120) and the accent dot at the slider. */
phbFigure("dot-turn", (function () {
  var LA = 2, LB = 1.5, K = 54, W = 600, H = 206, OX = 118, OY = 132;
  var GX0 = 340, GX1 = 580, GY0 = 166, GY1 = 26;      // the graph: theta 0 .. 180, a.b -3.3 .. 3.3

  function f(x) { return Number(x).toFixed(2); }
  function r9(x) { return Math.abs(x) < 1e-12 ? 0 : x; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function bold(s) { return '<tspan font-weight="bold">' + s + "</tspan>"; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = 7, w = 3.2;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function GX(th) { return GX0 + (GX1 - GX0) * th / 180; }
  function GY(y) { return GY0 + (GY1 - GY0) * (y + 3.3) / 6.6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = r9(LB * Math.cos(v.th * Math.PI / 180));
      return { comp: c, dot: r9(LA * c), say: c > 0 ? "pos" : c < 0 ? "neg" : "zero" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, pts = [];
      var r = v.th * Math.PI / 180, bx = OX + K * LB * Math.cos(r), by = OY - K * LB * Math.sin(r), fx = OX + K * m.comp;
      var lift = v.th < 8 ? 7 * (8 - v.th) / 8 : v.th > 172 ? 7 * (v.th - 172) / 8 : 0;   // b a little above a near 0 and 180
      // the line of a, the component bar, the dashed drop and the right angle at its foot
      out.push(ln("grid", OX - K * LB - 12, OY, OX + K * LA + 14, OY));
      if (Math.abs(m.comp) > 1e-9) {
        out.push('<rect class="soft" x="' + f(Math.min(OX, fx)) + '" y="' + f(OY - 3) + '" width="' + f(Math.abs(fx - OX)) + '" height="6"/>');
      }
      if (v.th > 5 && v.th < 175) {
        out.push(ln("ref", bx, by - lift, fx, OY));
        if (v.th !== 90) {
          var s = 6, sx = v.th < 90 ? 1 : -1;
          out.push('<polyline class="muted" points="' + f(fx + sx * s) + "," + f(OY) + " " + f(fx + sx * s) + "," + f(OY - s) +
            " " + f(fx) + "," + f(OY - s) + '"/>');
        }
      }
      // the arrows, the angle and the labels
      out.push(arrow("vel", OX, OY, OX + K * LA, OY), arrow("vel", OX, OY - lift, bx, by - lift));
      if (v.th === 90) {
        out.push('<polyline class="muted" points="' + f(OX + 9) + "," + f(OY) + " " + f(OX + 9) + "," + f(OY - 9) + " " +
          f(OX) + "," + f(OY - 9) + '"/>');
      } else if (v.th > 0) {
        var ra = 20, large = 0;
        out.push('<path class="muted" d="M ' + f(OX + ra) + " " + f(OY) + " A " + ra + " " + ra + " 0 " + large + " 0 " +
          f(OX + ra * Math.cos(r)) + " " + f(OY - ra * Math.sin(r)) + '"/>');
        out.push(tx("lab it", OX + 31 * Math.cos(r / 2), OY - 31 * Math.sin(r / 2) + 4, "θ"));
      }
      out.push(tx("lab", OX + K * LA + 4, OY + 16, bold("a"), "end"));
      var nb = v.th > 170 ? [0, -1] : [-Math.sin(r), -Math.cos(r)];   // the side of b away from a
      out.push(tx("lab", (OX + bx) / 2 + 11 * nb[0], (OY + by) / 2 - lift + 11 * nb[1] + 4, bold("b"),
        nb[0] < -0.35 ? "end" : nb[0] > 0.35 ? "start" : "middle"));
      if (Math.abs(m.comp) > 0.2) {
        out.push(tx("lab a", (OX + fx) / 2, OY + 17, '<tspan class="it">b</tspan> cos <tspan class="it">θ</tspan>'));
      }
      // the graph
      out.push(ln("grid", GX0, GY(0), GX1, GY(0)));
      out.push(ln("axis", GX0, GY0, GX1, GY0), ln("axis", GX0, GY0, GX0, GY1));
      [0, 60, 90, 120, 180].forEach(function (a) {
        out.push(ln("tick", GX(a), GY0, GX(a), GY0 + 4), tx("num", GX(a), GY0 + 15, a + "°"));
      });
      [-3, -1.5, 0, 1.5, 3].forEach(function (y) {
        out.push(ln("tick", GX0 - 4, GY(y), GX0, GY(y)), tx("num", GX0 - 6, GY(y) + 3.5, t.num(y, y % 1 ? 1 : 0), "end"));
      });
      out.push(tx("lab it", GX1, GY0 + 30, "θ", "end"), tx("lab", GX0 - 8, GY1 - 10, bold("a") + " · " + bold("b"), "end"));
      for (i = 0; i <= 180; i += 2) pts.push(f(GX(i)) + "," + f(GY(3 * Math.cos(i * Math.PI / 180))));
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", GX(140), GY(3 * Math.cos(140 * Math.PI / 180)) - 10, "3 cos <tspan class=\"it\">θ</tspan>", "start"));
      out.push(ln("ref", GX(v.th), GY0, GX(v.th), GY(m.dot)), ln("ref", GX0, GY(m.dot), GX(v.th), GY(m.dot)));
      [0, 60, 90, 120].forEach(function (a) {
        out.push('<circle class="muted" cx="' + f(GX(a)) + '" cy="' + f(GY(3 * Math.cos(a * Math.PI / 180))) + '" r="3"/>');
      });
      out.push('<circle class="dot-a" cx="' + f(GX(v.th)) + '" cy="' + f(GY(m.dot)) + '" r="3.5"/>');
      if (v.th <= 90) out.push(tx("lab a", GX(v.th) + 8, GY(m.dot) - 8, t.num(m.dot, 2), "start"));
      else out.push(tx("lab a", GX0 + 6, GY(m.dot) - 5, t.num(m.dot, 2), "start"));
      return out.join("");
    },
  };
})());
