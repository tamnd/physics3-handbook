/* E1, chapter 4, fig:pot-gradient. The potential of a dipole, +1 at (1, 0) and -1 at (-1, 0) with k = 1, as a
   contour map, as in the still picture, figs/E1/e1-04-gradient.py. The point P lies on the line V = 0.5, on the ray
   from +q at the angle phi, found by bisection. The step dV down to the next solid line V = 0.5 - dV is taken along
   the field at P, and its length ds is found by bisection too. The arrow at P is -grad V, along the field, with a
   right angle to the line through P. The readout compares dV/ds with the size of the field at P: they come closer as
   dV gets smaller. At phi = 100 degrees and dV = 0.2 it is the still picture. */
phbFigure("gradient-drag", (function () {
  var BOX = [-2.6, 2.6, -1.25, 2.1], NG = 200, SC = 80, OX = 8, OY = 8, W = 432, H = 286;
  var CH = [[1, 1, 0], [-1, -1, 0]], VP = 0.5, LEN = 0.75;
  var LEVELS = [0, 0.1, -0.1, 0.2, -0.2, 0.3, -0.3, 0.5, -0.5, 0.8, -0.8, 1.2, -1.2];
  var G = null, lev = {};

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + (x - BOX[0]) * SC; }
  function Y(y) { return OY + (BOX[3] - y) * SC; }
  function ln(c, x1, y1, x2, y2, more) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (more || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, more) {
    return '<polyline class="' + c + '" points="' + pts.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); })
      .join(" ") + '"' + (more || "") + "/>";
  }
  function pot(ch, x, y) {
    var s = 0;
    ch.forEach(function (c) { s += c[0] / Math.hypot(x - c[1], y - c[2]); });
    return s;
  }
  function field(x, y) {
    var ex = 0, ey = 0;
    CH.forEach(function (c) {
      var dx = x - c[1], dy = y - c[2], d = Math.hypot(dx, dy), k = c[0] / (d * d * d);
      ex += k * dx; ey += k * dy;
    });
    return [ex, ey];
  }
  // the root of g between lo and hi, with g(lo) > 0 > g(hi), by 60 halvings as in the still program
  function bisect(g, lo, hi) {
    for (var i = 0; i < 60; i++) {
      var mid = 0.5 * (lo + hi);
      if (g(mid) > 0) lo = mid; else hi = mid;
    }
    return 0.5 * (lo + hi);
  }
  function r9(x) { return Math.round(x * 1e9) / 1e9; }
  function state(phi, dv) {
    var T = phi * Math.PI / 180, c = Math.cos(T), s = Math.sin(T);
    var R = bisect(function (r) { return pot(CH, 1 + r * c, r * s) - VP; }, 0.2, 3.0);
    var P = [1 + R * c, R * s], E = field(P[0], P[1]), e = Math.hypot(E[0], E[1]), U = [E[0] / e, E[1] / e];
    var DS = bisect(function (d) { return pot(CH, P[0] + d * U[0], P[1] + d * U[1]) - (VP - dv); }, 0.0, 2.0);
    return { P: P, U: U, e: e, ds: DS, Q: [P[0] + DS * U[0], P[1] + DS * U[1]] };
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var S = state(v.phi, v.dv), slope = v.dv / S.ds;
      return { phi: v.phi, dv: v.dv, ds: r9(S.ds), slope: r9(slope), E: r9(S.e), ratio: r9(slope / S.e),
        say: Math.abs(slope / S.e - 1) < 0.1 ? "close" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var S = state(v.phi, v.dv), low = Math.round((VP - v.dv) * 1e9) / 1e9, k;
      if (!G) { G = grid(CH); LEVELS.forEach(function (l) { lev[l] = contour(G, l); }); }
      LEVELS.forEach(function (l) {
        if (l === VP || l === low) return;
        lev[l].forEach(function (c) { out.push(poly("muted", c, ' stroke-dasharray="3 2"')); });
      });
      if (!lev[low]) lev[low] = contour(G, low);
      [VP, low].forEach(function (l) { lev[l].forEach(function (c) { out.push(poly("line", c)); }); });
      CH.forEach(function (c) {
        var x = X(c[1]), y = Y(c[2]);
        if (c[0] > 0) {
          out.push('<circle class="soft" cx="' + f(x) + '" cy="' + f(y) + '" r="8"/>');
          out.push('<path class="soft" d="M' + f(x - 4.5) + " " + f(y) + "h9M" + f(x) + " " + f(y - 4.5) + 'v9"/>');
        } else {
          out.push('<circle class="ground" cx="' + f(x) + '" cy="' + f(y) + '" r="8"/>');
          out.push('<path class="axis" d="M' + f(x - 4.5) + " " + f(y) + 'h9"/>');
        }
      });
      // the names of the two solid lines: V = 0.5 where the still has it, the lower one at its top
      out.push(tx("lab", X(1.573), Y(0.554) + 4, it("V") + " = " + t.num(VP, 1), "start"));
      var top = null;
      lev[low].forEach(function (c) { c.forEach(function (q) { if (q[0] > 0.6 && (!top || q[1] > top[1])) top = q; }); });
      if (top && top[1] < BOX[3] - 0.12) out.push(tx("lab", X(top[0]), Y(top[1]) - 5, it("V") + " = " + t.num(low, 2)));
      // the step ds, to the right of the direction P to Q, as dimension() of the kit
      var P = S.P, U = S.U, Q = S.Q, n = [U[1], -U[0]], off = 0.25;
      var a = [P[0] + off * n[0], P[1] + off * n[1]], b = [Q[0] + off * n[0], Q[1] + off * n[1]];
      out.push(poly("tick", [P, [P[0] + 0.29 * n[0], P[1] + 0.29 * n[1]]]));
      out.push(poly("tick", [Q, [Q[0] + 0.29 * n[0], Q[1] + 0.29 * n[1]]]));
      out.push(poly("tick", [a, b]));
      var ax = X(b[0]) - X(a[0]), ay = Y(b[1]) - Y(a[1]), al = Math.hypot(ax, ay);
      if (al > 10) {
        ax /= al; ay /= al;
        [[a, -1], [b, 1]].forEach(function (e) {
          var px = X(e[0][0]), py = Y(e[0][1]), d = e[1];
          out.push('<polyline class="tick" points="' + f(px - d * 5 * ax - 2.5 * ay) + "," + f(py - d * 5 * ay + 2.5 * ax) +
            " " + f(px) + "," + f(py) + " " + f(px - d * 5 * ax + 2.5 * ay) + "," + f(py - d * 5 * ay - 2.5 * ax) + '"/>');
        });
      }
      var mid = [(a[0] + b[0]) / 2 + 0.13 * n[0], (a[1] + b[1]) / 2 + 0.13 * n[1]];
      out.push(tx("lab", X(mid[0]), Y(mid[1]) + 4, "Δ" + it("s")));
      // the right angle between the arrow and the line through P
      var tg = [-U[1], U[0]], s = 0.08;
      out.push(poly("tick", [[P[0] + s * tg[0], P[1] + s * tg[1]], [P[0] + s * (tg[0] + U[0]), P[1] + s * (tg[1] + U[1])],
        [P[0] + s * U[0], P[1] + s * U[1]]]));
      // the arrow -grad V, along the field
      var tip = [P[0] + LEN * U[0], P[1] + LEN * U[1]], hx = U[0], hy = -U[1], tx0 = X(tip[0]), ty0 = Y(tip[1]);
      out.push(ln("force", X(P[0]), Y(P[1]), tx0 - 7 * hx, ty0 - 7 * hy));
      out.push('<polygon class="force" points="' + f(tx0) + "," + f(ty0) + " " + f(tx0 - 9 * hx - 3.5 * hy) + "," +
        f(ty0 - 9 * hy + 3.5 * hx) + " " + f(tx0 - 9 * hx + 3.5 * hy) + "," + f(ty0 - 9 * hy - 3.5 * hx) + '"/>');
      out.push(tx("lab a", tx0 - 4 + 4 * hx, ty0 - 5 + 6 * hy, "−∇" + it("V"), "end"));
      out.push('<circle class="dot" cx="' + f(X(P[0])) + '" cy="' + f(Y(P[1])) + '" r="2.2"/>');
      // the name P on the side of the arrow away from the step
      out.push(tx("lab", X(P[0] - 0.13 * n[0]), Y(P[1] - 0.13 * n[1]) + 4, it("P")));
      return out.join("");
    },
  };
})());
