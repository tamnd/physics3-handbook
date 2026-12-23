/* S14, chapter 2, fig:vel-story-graph (sec:vel-instantaneous, ex:vel-straight-slope). Mai walks along a straight
   path from a gate, the origin, with the positive direction away from it. She walks away at v1 to D = 30 m, stops for
   T_stop, and walks back to the gate at v2 (negative); then she stays at the gate. So she reaches 30 m at
   T1 = D / v1, starts back at T2 = T1 + T_stop and is at the gate at T3 = T2 + D / |v2|. Left: the path, drawn
   upright beside the position axis, with Mai on it and her velocity as an arrow (up is away from the gate). Right: the
   position-time graph, drawn up to the time t of the slider, with the velocity of each straight part beside it, as in
   the still figs/S14/s14-02-story-graph.py. A dashed line joins Mai to the end of the graph: the height of the graph
   is her position. At the corners the velocity jumps: at T1 the stop has begun and at T2 the walk back. The start
   values, 1.5 m/s, 10 s and -2.0 m/s at t = 45 s, give the whole walk of the still (WALK of figs/S14/_s14_02b.py). */
phbFigure("vel-walk-graph", (function () {
  var D = 30, W = 600, H = 300, PX = 50, L = 124, R = 580, TOP = 18, B = 258, TMAX = 60, XMAX = 35, KV = 14;
  var NAMES = { gate: ["gate", "cổng"], path: ["path", "lối đi"] };
  function f(x) { return Number(x).toFixed(2); }
  function X(t) { return L + t / TMAX * (R - L); }
  function Y(x) { return B - x / XMAX * (B - TOP); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2, hd) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(hd || 7, n), w = (hd || 7) * 0.52;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function vlab(t, v) { return '<tspan class="it">v</tspan> = ' + (v === 0 ? "0" : t.num(v, 1) + " m/s"); }
  // the position at the time s, and the velocity there, for this walk
  function walk(m, s) {
    if (s < m.T1) return [m.v1 * s, m.v1, "away"];
    if (s < m.T2) return [D, 0, "stop"];
    if (s < m.T3) return [D + m.v2 * (s - m.T2), m.v2, "back"];
    return [0, 0, "home"];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = { t: v.t, v1: v.v1, v2: v.v2, stop: v.stop };
      m.T1 = D / v.v1; m.T2 = m.T1 + v.stop; m.T3 = m.T2 + D / -v.v2;
      var w = walk(m, v.t);
      m.x = w[0]; m.v = w[1]; m.say = w[2];
      m.s = v.t < m.T2 ? m.x : 2 * D - m.x;          // the distance walked so far
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, k, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the grid, the axes and their numbers
      for (k = 10; k <= TMAX; k += 10) out.push(ln("grid", X(k), B, X(k), TOP));
      for (k = 10; k <= 30; k += 10) out.push(ln("grid", L, Y(k), R, Y(k)));
      for (k = 0; k <= TMAX; k += 10) out.push(tx("num", X(k), B + 14, String(k), "middle"));
      for (k = 0; k <= 30; k += 10) out.push(tx("num", L - 6, Y(k) + 3.5, String(k), "end"));
      out.push(ln("axis", L, B, R + 10, B), ln("axis", L, B, L, TOP - 6));
      out.push(tx("lab", R + 10, B - 7, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(tx("lab", L + 7, TOP, '<tspan class="it">x</tspan> (m)'));
      // the corners of the graph, up to the time t: the path of Mai in the time
      var corners = [[0, 0], [m.T1, D], [m.T2, D], [m.T3, 0], [TMAX, 0]], pts = [], parts = [];
      for (k = 0; k < corners.length - 1; k++) {
        var a = corners[k], b = corners[k + 1];
        if (m.t < a[0] || b[0] <= a[0]) continue;
        var e = m.t < b[0] ? [m.t, walk(m, m.t)[0]] : b;
        if (k < 3) parts.push([a, e, k]);
        if (!pts.length) pts.push(f(X(a[0])) + "," + f(Y(a[1])));
        pts.push(f(X(e[0])) + "," + f(Y(e[1])));
      }
      // the corners that Mai has passed, with dashed lines down to the time axis, as in the still
      [[m.T1, D], [m.T2, D]].forEach(function (c) {
        if (m.t >= c[0] && m.t > 0) out.push(ln("ref", X(c[0]), Y(c[1]), X(c[0]), B));
      });
      if (pts.length > 1) out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the velocity of each part that has begun, beside the middle of the part drawn so far
      parts.forEach(function (p) {
        var a = p[0], e = p[1], i = p[2], mx = (X(a[0]) + X(e[0])) / 2, my = (Y(a[1]) + Y(e[1])) / 2;
        var vel = [m.v1, 0, m.v2][i];
        if (X(e[0]) - X(a[0]) < 6) return;
        if (i === 0 && mx - 90 > L) out.push(tx("lab", mx - 8, my - 6, vlab(t, vel), "end"));
        else if (i === 0) out.push(tx("lab", mx + 10, my + 14, vlab(t, vel)));
        else if (i === 1) out.push(tx("lab", mx, my - 8, vlab(t, vel), "middle"));
        else out.push(tx("lab", mx + 8, my - 6, vlab(t, vel)));
      });
      // the path, upright, with the gate at the bottom and Mai on it
      out.push('<rect class="ground" x="' + f(PX - 7) + '" y="' + f(Y(XMAX)) + '" width="14" height="' +
        f(Y(0) - Y(XMAX)) + '"/>');
      out.push(ln("line", PX - 16, Y(0), PX + 16, Y(0), ' style="stroke-width:3"'));
      out.push(tx("lab", PX, Y(0) + 15, NAMES.gate[vi], "middle"));
      out.push(tx("num", PX, Y(XMAX) - 6, NAMES.path[vi], "middle"));
      var my0 = Y(m.x), gx = X(m.t), gy = Y(m.x);
      out.push(ln("ref", PX + 9, my0, gx, gy));
      if (m.v !== 0) {
        out.push(arrow("force", PX + 26, my0, PX + 26, my0 - KV * m.v, 7));
        out.push(tx("lab a", PX + 31, my0 - KV * m.v / 2 + (m.v > 0 ? 4 : 4), '<tspan class="it">v</tspan>'));
      }
      out.push(dot("dot-a", PX, my0, 5));
      out.push(tx("lab", PX - 20, my0 + 4, "Mai", "end"));
      out.push(dot("dot", gx, gy, 3));
      return out.join("");
    }
  };
})());
