/* E1, chapter 2, fig:efl-opening. The field lines of the charges +2q at (-1, 0) and q2 at (1, 0), in the box
   (-4.2, 7.2) x (-3.05, 3.05), computed as in the still program figs/E1/e1-02-opening.py with the helpers of
   figs/E1/_e1_02.py: 12 lines for each unit of a positive charge, traced along E/|E| by RK4 steps of 0.015 times
   the distance to the nearest charge (at least 1), from 0.13 off the charge, until they come within 0.13 of a charge
   or leave the box (-12, 14) x (-12, 12). The field is zero on the axis at x0 = (1 + s)/(1 - s) for q2 < 0 and at
   x0 = (1 - s)/(1 + s) for q2 > 0, with s = sqrt(|q2|/(2q)). The dashed grey separatrix runs through that point. Of
   the 24 lines of +2q, 12|q2|/q end on a negative q2, and 12(2 + q2/q) lines go away, as the lines of the net
   charge. At q2 = -q it is the still picture: 12 lines end on -q and the field is zero at x = 5.83. */
phbFigure("fieldlines-map", (function () {
  var BOX = [-4.2, 7.2, -3.05, 3.05], FAR = [-12, 14, -12, 12], R0 = 0.13, H0 = 0.015, NMAX = 4000, PER = 12;
  var S = 30, PAD = 3, W = S * (BOX[1] - BOX[0]) + 2 * PAD, H = S * (BOX[3] - BOX[2]) + 2 * PAD;

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return PAD + S * (x - BOX[0]); }
  function Y(y) { return PAD + S * (BOX[3] - y); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function unit(cs, x, y, sign) {
    var ex = 0, ey = 0;
    for (var i = 0; i < cs.length; i++) {
      var dx = x - cs[i][1], dy = y - cs[i][2], d2 = dx * dx + dy * dy, g = cs[i][0] / (d2 * Math.sqrt(d2));
      ex += g * dx; ey += g * dy;
    }
    var n = Math.hypot(ex, ey);
    return n === 0 ? null : [sign * ex / n, sign * ey / n];
  }
  // a field line from (x, y) along sign E; the points and the index of the charge where it ends (or -1)
  function trace(cs, x, y, sign, h, nmax, stop) {
    var pts = [[x, y]];
    for (var n = 0; n < nmax; n++) {
      var dmin = 1e9;
      for (var i = 0; i < cs.length; i++) dmin = Math.min(dmin, Math.hypot(x - cs[i][1], y - cs[i][2]));
      var hh = h * Math.max(1, dmin);
      var k1 = unit(cs, x, y, sign); if (!k1) break;
      var k2 = unit(cs, x + 0.5 * hh * k1[0], y + 0.5 * hh * k1[1], sign); if (!k2) break;
      var k3 = unit(cs, x + 0.5 * hh * k2[0], y + 0.5 * hh * k2[1], sign); if (!k3) break;
      var k4 = unit(cs, x + hh * k3[0], y + hh * k3[1], sign); if (!k4) break;
      x += hh * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6;
      y += hh * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6;
      pts.push([x, y]);
      if (n > 2) {
        for (i = 0; i < cs.length; i++) {
          var d = Math.hypot(x - cs[i][1], y - cs[i][2]);
          if (d < stop) {
            pts.push([cs[i][1] + 0.7 * stop * (x - cs[i][1]) / d, cs[i][2] + 0.7 * stop * (y - cs[i][2]) / d]);
            return { pts: pts, end: i };
          }
        }
      }
      if (!(FAR[0] <= x && x <= FAR[1] && FAR[2] <= y && y <= FAR[3])) return { pts: pts, end: -1 };
    }
    return { pts: pts, end: -1 };
  }
  function inside(p, m) { return p[0] >= BOX[0] - m && p[0] <= BOX[1] + m && p[1] >= BOX[2] - m && p[1] <= BOX[3] + m; }
  // the pieces of a line inside the box (widened by m), with the points at least step apart
  function pieces(pts, m, step) {
    var out = [], cur = [];
    for (var i = 0; i < pts.length; i++) {
      if (!inside(pts[i], m)) { if (cur.length > 1) out.push(cur); cur = []; continue; }
      var l = cur[cur.length - 1];
      if (!l || i === pts.length - 1 || Math.hypot(pts[i][0] - l[0], pts[i][1] - l[1]) >= step) cur.push(pts[i]);
    }
    if (cur.length > 1) out.push(cur);
    return out;
  }
  function poly(c, p) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); }).join(" ") +
      '"/>';
  }
  // an arrowhead at the fraction fr of the arc length of the longest visible part of a line
  function head(pts) {
    var vis = pieces(pts, 0, 0), best = null, bl = 0;
    vis.forEach(function (v) {
      var l = 0;
      for (var i = 1; i < v.length; i++) l += Math.hypot(v[i][0] - v[i - 1][0], v[i][1] - v[i - 1][1]);
      if (l > bl) { bl = l; best = v; }
    });
    if (!best || best.length < 3) return "";
    var s = 0, k = 1;
    for (k = 1; k < best.length - 1; k++) {
      s += Math.hypot(best[k][0] - best[k - 1][0], best[k][1] - best[k - 1][1]);
      if (s >= 0.4 * bl) break;
    }
    var p = best[k - 1], q = best[k + 1], m = best[k], dx = X(q[0]) - X(p[0]), dy = Y(q[1]) - Y(p[1]);
    var n = Math.hypot(dx, dy) || 1, ux = dx / n, uy = dy / n, tx0 = X(m[0]) + 2.5 * ux, ty0 = Y(m[1]) + 2.5 * uy;
    var bx = tx0 - 5 * ux, by = ty0 - 5 * uy;
    return '<polygon class="fill-ink" points="' + f(tx0) + "," + f(ty0) + " " + f(bx - 2.2 * uy) + "," + f(by + 2.2 * ux) +
      " " + f(bx + 2.2 * uy) + "," + f(by - 2.2 * ux) + '"/>';
  }
  function zero(q) {
    if (q === 0 || q === -2) return null;
    var s = Math.sqrt(Math.abs(q) / 2);
    return q < 0 ? (1 + s) / (1 - s) : (1 - s) / (1 + s);
  }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var q = v.q;
      return { ends: q < 0 ? Math.round(PER * Math.abs(q)) : 0, away: Math.round(PER * (2 + q)), x0: zero(q),
        say: q === 0 ? "none" : (q === -2 ? "dipole" : (q < 0 ? "neg" : "pos")) };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'];
      var all = [[2, -1, 0], [v.q, 1, 0]], cs = all.filter(function (c) { return c[0] !== 0; });
      // the field lines from the positive charges
      cs.forEach(function (c) {
        if (c[0] <= 0) return;
        var n = Math.round(PER * c[0]);
        for (var j = 0; j < n; j++) {
          var a = 2 * Math.PI * (j + 0.5) / n;
          var r = trace(cs, c[1] + R0 * Math.cos(a), c[2] + R0 * Math.sin(a), 1, H0, NMAX, R0);
          pieces(r.pts, 0.3, 0.03).forEach(function (p) { out.push(poly("axis", p)); });
          out.push(head(r.pts));
        }
      });
      // the separatrix through the zero of the field, and the axis through it
      var x0 = m.x0;
      if (x0 !== null) {
        var sg = v.q < 0 ? -1 : 1;
        [1, -1].forEach(function (sy) {
          var r = trace(cs, x0, sy * 0.002, sg, 0.01, 20000, R0);
          pieces(r.pts, 0.3, 0.03).forEach(function (p) { out.push(poly("ref", p)); });
        });
        if (v.q < 0) out.push(poly("ref", [[1 + R0 + 0.02, 0], [BOX[1] + 0.3, 0]]));
        else out.push(poly("ref", [[-1 + R0 + 0.02, 0], [1 - R0 - 0.02, 0]]));
      }
      // the charges and their names
      all.forEach(function (c, i) {
        var cx = X(c[1]), cy = Y(c[2]), r = S * 0.17;
        out.push('<circle class="' + (c[0] > 0 ? "soft" : "body") + '" cx="' + f(cx) + '" cy="' + f(cy) + '" r="' + f(r) + '"/>');
        if (c[0] !== 0) out.push(tx(c[0] > 0 ? "lab a" : "lab", cx, cy + 4, c[0] > 0 ? "+" : "−"));
      });
      var a = Math.abs(v.q), name = v.q === 0 ? "0" : (v.q > 0 ? "+" : "−") + (a === 1 ? "" : t.num(a, a % 1 ? 1 : 0)) +
        '<tspan class="it">q</tspan>';
      out.push(tx("lab", X(-1) - 7, Y(0) - 9, '+2<tspan class="it">q</tspan>', "end"));
      out.push(tx("lab", X(1) + 7, Y(0) - 9, name, "start"));
      // the point where E = 0
      if (x0 !== null && x0 > BOX[0] && x0 < BOX[1]) {
        out.push('<circle class="body" cx="' + f(X(x0)) + '" cy="' + f(Y(0)) + '" r="2.6"/>');
        out.push(tx("lab", X(x0) + (x0 > 6 ? -5 : 5), Y(0) + 15, '<tspan font-weight="bold">E</tspan> = 0',
          x0 > 6 ? "end" : "start"));
      }
      return out.join("");
    },
  };
})());
