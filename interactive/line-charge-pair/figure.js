/* F4, chapter 1, fig:anf-charge-pair. Two line charges seen end on: +lambda at z = -a and q lambda at z = +a, with
   lambda = 2.0 nC/m, q = -1 or +1 and the half-separation a that the reader sets, in cm, in the box -13 to 13 by
   -7 to 7 cm. From the complex potential Phi = -K [ln(z + a) + q ln(z - a)], K = lambda/(2 pi eps0) = 35.950 V:
   for q = -1 the equipotentials |z - a|/|z + a| = m (m = 1/8, 1/4, 1/2, 1, 2, 4, 8) are circles of Apollonius and
   the field lines are the arcs of the circles through both charges that leave -a at the angles k pi/8; for q = +1
   the equipotentials |z^2 - a^2| = 2^j a^2 (j = -3 to 2) are Cassini ovals, with the lemniscate at j = 0, and the
   field lines arg(z^2 - a^2) = k pi/8 are hyperbolas, z = +-sqrt(a^2 + rho e^(i k pi/8)). Equipotentials dashed,
   field lines ink with one arrow head each. The field at P = (3, 4) cm, E = -conj(Phi'), is the accent arrow, at
   1 cm for 500 V/m (the still has 300 V/m; the field reaches 1360 V/m here). At the start, q = -1 and a = 5 cm,
   it is the still picture figs/F4/f4-01-charge-pair.py, with E = (719.0, -539.3) V/m. */
