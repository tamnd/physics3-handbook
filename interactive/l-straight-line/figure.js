/* M1, chapter 9, fig:l-straight-line. The drawing of figs/M1/m1-09-l-straight-line.py: the line y = D = 1.2 m, O at
   (0.3, 0), and the marks t_0 ... t_4 at x = -2.4, -1.2, 0, 1.2, 2.4 m. The puck moves at 1.2 m/s, so at the time t
   it is at x = -2.4 + 1.2 t. The marks it has passed, the triangles swept between them (shaded in turn, as in the
   still picture) and the part of the next triangle swept so far are drawn, with p at the puck. r is the distance of
   the puck from O, phi the angle between r = (x - 0.3, D) and p along +x, and r sin phi the lever arm, which is D at
   every t. The area swept since t_0 is D (x + 2.4)/2. */
phbFigure("l-straight-line", (function () {
  var D = 1.2, OX = 0.3, X0 = -2.4, V = 1.2, XS = [-2.4, -1.2, 0.0, 1.2, 2.4];
  var W = 360, H = 112, S = 42, PX = 146, Y0 = 34;              // S px for one metre
  function X(x) { return PX + S * x; }
  function Y(y) { return Y0 + S * (D - y); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(7, n), w = 3.4, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, ' stroke-width="2"') + '<polygon class="' + c + ' head" points="' + f(x2) + "," +
      f(y2) + " " + f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  // the distance of the point (px, py) from the segment (ax, ay)-(bx, by)
  function dseg(px, py, ax, ay, bx, by) {
    var dx = bx - ax, dy = by - ay, u = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy);
    u = Math.max(0, Math.min(1, u));
    return Math.hypot(px - ax - u * dx, py - ay - u * dy);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = X0 + V * v.t, rx = x - OX;
      var r = Math.hypot(rx, D), phi = Math.atan2(D, rx);
      return { t: v.t, x: x, r: r, phi: phi * 180 / Math.PI, arm: r * Math.sin(phi), area: D * (x - X0) / 2,
        say: v.t === 0 ? "start" : Math.abs(rx) < 1e-9 ? "nearest" : "moving" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var ox = X(OX), oy = Y(0), px = X(m.x);
      var done = XS.filter(function (x) { return x <= m.x + 1e-9; });
      // the triangles: the whole ones between the marks passed, and the part of the next one swept so far
      var ends = done.slice();
      if (m.x > done[done.length - 1] + 1e-9) ends.push(m.x);
      for (var k = 0; k + 1 < ends.length; k++) {
        out.push('<polygon class="fill-a" fill-opacity="' + (k % 2 === 0 ? 0.34 : 0.18) + '" points="' + f(ox) + "," +
          f(oy) + " " + f(X(ends[k])) + "," + f(Y0) + " " + f(X(ends[k + 1])) + "," + f(Y0) + '"/>');
      }
      out.push(ln("muted", X(-3.2), Y0, X(3.6), Y0));
      // the lines from O to the marks passed and to the puck
      var segs = [];
      done.concat([m.x]).forEach(function (x) { out.push(ln("line", ox, oy, X(x), Y0, ' stroke-width="1"')); segs.push(X(x)); });
      done.forEach(function (x, j) {
        out.push(circ("dot", X(x), Y0, 2.4));
        out.push(tx("lab", X(x), Y0 - 7, it("t") + sub(String(XS.indexOf(x)))));
      });
      // d: the dashed distance from O to the line, with a right angle, and its label where no line passes
      out.push(ln("ref", ox, oy, ox, Y0), '<polyline class="line" stroke-width="1" points="' + f(ox) + "," + f(Y0 + 6) +
        " " + f(ox + 6) + "," + f(Y0 + 6) + " " + f(ox + 6) + "," + f(Y0) + '"/>');
      var spots = [[8, 0.5], [-8, 0.5], [8, 0.3], [-8, 0.3], [8, 0.72], [-8, 0.72], [-8, 0.88], [16, 0.5]];
      var best = null, bs = -1;
      spots.forEach(function (s) {
        var lx = ox + s[0], ly = Y(s[1] * D), c = 99;
        segs.forEach(function (sx) { c = Math.min(c, dseg(lx, ly, ox, oy, sx, Y0)); });
        if (bs < 6 && c > bs) { best = [lx, ly]; bs = c; }
      });
      out.push(tx("lab", best[0], best[1] + 4, it("d")));
      out.push(circ("dot", ox, oy, 2.4), tx("lab", ox, oy + 14, "O"));
      // the puck and its momentum
      out.push(arrow("force", px, Y0, px + S * 1.0, Y0), circ("dot-a", px, Y0, 4));
      out.push(tx("lab a", px + S * 1.0 - 6, Y0 - 8, bold("p")));
      out.push(tx("lab", X(4.4), Y(0.35), it("L") + " = " + it("d") + "\u2009" + it("p")));
      return out.join("");
    },
  };
})());
