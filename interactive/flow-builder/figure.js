/* F4, chapter 1, fig:anf-elementary. The sum of the three elementary flows of the plane, in the square -2.1 to 2.1
   in units of a length L: Phi = U z + ((m - i Gamma)/2 pi) ln z, a uniform flow at the speed U along x, a source of
   the strength m and a counterclockwise vortex of the circulation Gamma at the origin, with U, m/2 pi and
   Gamma/2 pi set by the reader. The streamlines are the levels of psi = U y + (m theta - Gamma ln r)/2 pi in steps
   of pi/6 (so a source of m = 2 pi with U = Gamma = 0 gives the twelve rays of the still), found by marching
   squares on a grid of 50 x 50 nodes that skips the cells round the origin (r < 0.1) and, in the cells across the
   cut theta = +-pi, takes theta from 0 to 2 pi; psi jumps by m there, a whole number of steps, so the levels join.
   Arrow heads give the direction of the velocity v_x - i v_y = Phi' where the streamlines cross the circle r = 1.3
   and the line x = -1.7. The stagnation point, Phi' = 0, is z_s = -(m - i Gamma)/(2 pi U) (accent dot), and the
   streamline through it is the accent curve. At the start, U = 1, m = 2 pi and Gamma = 2 pi, the values of the
   three panels of the still picture figs/F4/f4-01-elementary.py, and z_s = -1 + i. */
