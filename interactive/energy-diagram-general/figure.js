/* M1, chapter 6, fig:energy-diagram-general. The potential energy U(x) of figs/M1/m1-06-energy-diagram-general.py, in
   any units: a steep wall on the left, a well near x = 1.9, a hill near x = 4 and a flat part on the right, where U
   tends to 1.8. The reader drags the energy line E and moves the body along x. The turning points, where U(x) = E, are
   the zeros of U - E on [0.35, 7], found as in roots() of figs/M1/_m1_06.py by a scan of 2000 steps and bisection.
   The allowed parts, where U(x) <= E, are shaded under the line E; past x = 7 the flat part is allowed when E > U(7).
   The body sits on the curve; the gap from the curve up to the line is its kinetic energy K = E - U(x). At the start
   values, E = E1 = 0.9 and the body in the well, it is the line E1 and the ball of the still picture. */
phbFigure("energy-diagram-general", (function () {
  var X0 = 0.35, X1 = 7.0, XMAX = 7.3, UMAX = 4.4;
  var W = 360, H = 200, L = 30, R = 318, B = 172, TOP = 12;       // the plot: x from 0 to 7.3, U from 0 to 4.4
  function U(x) {
    return 2.5 * Math.exp(-2.5 * (x - 0.6)) - 1.5 * Math.exp(-(x - 1.9) * (x - 1.9) / 0.35) +
      1.4 * Math.exp(-(x - 4.0) * (x - 4.0) / 0.6) + 1.8;
  }
  function X(x) { return L + (R - L) * x / XMAX; }
  function Y(u) { return B - (B - TOP) * u / UMAX; }
  // the zeros of U - E on [X0, X1], as roots() of the still program
  function roots(E) {
    var out = [], n = 2000, a = X0, fa = U(a) - E;
    for (var i = 1; i <= n; i++) {
      var b = X0 + (X1 - X0) * i / n, fb = U(b) - E;
      if (fa === 0) out.push(a);
      else if (fa * fb < 0) {
        var lo = a, hi = b;
        for (var k = 0; k < 60; k++) {
          var mid = 0.5 * (lo + hi);
          if ((U(lo) - E) * (U(mid) - E) <= 0) hi = mid; else lo = mid;
        }
        out.push(0.5 * (lo + hi));
      }
      a = b; fa = fb;
    }
    return out;
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function sym(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = v.E, u = U(v.x), rs = roots(E), edges = [X0].concat(rs, [X1]), parts = [];
      for (var i = 0; i + 1 < edges.length; i++) {
        if (U(0.5 * (edges[i] + edges[i + 1])) <= E) parts.push([edges[i], edges[i + 1]]);
      }
      var m = { E: E, u: u, k: E - u, rs: rs, parts: parts, n: rs.length };
      if (!parts.length) { m.say = "none"; return m; }
      if (u > E) { m.say = "forbidden"; return m; }
      var left = rs.filter(function (r) { return r < v.x; }), right = rs.filter(function (r) { return r > v.x; });
      m.xa = left[left.length - 1];   // the wall is always on the left: U(0.35) = 6.5
      if (right.length) { m.xb = right[0]; m.say = "trapped"; } else m.say = "free";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [];
      // the axes, with no numbers: the units do not matter
      out.push(ln("axis", L, B, R + 4, B), ln("axis", L, B, L, TOP - 2));
      out.push(tx("lab", R + 8, B + 4, '<tspan class="it">x</tspan>', "start"), tx("lab", L - 6, TOP + 2, '<tspan class="it">U</tspan>', "end"));
      // the allowed parts, a band under the line E (past x = 7 to the edge), and the line E
      var ye = Y(m.E);
      m.parts.forEach(function (p) {
        var b = p[1] >= X1 ? R : X(p[1]);
        out.push('<rect class="fill-a" fill-opacity="0.3" x="' + f(X(p[0])) + '" y="' + f(ye) + '" width="' + f(b - X(p[0])) +
          '" height="6"/>');
      });
      // the turning points: a dashed line down to the axis and their names under it, pushed 14 px apart when they
      // come close (near the bottom of the well and near the top of the hill)
      var nx = m.rs.map(function (r) { return X(r); });
      for (k = 1; k < nx.length; k++) nx[k] = Math.max(nx[k], nx[k - 1] + 14);
      for (k = 0; k < m.rs.length; k++) {
        var rx = X(m.rs[k]);
        out.push(ln("ref", rx, ye, rx, B));
        out.push(tx("lab", nx[k], B + 14, sym("x", String(k + 1))));
      }
      for (k = 0; k <= 600; k++) {
        var x = X0 + (X1 - X0) * k / 600;
        if (U(x) <= 4.3) pts.push(f(X(x)) + "," + f(Y(U(x))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(ln("force", L, ye, R, ye), tx("lab a", R + 8, ye + 4, '<tspan class="it">E</tspan>', "start"));
      for (k = 0; k < m.rs.length; k++) out.push(circ("dot-a", X(m.rs[k]), ye, 2.6));
      // the body on the curve; where it may be, the gap up to the line E is its kinetic energy K, else it is hollow
      var bx = X(v.x), by = Y(m.u) - 5;
      if (m.k > 0 && ye < by - 12) {
        out.push(ln("force", bx, by - 6, bx, ye + 1));
        out.push(tx("lab a", bx + 5, Math.max((by - 6 + ye) / 2 + 4, ye + 12), '<tspan class="it">K</tspan>', "start"));
      }
      out.push(circ(m.k >= 0 ? "soft" : "body", bx, by, 5));
      return out.join("");
    },
  };
})());
