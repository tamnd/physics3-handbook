/* E1, chapter 9, fig:mmt-domains. A sketch of the domains of a square crystal of iron, seen from above, in a field H
   to the right, in relative units from 0 to 10. As in figs/E1/e1-09-domains.py, the four walls meet at the point
   (0.5, c) of the unit square, and the net magnetization is the sum of the domain areas times their unit vectors.
   From H = 0 to 6.25 the walls move: c = 0.5 + 0.08 H, so M/M_s = c - 0.5 = 0.08 H, and the top domain, against H,
   is gone at H = 6.25. From 6.25 to 10 the magnetization of the two side domains turns toward H by the angle
   90 degrees (H - 6.25)/3.75, so M/M_s = 0.5 + 0.5 sin(angle), and at H = 10 one domain along H fills the crystal.
   It is a sketch, not a simulation of the walls. The start value, H = 4, gives c = 0.82, panel (b) of the still
   picture; H = 0 and 10 give panels (a) and (c), the grey dots of the graph. */
phbFigure("domains", (function () {
  var W = 450, H = 226, SX = 40, SY = 206, SS = 150;              // the square: lower left corner and side, px
  var GX0 = 272, GX1 = 432, GY0 = 186, GY1 = 46;                    // the graph of M/M_s against H
  var DIRS = [[1, 0], [0, 1], [-1, 0], [0, -1]];                    // bottom, right, top, left (y up)
  function sx(x) { return SX + SS * x; }
  function sy(y) { return SY - SS * y; }
  function gx(h) { return GX0 + (GX1 - GX0) * h / 10; }
  function gy(m) { return GY0 - (GY0 - GY1) * m; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 6, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }

  // the state for the field h: the height c of the meeting point, the turn of the side domains, and M/M_s
  function state(h) {
    if (h <= 6.25) return { c: 0.5 + 0.08 * h, phi: 0, M: 0.08 * h };
    var phi = Math.PI / 2 * (h - 6.25) / 3.75;
    return { c: 1, phi: phi, M: 0.5 + 0.5 * Math.sin(phi) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v.H), say = v.H === 0 ? "none" : v.H < 6.25 ? "walls" : v.H < 10 ? "turn" : "one";
      return { H: v.H, M: s.M, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      var s = state(v.H), p = [0.5, s.c];
      out.push('<rect class="ground" x="' + f(sx(0)) + '" y="' + f(sy(1)) + '" width="' + SS + '" height="' + SS + '"/>');
      var polys = [[[0, 0], [1, 0], p], [[1, 0], [1, 1], p], [[1, 1], [0, 1], p], [[0, 1], [0, 0], p]];
      var dirs = [DIRS[0], [Math.sin(s.phi), Math.cos(s.phi)], DIRS[2], [Math.sin(s.phi), -Math.cos(s.phi)]];
      if (v.H < 10) {
        // the walls: from each corner to the meeting point
        [[0, 0], [1, 0], [1, 1], [0, 1]].forEach(function (q) {
          if (Math.abs(q[1] - p[1]) > 1e-9 || Math.abs(q[0] - p[0]) > 1e-9) out.push(ln("line", sx(q[0]), sy(q[1]), sx(p[0]), sy(p[1])));
        });
        polys.forEach(function (poly, i) {
          var a = 0.5 * Math.abs((poly[1][0] - poly[0][0]) * (poly[2][1] - poly[0][1]) - (poly[2][0] - poly[0][0]) * (poly[1][1] - poly[0][1]));
          if (a < 0.03) return;                                       // a domain too thin for an arrow
          var g = [(poly[0][0] + poly[1][0] + poly[2][0]) / 3, (poly[0][1] + poly[1][1] + poly[2][1]) / 3], L = 0.11;
          out.push(arrow("force", sx(g[0] - L * dirs[i][0]), sy(g[1] - L * dirs[i][1]), sx(g[0] + L * dirs[i][0]), sy(g[1] + L * dirs[i][1])));
        });
      } else {
        [0.25, 0.5, 0.75].forEach(function (y) { out.push(arrow("force", sx(0.25), sy(y), sx(0.75), sy(y))); });
      }
      // the field above the square, its length in proportion to H
      if (v.H === 0) out.push(tx("lab", sx(0.5), 30, vi ? "không có từ trường" : "no field"));
      else {
        out.push(arrow("vel", sx(0.5) - 5 * v.H, 26, sx(0.5) + 5 * v.H, 26));
        out.push(tx("lab vel", sx(0.5) + 5 * v.H + 5, 30, "H", "start"));
      }
      // the graph of the net magnetization against H, with the three panels of the still picture as grey dots
      [0.5, 1].forEach(function (y) { out.push(ln("grid", GX0, gy(y), GX1, gy(y))); });
      [0, 0.5, 1].forEach(function (y) { out.push(tx("num", GX0 - 4, gy(y) + 3.5, t.num(y, 1), "end")); });
      [0, 5, 10].forEach(function (h) { out.push(ln("tick", gx(h), GY0, gx(h), GY0 + 4), tx("num", gx(h), GY0 + 14, String(h))); });
      out.push(ln("axis", GX0, GY0, GX1 + 6, GY0), ln("axis", GX0, GY0, GX0, GY1 - 12));
      out.push(tx("lab", GX0 - 26, GY1 - 20, '<tspan class="it">M</tspan>/<tspan class="it">M</tspan><tspan class="sub" dy="3">s</tspan>', "start"));
      out.push(tx("lab vel", GX1, GY0 + 28, "H", "end"));
      var pts = [];
      for (k = 0; k <= 200; k++) pts.push(f(gx(k / 20)) + "," + f(gy(state(k / 20).M)));
      out.push('<polyline class="muted" points="' + pts.join(" ") + '"/>');
      [0, 4, 10].forEach(function (h) { out.push(circ("body", gx(h), gy(state(h).M), 2.4)); });
      out.push(ln("ref", gx(6.25), GY0, gx(6.25), gy(1)));
      out.push(tx("num", gx(3.0), gy(1) + 4, vi ? "vách dịch chuyển" : "walls move"));
      out.push(tx("num", gx(8.5), gy(0.25), vi ? "mômen quay" : "moments turn"));
      out.push(circ("dot-a", gx(v.H), gy(m.M), 3.6));
      return out.join("");
    },
  };
})());