phbFigure("line-charge-pair", (function () {
  var BOX = [-13, 13, -7, 7], W = 420, SC = W / 26, H = 14 * SC, K = 2.0e-9 / (2 * Math.PI * 8.8541878188e-12);
  var PP = [3, 4], MS = [1 / 8, 1 / 4, 1 / 2, 2, 4, 8], NC = 120, NL = 60, RQ = 0.6;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function X(x) { return (x - BOX[0]) * SC; }
  function Y(y) { return (BOX[3] - y) * SC; }
  // the parts of a curve that lie in the box and outside the discs of the charges, as polylines
  function clip(c, pts, a) {
    var out = [], run = [];
    pts.forEach(function (p) {
      var ok = p[0] >= BOX[0] && p[0] <= BOX[1] && p[1] >= BOX[2] && p[1] <= BOX[3] &&
        Math.hypot(p[0] - a, p[1]) > RQ && Math.hypot(p[0] + a, p[1]) > RQ;
      if (ok) run.push([X(p[0]), Y(p[1])]);
      else { if (run.length > 1) out.push(poly(c, run)); run = []; }
    });
    if (run.length > 1) out.push(poly(c, run));
    return out.join("");
  }
  // an arrow head at the point i of a curve, pointing along the curve
  function head(pts, i) {
    var p = pts[i], q = pts[i + 1], x = X(p[0]), y = Y(p[1]), dx = X(q[0]) - x, dy = Y(q[1]) - y;
    var d = Math.hypot(dx, dy) || 1, ux = dx / d, uy = dy / d;
    return '<polygon class="vel head" points="' + f(x + 4 * ux) + "," + f(y + 4 * uy) + " " + f(x - 3 * ux - 3 * uy) +
      "," + f(y - 3 * uy + 3 * ux) + " " + f(x - 3 * ux + 3 * uy) + "," + f(y - 3 * uy - 3 * ux) + '"/>';
  }
  function inbox(p) { return p[0] > BOX[0] && p[0] < BOX[1] && p[1] > BOX[2] && p[1] < BOX[3]; }
  // the arrow head of a field line that leaves the charge at x = c: at the middle point i = mid when it is in the
  // box, or else at the first point in the box 3.5 cm from the charge
  function headon(pts, c, mid) {
    var i;
    if (mid !== null && inbox(pts[mid])) return head(pts, mid);
    for (i = 0; i < pts.length - 1; i++) {
      if (inbox(pts[i]) && Math.hypot(pts[i][0] - c, pts[i][1]) > 3.5) return head(pts, i);
    }
    return "";
  }
  function csqrt(x, y) {
    var r = Math.hypot(x, y), u = Math.sqrt((r + x) / 2), v = Math.sqrt(Math.max(0, (r - x) / 2));
    return [u, y < 0 ? -v : v];
  }
  // the field at P in V/m, from the two charges, with the distances in metres
  function field(q, a) {
    var x1 = (PP[0] + a) / 100, y = PP[1] / 100, x2 = (PP[0] - a) / 100, r1 = x1 * x1 + y * y, r2 = x2 * x2 + y * y;
    return [K * (x1 / r1 + q * x2 / r2), K * (y / r1 + q * y / r2)];
  }
  // q = -1: the circles of Apollonius, and the arcs through both charges that leave -a at the angle beta
  function opposite(a, out) {
    MS.forEach(function (m) {
      var xc = a * (1 + m * m) / (1 - m * m), r = 2 * a * m / Math.abs(1 - m * m), c = [], i;
      for (i = 0; i <= NC; i++) c.push([xc + r * Math.cos(2 * Math.PI * i / NC), r * Math.sin(2 * Math.PI * i / NC)]);
      out.push(clip("alt", c, a));
    });
    out.push(clip("alt", [[0, BOX[2]], [0, BOX[3]]], a));
    var k, s, i, cy, r, a0, a1, pts;
    for (k = 1; k < 8; k++) {
      cy = -a / Math.tan(k * Math.PI / 8); r = Math.hypot(a, cy);
      a0 = Math.atan2(-cy, -a); a1 = Math.atan2(-cy, a);
      if (a1 > a0) a1 -= 2 * Math.PI;
      for (s = 1; s >= -1; s -= 2) {
        pts = [];
        for (i = 0; i <= NL; i++) {
          var t = a0 + (a1 - a0) * i / NL;
          pts.push([r * Math.cos(t), s * (cy + r * Math.sin(t))]);
        }
        out.push(clip("line", pts, a), headon(pts, -a, NL / 2));
      }
    }
    out.push(clip("line", [[BOX[0], 0], [-a, 0]], a), clip("line", [[-a, 0], [a, 0]], a));
    out.push(clip("line", [[a, 0], [BOX[1], 0]], a), head([[0, 0], [0.1, 0]], 0));
  }
  // q = +1: the Cassini ovals |z^2 - a^2| = c, and the hyperbolas arg(z^2 - a^2) = beta
  function same(a, out) {
    var j, k, i, s, c, th, n, pts, z, w;
    for (j = -3; j <= 2; j++) {
      c = a * a * Math.pow(2, j);
      if (c < a * a) {
        // two ovals, round +a and round -a: z = +-sqrt(a^2 + c e^(i th)), the root never crosses its cut
        for (s = 1; s >= -1; s -= 2) {
          pts = [];
          for (i = 0; i <= NC; i++) {
            th = 2 * Math.PI * i / NC;
            z = csqrt(a * a + c * Math.cos(th), c * Math.sin(th));
            pts.push([s * z[0], s * z[1]]);
          }
          out.push(clip("alt", pts, a));
        }
      } else {
        // one curve round both: r^2 = a^2 cos 2 phi + sqrt(c^2 - a^4 sin^2 2 phi), the lemniscate at c = a^2
        pts = [];
        for (i = 0; i <= 2 * NC; i++) {
          th = 2 * Math.PI * i / (2 * NC);
          n = Math.pow(a, 4) * Math.pow(Math.sin(2 * th), 2);
          w = Math.sqrt(Math.max(0, a * a * Math.cos(2 * th) + Math.sqrt(Math.max(0, c * c - n))));
          pts.push([w * Math.cos(th), w * Math.sin(th)]);
        }
        out.push(clip("alt", pts, a));
      }
    }
    // the line k = 8, which runs from each charge to the midpoint and then out along the imaginary axis
    out.push(clip("line", [[-a, 0], [a, 0]], a), clip("line", [[0, BOX[2]], [0, BOX[3]]], a));
    out.push(head([[a / 2, 0], [0, 0]], 0), head([[-a / 2, 0], [0, 0]], 0));
    out.push(head([[0, 4], [0, 5]], 0), head([[0, -4], [0, -5]], 0));
    for (k = 0; k < 16; k++) {
      if (k === 8) continue;
      th = k * Math.PI / 8;
      for (s = 1; s >= -1; s -= 2) {
        pts = [];
        for (i = 0; i <= NL; i++) {
          var rho = 260 * Math.pow(i / NL, 2);
          z = csqrt(a * a + rho * Math.cos(th), rho * Math.sin(th));
          pts.push([s * z[0], s * z[1]]);
        }
        out.push(clip("line", pts, a), headon(pts, s * a, null));
      }
    }
  }

  return {
    view: "0 -22 " + W + " " + f(H + 22),
    model: function (v) {
      var q = v.q < 0 ? -1 : 1, a = Math.max(2, Math.min(8, v.a)), e = field(q, a);
      return { q: q, a: a, Ex: e[0], Ey: e[1], E: Math.hypot(e[0], e[1]), say: q < 0 ? "opposite" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="-22" width="' + W + '" height="' + f(H + 22) + '"/>'];
      if (m.q < 0) opposite(m.a, out); else same(m.a, out);
      [[-m.a, 1], [m.a, m.q]].forEach(function (c) {
        var x = X(c[0]), y = Y(0), r = RQ * SC;
        if (c[1] > 0) {
          out.push('<circle class="soft" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>');
          out.push('<path class="soft" d="M' + f(x - 4) + " " + f(y) + "h8M" + f(x) + " " + f(y - 4) + 'v8"/>');
        } else {
          out.push('<circle class="ground" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>');
          out.push('<path class="axis" d="M' + f(x - 4) + " " + f(y) + 'h8"/>');
        }
      });
      // the field at P, at 1 cm for 500 V/m
      var px = X(PP[0]), py = Y(PP[1]), ex = px + m.Ex / 500 * SC, ey = py - m.Ey / 500 * SC;
      var d = Math.hypot(ex - px, ey - py), ux = (ex - px) / d, uy = (ey - py) / d, bx = ex - 7 * ux, by = ey - 7 * uy;
      out.push('<line class="force" x1="' + f(px) + '" y1="' + f(py) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>');
      out.push('<polygon class="force head" points="' + f(ex) + "," + f(ey) + " " + f(bx - 3.5 * uy) + "," +
        f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>');
      out.push('<circle class="dot-a" cx="' + f(px) + '" cy="' + f(py) + '" r="2.6"/>');
      out.push(tx("lab a", px - 5, py - 5, it("P"), "end"));
      out.push(tx("lab a", (px + ex) / 2 - 9 * uy, (py + ey) / 2 + 9 * ux + 4, '<tspan font-weight="700">E</tspan>'));
      out.push(tx("lab a", 6, -7, it("E") + " = " + t.num(m.E, 1) + " V/m", "start"));
      out.push(tx("lab", W - 6, -7, (vi ? "điện tích phải " : "right charge ") + (m.q < 0 ? "−" : "+") + it("λ") +
        ", " + it("a") + " = " + t.num(m.a, 1) + " cm", "end"));
      return out.join("");
    },
  };
})());