phbFigure("flow-builder", (function () {
  var W = 400, H = 282, B = 2.1, N = 50, PX = 270, X0 = 6, Y0 = 6, DPSI = Math.PI / 6, SC = PX / (2 * B);
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function X(x) { return X0 + (x + B) * SC; }
  function Y(y) { return Y0 + (B - y) * SC; }
  function psi(p, x, y) { return p.U * y + (p.mm * Math.atan2(y, x) - p.gg * Math.log(Math.hypot(x, y))); }
  function vel(p, x, y) {
    var r2 = x * x + y * y;
    return [p.U + (p.mm * x - p.gg * y) / r2, (p.mm * y + p.gg * x) / r2];
  }
  // marching squares on the levels of psi; the segments as one path, and the arrow heads where they cross the
  // circle r = 1.3 or the line x = -1.7
  function contour(p, levels, cls, heads) {
    var h = 2 * B / (N - 1), gx = [], gv = [], i, j, d = [], marks = [];
    for (i = 0; i < N; i++) gx.push(-B + i * h);
    for (j = 0; j < N; j++) { gv.push([]); for (i = 0; i < N; i++) gv[j].push(psi(p, gx[i], gx[j])); }
    var cut = p.mm !== 0, sing = p.mm !== 0 || p.gg !== 0;
    function edge(a, b, va, vb, L) {
      var s = (L - va) / (vb - va);
      return [a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])];
    }
    function mark(q1, q2) {
      var g = [function (q) { return Math.hypot(q[0], q[1]) - 1.3; }, function (q) { return q[0] + 1.7; }], k, s, c;
      for (k = 0; k < 2; k++) {
        if (g[k](q1) * g[k](q2) < 0) {
          s = g[k](q1) / (g[k](q1) - g[k](q2)); c = [q1[0] + s * (q2[0] - q1[0]), q1[1] + s * (q2[1] - q1[1])];
          if (marks.every(function (o) { return Math.hypot(o[0] - c[0], o[1] - c[1]) > 0.3; })) marks.push(c);
        }
      }
    }
    for (j = 0; j < N - 1; j++) {
      for (i = 0; i < N - 1; i++) {
        var c = [[gx[i], gx[j]], [gx[i + 1], gx[j]], [gx[i + 1], gx[j + 1]], [gx[i], gx[j + 1]]];
        var v = [gv[j][i], gv[j][i + 1], gv[j + 1][i + 1], gv[j + 1][i]];
        if (sing && c.some(function (q) { return Math.hypot(q[0], q[1]) < 0.1; })) continue;
        // a cell across the cut: theta taken from 0 to 2 pi, so that psi is continuous in the cell
        if (cut && gx[i] < 0 && gx[j] < 0 && gx[j + 1] > 0) {
          v = c.map(function (q) { return psi(p, q[0], q[1]) + (q[1] < 0 ? 2 * Math.PI * p.mm : 0); });
        }
        var lo = Math.min.apply(null, v), hi = Math.max.apply(null, v);
        levels.forEach(function (L) {
          if (L < lo || L >= hi) return;
          var pts = [], k;
          for (k = 0; k < 4; k++) {
            var a = v[k], b = v[(k + 1) % 4];
            if ((a <= L) !== (b <= L)) pts.push(edge(c[k], c[(k + 1) % 4], a, b, L));
          }
          for (k = 0; k + 1 < pts.length; k += 2) {
            d.push("M" + f(X(pts[k][0])) + " " + f(Y(pts[k][1])) + "L" + f(X(pts[k + 1][0])) + " " +
              f(Y(pts[k + 1][1])));
            if (heads) mark(pts[k], pts[k + 1]);
          }
        });
      }
    }
    var out = d.length ? '<path class="' + cls + '" d="' + d.join("") + '"/>' : "";
    marks.forEach(function (q) {
      var w = vel(p, q[0], q[1]), n = Math.hypot(w[0], w[1]), x = X(q[0]), y = Y(q[1]), ux, uy;
      if (!(n > 0)) return;
      ux = w[0] / n; uy = -w[1] / n;
      out += '<polygon class="vel head" points="' + f(x + 4 * ux) + "," + f(y + 4 * uy) + " " + f(x - 3 * ux - 3 * uy) +
        "," + f(y - 3 * uy + 3 * ux) + " " + f(x - 3 * ux + 3 * uy) + "," + f(y - 3 * uy - 3 * ux) + '"/>';
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var U = Math.max(0, Math.min(2, v.U)), mm = Math.max(-2, Math.min(2, v.m)), gg = Math.max(-2, Math.min(2, v.G));
      var xs = 0, ys = 0, say = "none";
      if (U > 0 && (mm !== 0 || gg !== 0)) {
        xs = -mm / U; ys = gg / U;
        say = Math.abs(xs) < B && Math.abs(ys) < B ? "stag" : "out";
      } else if (U > 0) say = "uniform";
      else if (mm === 0 && gg === 0) say = "rest";
      return { U: U, m: mm, G: gg, xs: xs, ys: ys, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var p = { U: m.U, mm: m.m, gg: m.G }, lo = -m.U * B - 2 * Math.abs(m.m) * Math.PI - 6 * Math.abs(m.G);
      var hi = -lo, levels = [], k;
      out.push('<rect class="grid" x="' + X0 + '" y="' + Y0 + '" width="' + PX + '" height="' + PX + '"/>');
      for (k = Math.ceil(lo / DPSI); k * DPSI <= hi; k++) levels.push(k * DPSI);
      if (m.U > 0 || m.m !== 0 || m.G !== 0) out.push(contour(p, levels, "line", true));
      if (m.say === "stag") {
        var ps = psi(p, m.xs, m.ys), sl = [ps];
        if (m.m !== 0) for (k = 1; k <= 4; k++) sl.push(ps + 2 * Math.PI * m.m * k, ps - 2 * Math.PI * m.m * k);
        out.push(contour(p, sl.map(function (L) { return L + 1e-9; }), "path", false));
        out.push('<circle class="dot-a" cx="' + f(X(m.xs)) + '" cy="' + f(Y(m.ys)) + '" r="3.2"/>');
      }
      if (m.m !== 0 || m.G !== 0) out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="2.4"/>');
      // the values, in the column on the right
      var cx = X0 + PX + 12, rows = [
        ["lab", it("U") + " = " + t.num(m.U, 1)],
        ["lab", it("m") + "/2π = " + t.num(m.m, 2)],
        ["lab", "Γ/2π = " + t.num(m.G, 2)],
      ];
      if (m.say === "stag" || m.say === "out") {
        rows.push(["lab a", (vi ? "điểm dừng " : "stagnation point")]);
        rows.push(["lab a", it("z") + sb("s") + " = " + t.num(m.xs, 2) + (m.ys < 0 ? " − " : " + ") +
          t.num(Math.abs(m.ys), 2) + it("i")]);
        if (m.say === "out") rows.push(["lab a", vi ? "(ngoài khung)" : "(outside the box)"]);
      } else if (m.say === "none") rows.push(["lab a", vi ? "không có điểm dừng" : "no stagnation point"]);
      rows.forEach(function (r, i) { out.push(tx(r[0], cx, Y0 + 14 + 16 * i, r[1], "start")); });
      return out.join("");
    },
  };
})());
