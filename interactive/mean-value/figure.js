/* F4, chapter 2, fig:ctr-mean-value. The disc of ex:ctr-disc-centre, radius 10 cm, with its edge held at 80 C on an
   arc and at 20 C elsewhere; the reader sets where the arc starts, a, and its length L. The steady temperature is
   T = 20 + 60 h, where h(z) = arg((B - z)/(A - z))/pi - L/(2 pi), the angle taken from 0 to 2 pi, A = e^(ia) and
   B = e^(i(a + L)), on the disc of radius 1, is the harmonic function that is 1 on the arc and 0 on the rest of the
   edge. Its level curves are the arcs of circles through A and B on which arg((B - z)/(A - z)) is fixed, so the
   isotherms at 25, 30, 35, 40, 50 and 60 C are drawn as the images of a ray under z = (B - r e^(i phi) A)/
   (1 - r e^(i phi)), not traced from a grid. (a) The disc, the heated arc (accent), the isotherms (grey) and the
   circle of radius 5 cm (dashed). (b) The temperature against the angle on the edge (accent) and on the circle of
   radius 5 cm (ink), and their common mean (dashed), T(0) = 20 + 60 L/360, which does not depend on a. At the start,
   a = 0 and L = 90 degrees, the figure is the still picture figs/F4/f4-02-mean-value.py: T(0) = 35 C, and on the
   circle of radius 5 cm T runs from 25.24 to 54.12 C. */
