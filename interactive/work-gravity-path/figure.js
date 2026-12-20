/* M1, chapter 6, fig:work-gravity-path. Two paths from A = (0, 3 m) to B = (6 m, 0.5 m) in a vertical plane: the
   straight path 1, and path 2, y = y_1(s) + b sin(2 pi s) sin(pi s) for s from 0 to 1, as wavy() of
   figs/M1/m1-06-work-gravity-path.py with the bulge b (1.3 m in the still picture). On each piece the weight does
   -m g dy, so the work of gravity is m g (y_A - y_B) on every path, with g = 9.81 m/s^2; the sums over the pieces that
   go down and over the pieces that go up change with b. A friction force of constant size F_f against the motion
   does -F_f L, with L the length of the path, summed over 600 pieces. The drawing has the same scale across and up. */
phbFigure("work-gravity-path", (function () {
  var G = 9.81, AX = 0, AY = 3, BX = 6, BY = 0.5, N = 600;
  var W = 360, H = 200, OX = 40, OY = 180, S = 40;   // S px for 1 m; (0, 0) at (OX, OY)
  function path(b, s) {
    return [AX + (BX - AX) * s, AY + (BY - AY) * s + b * Math.sin(2 * Math.PI * s) * Math.sin(Math.PI * s)];
  }
  function X(x) { return OX + S * x; }
  function Y(y) { return OY - S * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function d(s) { return '<tspan>d</tspan><tspan class="it">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var len = 0, down = 0, p = path(v.b, 0);
      for (var i = 1; i <= N; i++) {
        var q = path(v.b, i / N);
        len += Math.hypot(q[0] - p[0], q[1] - p[1]);
        if (q[1] < p[1]) down += p[1] - q[1];
        p = q;
      }
      var len1 = Math.hypot(BX - AX, BY - AY), wup = -v.m * G * (down - (AY - BY));
      return { len: len, wg: v.m * G * (AY - BY), wdown: v.m * G * down, wup: wup, wupa: Math.abs(wup), wf: -v.f * len,
        wfa: v.f * len, wf1a: v.f * len1, say: v.b === 0 ? "straight" : (wup > -0.005 ? "down" : "bent") + (v.f > 0 ? "" : "free") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [], vi = t.lang === "vi";
      var up = v.b >= 0 ? 1 : -1;   // the side of the straight path where path 2 bulges at first
      // the drop of height, at the right
      var bx = X(BX) + 34;
      out.push(ln("grid", X(AX) + 8, Y(AY), bx + 4, Y(AY)), ln("grid", X(BX) + 8, Y(BY), bx + 4, Y(BY)));
      out.push(ln("muted", bx, Y(AY), bx, Y(BY)), ln("muted", bx - 3, Y(AY), bx + 3, Y(AY)), ln("muted", bx - 3, Y(BY), bx + 3, Y(BY)));
      out.push(tx("lab", bx + 6, (Y(AY) + Y(BY)) / 2 + 4, '<tspan class="it">y</tspan><tspan class="sub it" dy="3">A</tspan>' +
        '<tspan dy="-3"> − </tspan><tspan class="it">y</tspan><tspan class="sub it" dy="3">B</tspan>', "start"));
      // path 1, straight, and path 2
      out.push(ln("line", X(AX), Y(AY), X(BX), Y(BY)));
      for (k = 0; k <= 200; k++) { var p = path(v.b, k / 200); pts.push(f(X(p[0])) + "," + f(Y(p[1]))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the name of path 2 over its first hump (b >= 0) or under its first dip (b < 0), clear of the curve under or over
      // the whole width of the name; the name of path 1 on the side away from path 2
      var nx = up > 0 ? X(path(v.b, 0.1)[0]) : X(path(v.b, 0.34)[0]), ny = up > 0 ? 1e9 : -1e9;
      for (k = 0; k <= 200; k++) {
        var q = path(v.b, k / 200);
        if (X(q[0]) >= nx - 2 && X(q[0]) <= nx + 46) ny = up > 0 ? Math.min(ny, Y(q[1])) : Math.max(ny, Y(q[1]));
      }
      var n1 = path(0, up > 0 ? 0.62 : 0.3);
      out.push(tx("lab a", nx, ny + (up > 0 ? -6 : 14), vi ? "đường 2" : "path 2", "start"));
      out.push(tx("lab", X(n1[0]) + 6, Y(n1[1]) - 8, vi ? "đường 1" : "path 1", "start"));
      // a short piece dr of path 2 with its parts dx and dy, where path 2 runs steeply down below path 1 (s = 0.6 for
      // b > 0, s = 0.2 for b < 0); the corner of the triangle is under the piece, away from path 1. With a small bulge
      // the piece is too flat to show its parts, and it is left out
      if (Math.abs(v.b) >= 0.8) {
        var s0 = up > 0 ? 0.6 : 0.2, p0 = path(v.b, s0 - 0.05), q0 = path(v.b, s0 + 0.05);
        var P = [X(p0[0]), Y(p0[1])], Q = [X(q0[0]), Y(q0[1])], C = [P[0], Q[1]];
        var lowY = Math.max(P[1], Q[1]), midY = (P[1] + Q[1]) / 2;
        out.push(ln("ref", P[0], P[1], C[0], C[1]), ln("ref", C[0], C[1], Q[0], Q[1]));
        out.push(arrow("vel", P[0], P[1], Q[0], Q[1]));
        out.push(tx("num", (P[0] + Q[0]) / 2, lowY + 12, d("x")));
        out.push(tx("num", C[0] - 4, midY + 4, d("y"), "end"));
        out.push(tx("lab", (P[0] + Q[0]) / 2 + 7, midY + 2, '<tspan>d</tspan><tspan font-weight="700">r</tspan>', "start"));
      }
      // the weight, on path 2 near B
      var g0 = path(v.b, 0.9), gx = X(g0[0]), gy = Y(g0[1]);
      out.push(arrow("force", gx, gy, gx, gy + 26));
      out.push(tx("lab a", gx - 5, gy + 22, '<tspan font-weight="700">F</tspan><tspan class="sub it" dy="3">g</tspan>', "end"));
      // A and B
      out.push(circ("dot", X(AX), Y(AY), 2.6), circ("dot", X(BX), Y(BY), 2.6));
      out.push(tx("lab", X(AX) - 6, Y(AY) + 4, "A", "end"), tx("lab", X(BX) + 6, Y(BY) + 4, "B", "start"));
      return out.join("");
    },
  };
})());
