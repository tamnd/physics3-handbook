/* E1, chapter 4, fig:pot-eq-pair. The equipotentials and the field lines of two point charges at x = -1 and x = +1,
   with k = 1. (a) +q and a right charge qa > 0; (b) +2q and a right charge qb < 0. The levels, grey and dashed, are
   those of the still picture, figs/E1/e1-04-eq-pair.py, found by marching squares on a grid of 220 x 220 cells as
   contour() of the physics kit does. The field lines are those of field_lines() of the kit: 12 for the largest
   charge, from the charges of the larger total sign, by RK4 steps of 0.02 in the arc length. Red: in (a) the level
   through the point where E = 0, x = (1 - sqrt qa)/(1 + sqrt qa); in (b) the level V = 0, where 2/r1 = |qb|/r2, a
   circle of Apollonius with the centre (1 + s^2)/(1 - s^2) and the radius 2s/|1 - s^2|, s = |qb|/2. At qa = 1 and
   qb = -1 it is the still picture: the level V = 2 through the midpoint, and the circle of centre 5/3 and
   radius 4/3. */
phbFigure("equipotential-pair", (function () {
  var BOX = [-3.2, 3.6, -2.6, 2.6], SC = 30, NG = 220, PX = [10, 236], PY = 22, W = 456, H = 196;
  var A_LEV = [0.9, 1.2, 1.6, 2.0, 2.6, 3.5], B_LEV = [-1.5, -0.6, 0.0, 0.3, 0.6, 1.0, 1.6, 3.0];
  var cache = {};

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function pot(ch, x, y) {
    var s = 0;
    ch.forEach(function (c) { s += c[0] / Math.hypot(x - c[1], y - c[2]); });
    return s;
  }
  function unit(ch, x, y, sign) {
    var ex = 0, ey = 0;
    ch.forEach(function (c) {
      var dx = x - c[1], dy = y - c[2], d = Math.hypot(dx, dy), k = c[0] / (d * d * d);
      ex += k * dx; ey += k * dy;
    });
    var n = Math.max(Math.hypot(ex, ey), 1e-12);
    return [sign * ex / n, sign * ey / n];
  }
  // field_lines() of the kit: n = 12, start = 0.15, phase = 0.5, steps of 0.02, stop at 0.9 start from a charge
  function fieldLines(ch) {
    var pos = 0, neg = 0, qmax = 0, out = [], h = 0.02, stop = 0.135, nmax = Math.round(4 * (6.8 + 5.2) / h);
    ch.forEach(function (c) { if (c[0] > 0) pos += c[0]; else neg -= c[0]; qmax = Math.max(qmax, Math.abs(c[0])); });
    var sign = pos >= neg ? 1 : -1;
    ch.forEach(function (c) {
      if (c[0] * sign <= 0) return;
      var m = Math.max(1, Math.round(12 * Math.abs(c[0]) / qmax));
      for (var i = 0; i < m; i++) {
        var t = 2 * Math.PI * (i + 0.5) / m, x = [c[1] + 0.15 * Math.cos(t), c[2] + 0.15 * Math.sin(t)], pts = [x];
        for (var n = 0; n < nmax; n++) {
          var k1 = unit(ch, x[0], x[1], sign), k2 = unit(ch, x[0] + h / 2 * k1[0], x[1] + h / 2 * k1[1], sign),
            k3 = unit(ch, x[0] + h / 2 * k2[0], x[1] + h / 2 * k2[1], sign),
            k4 = unit(ch, x[0] + h * k3[0], x[1] + h * k3[1], sign);
          x = [x[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), x[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])];
          pts.push(x);
          if (!(x[0] >= BOX[0] && x[0] <= BOX[1] && x[1] >= BOX[2] && x[1] <= BOX[3])) break;
          if (ch.some(function (c) { return Math.hypot(x[0] - c[1], x[1] - c[2]) < stop; })) break;
        }
        out.push(sign < 0 ? pts.reverse() : pts);
      }
    });
    return out;
  }
  // contour() of the kit: marching squares, a saddle joined by the sign of the centre, segments joined into lines
  function grid(ch) {
    var G = [], i, j;
    for (j = 0; j <= NG; j++) {
      G.push([]);
      for (i = 0; i <= NG; i++) G[j].push(pot(ch, BOX[0] + (BOX[1] - BOX[0]) * i / NG, BOX[2] + (BOX[3] - BOX[2]) * j / NG));
    }
    return G;
  }
  function contour(G, lev) {
    var segs = [], i, j, k, dx = (BOX[1] - BOX[0]) / NG, dy = (BOX[3] - BOX[2]) / NG;
    for (j = 0; j < NG; j++) {
      for (i = 0; i < NG; i++) {
        var v = [G[j][i] - lev, G[j][i + 1] - lev, G[j + 1][i + 1] - lev, G[j + 1][i] - lev];
        if (!v.every(isFinite)) continue;
        var x0 = BOX[0] + i * dx, y0 = BOX[2] + j * dy, ps = [[x0, y0], [x0 + dx, y0], [x0 + dx, y0 + dy], [x0, y0 + dy]];
        var hits = [];
        for (k = 0; k < 4; k++) {
          var a = v[k], b = v[(k + 1) % 4], pa = ps[k], pb = ps[(k + 1) % 4];
          if ((a < 0) !== (b < 0)) { var t = a / (a - b); hits.push([pa[0] + t * (pb[0] - pa[0]), pa[1] + t * (pb[1] - pa[1])]); }
        }
        if (hits.length === 2) {
          if (Math.hypot(hits[0][0] - hits[1][0], hits[0][1] - hits[1][1]) > 1e-12) segs.push([hits[0], hits[1]]);
        } else if (hits.length === 4) {
          var centre = (v[0] + v[1] + v[2] + v[3]) / 4;
          if ((centre < 0) === (v[0] < 0)) segs.push([hits[0], hits[1]], [hits[2], hits[3]]);
          else segs.push([hits[0], hits[3]], [hits[1], hits[2]]);
        }
      }
    }
    return join(segs);
  }
  function join(segs) {
    function key(p) { return p[0].toFixed(9) + "," + p[1].toFixed(9); }
    var ends = {}, used = [], out = [];
    segs.forEach(function (s, k) {
      [key(s[0]), key(s[1])].forEach(function (q) { (ends[q] = ends[q] || []).push(k); });
    });
    segs.forEach(function (s, k) {
      if (used[k]) return;
      used[k] = true;
      var line = [s[0], s[1]];
      [false, true].forEach(function (front) {
        for (;;) {
          var p = front ? line[0] : line[line.length - 1], cand = ends[key(p)] || [], nxt = null;
          for (var c = 0; c < cand.length; c++) if (!used[cand[c]]) { nxt = cand[c]; break; }
          if (nxt === null) break;
          used[nxt] = true;
          var q = key(segs[nxt][0]) === key(p) ? segs[nxt][1] : segs[nxt][0];
          if (front) line.unshift(q); else line.push(q);
        }
      });
      out.push(line);
    });
    return out;
  }
  function panel(name, ch, levels) {
    var id = ch.map(function (c) { return c[0]; }).join(",");
    if (!cache[name] || cache[name].id !== id) {      // each panel keeps the drawing of its last charges
      var G = grid(ch), lev = {};
      levels.forEach(function (l) { lev[l] = contour(G, l); });
      cache[name] = { id: id, G: G, lev: lev, lines: fieldLines(ch) };
    }
    return cache[name];
  }
  function nullA(qa) { var s = Math.sqrt(qa); return (1 - s) / (1 + s); }
  function zeroB(qb) {
    var s = -qb / 2;
    if (Math.abs(1 - s) < 1e-12) return [null, null];
    return [(1 + s * s) / (1 - s * s), 2 * s / Math.abs(1 - s * s)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var xa = nullA(v.qa), zb = zeroB(v.qb), s = -v.qb / 2;
      return { qa: v.qa, qb: v.qb, xa: xa, Va: 1 / (xa + 1) + v.qa / (1 - xa), xb: zb[0], rb: zb[1],
        say: Math.abs(1 - s) < 1e-12 ? "line" : (s < 1 ? "right" : "left") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [[[1, -1, 0], [v.qa, 1, 0]], [[2, -1, 0], [v.qb, 1, 0]]].forEach(function (ch, p) {
        var ox = PX[p], key = p === 0 ? "a" : "b", levels = p === 0 ? A_LEV : B_LEV;
        function X(x) { return ox + (x - BOX[0]) * SC; }
        function Y(y) { return PY + (BOX[3] - y) * SC; }
        function poly(c, pts, more) {
          return '<polyline class="' + c + '" points="' + pts.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); })
            .join(" ") + '"' + (more || "") + "/>";
        }
        var live = p === 0 ? m.Va : 0, P = panel(key, ch, levels), k;
        levels.forEach(function (l) {
          if (Math.abs(l - live) < 1e-9) return;
          P.lev[l].forEach(function (c) { out.push(poly("muted", c, ' stroke-dasharray="3 2"')); });
        });
        P.lines.forEach(function (pts) {
          var inside = pts.filter(function (q) { return q[0] >= BOX[0] && q[0] <= BOX[1] && q[1] >= BOX[2] && q[1] <= BOX[3]; });
          if (pts.length >= 3) pts = inside.length >= 2 ? inside : pts.slice(0, 2);
          out.push(poly("line", pts));
          if (pts.length > 4) {                 // an arrow at the middle of the line
            var s = [0];
            for (k = 1; k < pts.length; k++) s.push(s[k - 1] + Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]));
            for (k = 1; k < pts.length - 2 && s[k] < s[s.length - 1] / 2; k++);
            var a = pts[k - 1], b = pts[k + 1], d = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / d,
              uy = -(b[1] - a[1]) / d, tip = [X(pts[k][0]) + 3 * ux, Y(pts[k][1]) + 3 * uy];
            out.push('<polygon class="fill-ink" points="' + f(tip[0]) + "," + f(tip[1]) + " " + f(tip[0] - 6 * ux - 2.4 * uy) +
              "," + f(tip[1] - 6 * uy + 2.4 * ux) + " " + f(tip[0] - 6 * ux + 2.4 * uy) + "," + f(tip[1] - 6 * uy - 2.4 * ux) + '"/>');
          }
        });
        // the live level, red
        (p === 0 ? contour(P.G, live) : P.lev[0]).forEach(function (c) {
          out.push(poly("path", c, ' stroke-dasharray="4 2.5"'));
        });
        if (p === 0) out.push('<circle class="dot-a" cx="' + f(X(m.xa)) + '" cy="' + f(Y(0)) + '" r="2.6"/>');
        ch.forEach(function (c) {
          var x = X(c[1]), y = Y(c[2]);
          if (c[0] > 0) {
            out.push('<circle class="soft" cx="' + f(x) + '" cy="' + f(y) + '" r="5"/>');
            out.push('<path class="soft" d="M' + f(x - 3) + " " + f(y) + "h6M" + f(x) + " " + f(y - 3) + 'v6"/>');
          } else {
            out.push('<circle class="ground" cx="' + f(x) + '" cy="' + f(y) + '" r="5"/>');
            out.push('<path class="axis" d="M' + f(x - 3) + " " + f(y) + 'h6"/>');
          }
        });
        // the name of the live level, in the top left corner of the panel, and the name of the panel below
        out.push('<line class="path" stroke-dasharray="4 2.5" x1="' + f(ox + 4) + '" y1="' + f(PY - 10) +
          '" x2="' + f(ox + 20) + '" y2="' + f(PY - 10) + '"/>');
        out.push(tx("lab a", ox + 24, PY - 6, '<tspan class="it">V</tspan> = ' + (p === 0 ? t.num(m.Va, 2) : "0"), "start"));
        var q2 = Math.abs(ch[1][0]), c2 = q2 === 1 ? "" : t.num(q2, 2).replace(/[.,]?0+$/, "");
        out.push(tx("num", X(0.2), H - 5, (p === 0 ? "(a) +" : "(b) +2") + '<tspan class="it">q</tspan> ' + (t.lang === "vi" ? "và " : "and ") +
          (p === 0 ? "+" : "−") + c2 + '<tspan class="it">q</tspan>'));
      });
      return out.join("");
    },
  };
})());
