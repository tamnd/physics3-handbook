/* Q1, chapter 6, fig:rth-orbits. Alpha particles (z = 2) of kinetic energy K pass a fixed gold nucleus (Z = 79) on
   the hyperbolas of eq:rth-orbit, as orbit() of figs/Q1/_q1_06.py: d = zZe^2/(4 pi eps0 K) of eq:rth-closest, the
   angle theta = 2 atan(d/(2b)) of eq:rth-impact and r_min = (d/2)(1 + sqrt(1 + (2b/d)^2)) of eq:rth-rmin. The box
   -180 < x < 120 fm, 0 < y < 180 fm is the box -6d < x < 4d, 0 < y < 6d of figs/Q1/q1-06-orbits.py at the start
   value K = 7.7 MeV, where d = 29.55 fm. The seven thin orbits are those of the still picture, b = 0.1d to 4d, for
   the reader's K; the orbit in colour has the reader's b. The dashed circle has the radius d. */
phbFigure("orbit-impact", (function () {
  var COUL = 1.602176634e-19 / (4 * Math.PI * 8.8541878188e-12) * 1e15 / 1e6;   // MeV fm, as COUL of _q1_06.py
  var ZZ = 2 * 79, BS = [0.1, 0.25, 0.5, 1, 1.5, 2.5, 4];
  var X0 = -180, X1 = 120, Y1 = 180, S = 1.1, LM = 40, TOP = 24;     // fm of the box, px per fm, margins
  var W = LM + S * (X1 - X0) + 12, H = TOP + S * Y1 + 34;
  function f(x) { return Number(x).toFixed(2); }
  function px(x) { return LM + S * (x - X0); }
  function py(y) { return TOP + S * (Y1 - y); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function inside(x, y) { return x >= X0 && x <= X1 && y >= 0 && y <= Y1; }
  // the orbit with the impact parameter b (fm) for the distance d (fm), from the incoming end to the outgoing end
  function orbit(b, d) {
    var p = 2 * b * b / d, e = Math.sqrt(1 + 4 * b * b / (d * d)), th = 2 * Math.atan(d / (2 * b));
    var al = Math.PI / 2 + th / 2, cut = Math.acos(Math.min(1, (p / 2000 + 1) / e)), pts = [];
    for (var i = 0; i <= 1500; i++) {
      var s = cut - 2 * cut * i / 1500, r = p / (e * Math.cos(s) - 1);
      var x = r * Math.cos(al + s), y = r * Math.sin(al + s);
      if (inside(x, y)) pts.push([px(x), py(y)]);
    }
    return pts;
  }
  function line(pts, cls) {
    return '<polyline class="' + cls + '" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"/>';
  }
  function head(pts) {
    var a = pts[pts.length - 2], b = pts[pts.length - 1], n = Math.hypot(b[0] - a[0], b[1] - a[1]);
    var ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n, bx = b[0] - 7 * ux, by = b[1] - 7 * uy;
    return '<polygon class="vel head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(bx - 3.2 * uy) + "," +
      f(by + 3.2 * ux) + " " + f(bx + 3.2 * uy) + "," + f(by - 3.2 * ux) + '"/>';
  }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var d = ZZ * COUL / v.K, q = 2 * v.b / d;
      var th = 2 * Math.atan(d / (2 * v.b)) * 180 / Math.PI;
      return { d: d, th: th, rmin: d / 2 * (1 + Math.sqrt(1 + q * q)), say: th > 90 ? "back" : "forward" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'];
      var k, x;
      for (x = -180; x <= 120; x += 60) {
        out.push(ln("grid", px(x), py(0), px(x), py(Y1)), tx("num", px(x), py(0) + 13, t.num(x, 0)));
      }
      for (k = 60; k <= 180; k += 60) {
        out.push(ln("grid", px(X0), py(k), px(X1), py(k)), tx("num", px(X0) - 4, py(k) + 3.5, String(k), "end"));
      }
      out.push(ln("axis", px(X0), py(0), px(X1), py(0)), ln("axis", px(X0), py(0), px(X0), py(Y1)));
      out.push(tx("lab", px(X1), py(0) + 27, it("x") + " (fm)", "end"), tx("lab", px(X0) - 4, TOP - 8, it("y") +
        " (fm)", "start"));
      out.push('<path class="ref" d="M ' + f(px(-m.d)) + " " + f(py(0)) + " A " + f(S * m.d) + " " + f(S * m.d) +
        " 0 0 1 " + f(px(m.d)) + " " + f(py(0)) + '"/>');
      BS.forEach(function (c) { var p = orbit(c * m.d, m.d); if (p.length > 1) out.push(line(p, "muted")); });
      var p = orbit(v.b, m.d);
      if (p.length > 1) out.push(line(p, "path"), head(p));
      out.push('<circle class="dot" cx="' + f(px(0)) + '" cy="' + f(py(0)) + '" r="3"/>');
      out.push(tx("lab a", W - 12, TOP - 8, it("K") + " = " + t.num(v.K, 1) + " MeV, " + it("b") + " = " +
        t.num(v.b, 0) + " fm", "end"));
      out.push(tx("num", px(X0) + 50, TOP - 8, vi ? "vàng, alpha" : "gold, alpha", "start"));
      return out.join("");
    },
  };
})());