phbFigure("mean-value", (function () {
  var W = 400, H = 204;
  var CX = 108, CY = 102, R = 72;                           // (a): the disc
  var BX0 = 228, BX1 = 388, BT = 22, BB = 166;               // (b): the angle from 0 to 360, T from 0 to 90
  var LEVELS = [25, 30, 35, 40, 50, 60], DEG = Math.PI / 180;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function DX(x) { return CX + R * x; }
  function DY(y) { return CY - R * y; }
  function PX(th) { return BX0 + (BX1 - BX0) * th / 360; }
  function PY(T) { return BB - (BB - BT) * T / 90; }
  // the temperature at (x, y) on the disc of radius 1, for the arc from a to a + L (radians)
  function temp(x, y, a, L) {
    var ax = Math.cos(a) - x, ay = Math.sin(a) - y, bx = Math.cos(a + L) - x, by = Math.sin(a + L) - y;
    var ang = Math.atan2(by * ax - bx * ay, bx * ax + by * ay);
    if (ang < 0) ang += 2 * Math.PI;
    return 20 + 60 * (ang / Math.PI - L / (2 * Math.PI));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.a * DEG, L = v.L * DEG, mid = a + L / 2, sum = 0, k, s, n = 720;
      for (k = 0; k < n; k++) {
        s = 2 * Math.PI * k / n;
        sum += temp(0.5 * Math.cos(s), 0.5 * Math.sin(s), a, L);
      }
      return { Tc: temp(0, 0, a, L), mean: sum / n, hi: temp(0.5 * Math.cos(mid), 0.5 * Math.sin(mid), a, L),
               lo: temp(-0.5 * Math.cos(mid), -0.5 * Math.sin(mid), a, L), say: "mean" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s;
      var a = v.a * DEG, L = v.L * DEG, mid = a + L / 2;
      var A = [Math.cos(a), Math.sin(a)], B = [Math.cos(a + L), Math.sin(a + L)];
      // (a) the isotherms: the image of the ray r e^(i phi), r > 0, under z = (B - r e^(i phi) A)/(1 - r e^(i phi))
      var last = null;
      LEVELS.forEach(function (T) {
        var phi = Math.PI * (T - 20) / 60 + L / 2, c = Math.cos(phi), d = Math.sin(phi), pts = [];
        for (k = 0; k <= 120; k++) {
          var r = Math.exp(14 * (k / 120 - 0.5));
          var nx = B[0] - r * (c * A[0] - d * A[1]), ny = B[1] - r * (c * A[1] + d * A[0]);
          var qx = 1 - r * c, qy = -r * d, q = qx * qx + qy * qy;
          var zx = (nx * qx + ny * qy) / q, zy = (ny * qx - nx * qy) / q;
          if (zx * zx + zy * zy <= 1.0001) pts.push(f(DX(zx)) + "," + f(DY(zy)));
        }
        pts.unshift(f(DX(B[0])) + "," + f(DY(B[1])));
        pts.push(f(DX(A[0])) + "," + f(DY(A[1])));
        out.push(poly("muted", pts));
        // the label where the isotherm crosses the diameter through the middle of the arc, by bisection
        var lo = -1, hi = 1;
        for (k = 0; k < 50; k++) {
          s = (lo + hi) / 2;
          if (temp(s * Math.cos(mid), s * Math.sin(mid), a, L) < T) lo = s; else hi = s;
        }
        var lx = DX(s * Math.cos(mid)), ly = DY(s * Math.sin(mid));
        if (Math.abs(s) * R < 8) { lx += 11 * Math.sin(mid); ly += 11 * Math.cos(mid); }   // clear of the centre dot
        if (!last || Math.hypot(lx - last[0], ly - last[1]) > 15) {
          out.push(tx("lab", lx, ly + 3.5, String(T)));
          last = [lx, ly];
        }
      });
      var edge = [], arc = [], half = [];
      for (k = 0; k <= 120; k++) {
        s = 2 * Math.PI * k / 120;
        edge.push(f(DX(Math.cos(s))) + "," + f(DY(Math.sin(s))));
        half.push(f(DX(0.5 * Math.cos(s))) + "," + f(DY(0.5 * Math.sin(s))));
        arc.push(f(DX(Math.cos(a + L * k / 120))) + "," + f(DY(Math.sin(a + L * k / 120))));
      }
      out.push(poly("line", edge), poly("ref", half), poly("path", arc), dot("dot-a", CX, CY, 3));
      // the edge labels outside the circle, anchored away from it so that they stay in the panel
      [[mid, "lab a", "80 °C"], [mid + Math.PI, "lab", "20 °C"]].forEach(function (p) {
        var cs = Math.cos(p[0]), sn = Math.sin(p[0]), an = cs > 0.3 ? "start" : cs < -0.3 ? "end" : "middle";
        out.push(tx(p[1], DX(1.08 * cs), DY(1.08 * sn) + 4 - 4 * sn, p[2], an));
      });
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 34, 14, "(b)", "start"));
      // (b) the temperature against the angle, on the edge and on the circle of radius 5 cm
      [20, 50, 80].forEach(function (T) {
        out.push(ln("grid", PX(0), PY(T), PX(360), PY(T)), tx("num", PX(0) - 4, PY(T) + 3.5, String(T), "end"));
      });
      out.push(tx("num", PX(0) - 4, PY(0) + 3.5, "0", "end"));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", PX(90 * k), BB, PX(90 * k), BB + 3), tx("num", PX(90 * k), BB + 13, String(90 * k)));
      }
      out.push(ln("axis", PX(0), BB, PX(360), BB), ln("axis", PX(0), BB, PX(0), BT));
      out.push(tx("lab", PX(360), BB + 27, it("θ") + " (°)", "end"));
      out.push(tx("lab", PX(0) + 4, BT - 8, it("T") + " (°C)", "start"));
      var e0 = v.a % 360, e1 = (v.a + v.L) % 360, st;
      st = e0 < e1 ? [[0, 20], [e0, 20], [e0, 80], [e1, 80], [e1, 20], [360, 20]]
        : [[0, 80], [e1, 80], [e1, 20], [e0, 20], [e0, 80], [360, 80]];
      var ring = [];
      for (k = 0; k <= 360; k++) {
        ring.push(f(PX(k)) + "," + f(PY(temp(0.5 * Math.cos(k * DEG), 0.5 * Math.sin(k * DEG), a, L))));
      }
      out.push(ln("ref", PX(0), PY(m.Tc), PX(360), PY(m.Tc)), poly("line", ring));
      out.push(poly("path", st.map(function (p) { return f(PX(p[0])) + "," + f(PY(p[1])); })));
      // the mean above the panel, with a sample of the dashed line, clear of the curves for every arc
      out.push(ln("ref", PX(150) - 20, BT - 11.5, PX(150) - 4, BT - 11.5));
      out.push(tx("lab a", PX(150), BT - 8, (t.lang === "vi" ? "trung bình " : "mean ") + t.num(m.Tc, 1) + " °C",
        "start"));
      return out.join("");
    },
  };
})());
