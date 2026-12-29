/* E4, chapter 1, fig:bnd-corner. A point charge q = +1 in a grounded corner of two plates that meet at the angle
   theta = 180°/n. The reader sets n from 1 to 6 and the place of the charge across the corner, the angle alpha =
   (pos/100) theta from the lower plate; the charge is at the distance rho = 1 from the edge. The images: -q at the
   angles 2j theta - alpha and +q at 2j theta + alpha, j = 0 ... n-1, less the charge itself, on the circle rho = 1
   (dashed). The picture, x from -3.2 to 3.2 and y from -1.9 to 1.9 on one scale with the edge at the centre: the
   two plates (ink, thick), the equipotentials sum q_i/r_i = 0.3, 0.6, 1.2 and 2.4 inside the corner (thin, by
   marching squares on a grid of 128 by 76 cells), the charge (accent), the images (open circles with their signs)
   and the pull on the charge, sum q_i (r - r_i)/|r - r_i|^3, as an arrow whose length goes as its square root.
   At n = 1 the pull is 1/4; at n = 2 on the bisector it is 0.4571. */
phbFigure("bnd-corner", (function () {
  var W = 400, H = 240, OX = 200, OY = 122, SC = 60, XM = 3.2, YM = 1.9, NX = 128, NY = 76;
  var LEVELS = [0.3, 0.6, 1.2, 2.4];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function PX(x) { return OX + SC * x; }
  function PY(y) { return OY - SC * y; }
  function clampN(x) { x = Math.round(Number(x)); return isNaN(x) ? 2 : Math.max(1, Math.min(6, x)); }
  function clampP(x) { x = Number(x); return isNaN(x) ? 50 : Math.max(10, Math.min(90, x)); }
  function charges(n, pos) {
    var th = Math.PI / n, al = pos / 100 * th, out = [], j;
    for (j = 0; j < n; j++) {
      if (j > 0) { out.push([1, 2 * j * th + al]); }
      out.push([-1, 2 * j * th - al]);
    }
    return { th: th, al: al, images: out };
  }
  function pull(c) {
    var cx = Math.cos(c.al), cy = Math.sin(c.al), fx = 0, fy = 0;
    c.images.forEach(function (q) {
      var dx = cx - Math.cos(q[1]), dy = cy - Math.sin(q[1]), d3 = Math.pow(Math.hypot(dx, dy), 3);
      fx += q[0] * dx / d3; fy += q[0] * dy / d3;
    });
    return [fx, fy];
  }
  function inside(x, y, th) {
    var a = Math.atan2(y, x);
    if (a < 0) { a += 2 * Math.PI; }
    return a <= th + 1e-9;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = clampN(v.n), pos = clampP(v.pos), c = charges(n, pos), p = pull(c);
      return { angle: 180 / n, images: 2 * n - 1, pull: Math.hypot(p[0], p[1]),
        say: n === 1 ? "plane" : (pos <= 25 || pos >= 75 ? "near" : "mid") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var n = clampN(v.n), pos = clampP(v.pos), c = charges(n, pos), all = c.images.concat([[1, c.al]]);
      var g = [], i, j, x, y, dx = 2 * XM / NX, dy = 2 * YM / NY, fv, p, len, ex, ey, hx, hy, ang, tip;
      function pot(x, y) {
        var s = 0;
        all.forEach(function (q) { s += q[0] / Math.max(1e-6, Math.hypot(x - Math.cos(q[1]), y - Math.sin(q[1]))); });
        return s;
      }
      for (j = 0; j <= NY; j++) {
        g.push([]);
        for (i = 0; i <= NX; i++) { g[j].push(pot(-XM + i * dx, -YM + j * dy)); }
      }
      // the equipotentials inside the corner, by marching squares
      LEVELS.forEach(function (lev) {
        var d = [];
        for (j = 0; j < NY; j++) {
          for (i = 0; i < NX; i++) {
            x = -XM + (i + 0.5) * dx; y = -YM + (j + 0.5) * dy;
            if (!inside(x, y, c.th)) { continue; }
            var v0 = g[j][i], v1 = g[j][i + 1], v2 = g[j + 1][i + 1], v3 = g[j + 1][i], e = [];
            var cs = [[v0, v1, i, j, i + 1, j], [v1, v2, i + 1, j, i + 1, j + 1],
              [v2, v3, i + 1, j + 1, i, j + 1], [v3, v0, i, j + 1, i, j]];
            cs.forEach(function (s) {
              if ((s[0] - lev) * (s[1] - lev) < 0) {
                var t = (lev - s[0]) / (s[1] - s[0]);
                e.push([PX(-XM + (s[2] + t * (s[4] - s[2])) * dx), PY(-YM + (s[3] + t * (s[5] - s[3])) * dy)]);
              }
            });
            if (e.length >= 2) { d.push("M" + f(e[0][0]) + " " + f(e[0][1]) + "L" + f(e[1][0]) + " " + f(e[1][1])); }
            if (e.length === 4) { d.push("M" + f(e[2][0]) + " " + f(e[2][1]) + "L" + f(e[3][0]) + " " + f(e[3][1])); }
          }
        }
        if (d.length) { out.push('<path class="muted" d="' + d.join("") + '"/>'); }
      });
      // the circle of the images and the plates
      out.push('<circle class="ref" cx="' + f(PX(0)) + '" cy="' + f(PY(0)) + '" r="' + f(SC) + '"/>');
      [0, c.th].forEach(function (a) {
        var r = Math.min(XM / Math.max(1e-9, Math.abs(Math.cos(a))), YM / Math.max(1e-9, Math.abs(Math.sin(a))));
        out.push(ln("line", PX(0), PY(0), PX(r * Math.cos(a)), PY(r * Math.sin(a))));
      });
      c.images.forEach(function (q) {
        x = PX(Math.cos(q[1])); y = PY(Math.sin(q[1]));
        out.push('<circle class="ref" cx="' + f(x) + '" cy="' + f(y) + '" r="6"/>');
        out.push(tx("lab", x, y + 3.5, q[0] > 0 ? "+" : "−"));
      });
      x = PX(Math.cos(c.al)); y = PY(Math.sin(c.al));
      out.push('<circle class="dot-a" cx="' + f(x) + '" cy="' + f(y) + '" r="5"/>');
      out.push(tx("lab a", x + 8, y - 7, it("q"), "start"));
      // the pull on the charge
      fv = pull(c); p = Math.hypot(fv[0], fv[1]);
      len = Math.min(55, 34 * Math.sqrt(p)); ang = Math.atan2(fv[1], fv[0]);
      ex = x + len * Math.cos(ang); ey = y - len * Math.sin(ang);
      out.push(ln("force", x, y, ex, ey));
      hx = Math.cos(ang); hy = -Math.sin(ang);
      tip = [f(ex + 4 * hx) + "," + f(ey + 4 * hy),
        f(ex - 4 * hy) + "," + f(ey + 4 * hx), f(ex + 4 * hy) + "," + f(ey - 4 * hx)];
      out.push('<polygon class="force head" points="' + tip.join(" ") + '"/>');
      out.push(ln("muted", PX(0), PY(0), x, y));
      out.push(tx("lab", PX(0.5 * Math.cos(c.al)) - 9 * Math.sin(c.al),
        PY(0.5 * Math.sin(c.al)) - 9 * Math.cos(c.al), it("ρ")));
      out.push(tx("lab a", W - 8, H - 10, "180°/" + tr.num(n, 0) + " = " + tr.num(m.angle, 0) + "°", "end"));
      return out.join("");
    },
  };
})());
