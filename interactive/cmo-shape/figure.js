/* S15, chapter 8, fig:cmo-shape (04-cmo-plumb-lab.md, "A cut corner"), the moving version of the still
   figs/S15/s15-08-shape.py. The uniform card L of ex:cmo-l-shape, arms 20 cm long and 4 cm wide, on x and y axes
   from its outer corner O. The reader sets the side s of a square cut off the outer corner of the end of the foot,
   from 0 to 4 cm. The centre of mass is eq:cmo-plane with the areas as masses: the whole L (144 cm2 at
   (6.44, 6.44) cm) minus the cut square (s^2 at (20 - s/2, s/2) cm), so it moves straight away from the cut square.
   The drawing is the still: the card with the cut square dashed and its side marked to the right of it, the holes 1 at
   (2, 19) cm and 4 at (15, 2) cm, a dashed plumb line from each hole through the centre of mass and 3 cm past it,
   the old centre of mass of the whole L as a hollow dot and the new one as the sign of a centre of mass. The axes
   have a tick every 4 cm. At the start (s = 4 cm) it shows the centre at (5.0, 7.0) cm, as the still does. */
phbFigure("cmo-shape", (function () {
  var LL = 20, LW = 4, TOL = 1e-9, PAST = 3;
  var A0 = LL * LW + (LL - LW) * LW;
  var GX = (LL * LW * LW / 2 + (LL - LW) * LW * (LW + (LL - LW) / 2)) / A0;
  var GY = (LL * LW * LL / 2 + (LL - LW) * LW * LW / 2) / A0;
  var HOLES = [[1, 2, 19], [4, 15, 2]];
  var SW = 290, SH = 266, X0 = 30, Y0 = 244, K = 10, XE = X0 + 23.5 * K, YE = Y0 - 23 * K;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function P(x, y) { return [X0 + K * x, Y0 - K * y]; }
  // the sign of a centre of mass: a circle with two opposite quarters filled
  function cmMark(x, y, r) {
    var q = ' style="fill:var(--ink, #1a1a1a)"/>';
    return '<circle class="body" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '" style="stroke-width:1.2"/>' +
      '<path d="M ' + f(x) + " " + f(y) + " L " + f(x + r) + " " + f(y) + " A " + f(r) + " " + f(r) + " 0 0 0 " +
      f(x) + " " + f(y - r) + ' Z"' + q +
      '<path d="M ' + f(x) + " " + f(y) + " L " + f(x - r) + " " + f(y) + " A " + f(r) + " " + f(r) + " 0 0 0 " +
      f(x) + " " + f(y + r) + ' Z"' + q;
  }
  // the outline of the L with a square of side s cut off the outer corner of the end of the foot, as outline()
  // of _s15_08c.py
  function outline(s) {
    if (s <= TOL) return [[0, 0], [LL, 0], [LL, LW], [LW, LW], [LW, LL], [0, LL]];
    if (s >= LW - TOL) return [[0, 0], [LL - LW, 0], [LL - LW, LW], [LW, LW], [LW, LL], [0, LL]];
    return [[0, 0], [LL - s, 0], [LL - s, s], [LL, s], [LL, LW], [LW, LW], [LW, LL], [0, LL]];
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var s = v.s, a = s * s, A = A0 - a, cx = LL - s / 2, cy = s / 2, say;
      var x = (A0 * GX - a * cx) / A, y = (A0 * GY - a * cy) / A;
      if (s <= TOL) say = "none";
      else if (s >= LW - TOL) say = "full";
      else say = "cut";
      return { s: s, A: A, xe: LL - s, xcm: x, ycm: y, d: Math.sqrt((x - GX) * (x - GX) + (y - GY) * (y - GY)), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var s = v.s, i, g = P(m.xcm, m.ycm);
      // the cut square dashed, the card over it (so that its edge covers the dashes), and the side of the square marked
      // to the right of it, its label kept clear of the x axis
      var a = P(LL - s, 0), b = P(LL, s);
      if (s > TOL) {
        out.push('<rect class="ref" x="' + f(a[0]) + '" y="' + f(b[1]) + '" width="' + f(b[0] - a[0]) + '" height="' +
          f(a[1] - b[1]) + '"/>');
      }
      out.push(pg("ground", outline(s).map(function (q) { return P(q[0], q[1]); }),
        ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.3"'));
      if (s > TOL) {
        var xd = b[0] + 9, yl = Math.min((a[1] + b[1]) / 2, Y0 - 10) + 3.5;
        out.push(ln("muted", b[0] + 3, b[1], xd + 4, b[1]));
        if (a[1] - b[1] >= 16) {
          out.push(ln("muted", xd, b[1] + 5, xd, a[1] - 5, ' style="stroke-width:1"'));
          out.push(pg("fill-ink head", [[xd, b[1]], [xd - 2.6, b[1] + 6], [xd + 2.6, b[1] + 6]]));
          out.push(pg("fill-ink head", [[xd, a[1]], [xd - 2.6, a[1] - 6], [xd + 2.6, a[1] - 6]]));
        } else {
          out.push(ln("muted", xd, b[1], xd, a[1], ' style="stroke-width:1"'));
        }
        out.push(tx("num", xd + 5, yl, t.num(s, Math.abs(s - Math.round(s)) < TOL ? 0 : 1) + " cm", "start"));
      }
      // the axes, with a tick every 4 cm
      out.push(ln("axis", X0, Y0, XE, Y0), pg("fill-ink head", [[XE + 6, Y0], [XE, Y0 - 2.6], [XE, Y0 + 2.6]]));
      out.push(ln("axis", X0, Y0, X0, YE), pg("fill-ink head", [[X0, YE - 6], [X0 - 2.6, YE], [X0 + 2.6, YE]]));
      out.push(tx("num", XE + 6, Y0 + 15, it("num", "x") + '<tspan class="num"> (cm)</tspan>', "end"));
      out.push(tx("num", X0 + 8, YE + 2, it("num", "y") + '<tspan class="num"> (cm)</tspan>', "start"));
      out.push(tx("num", X0 - 5, Y0 + 13, "O", "end"));
      for (i = 4; i <= LL; i += 4) {
        out.push(ln("axis", X0 + K * i, Y0, X0 + K * i, Y0 + 3), tx("num", X0 + K * i, Y0 + 13, t.num(i, 0)));
        out.push(ln("axis", X0 - 3, Y0 - K * i, X0, Y0 - K * i), tx("num", X0 - 5, Y0 - K * i + 3.5, t.num(i, 0), "end"));
      }
      // the plumb lines from the holes through the centre of mass and 3 cm past it, then the holes with their names
      HOLES.forEach(function (h) {
        var dx = m.xcm - h[1], dy = m.ycm - h[2], n = Math.sqrt(dx * dx + dy * dy);
        var p = P(h[1], h[2]), q = P(m.xcm + PAST * dx / n, m.ycm + PAST * dy / n);
        out.push(ln("path", p[0], p[1], q[0], q[1], ' style="stroke-width:1;stroke-dasharray:4 3"'));
      });
      HOLES.forEach(function (h) {
        var p = P(h[1], h[2]);
        out.push('<circle class="body" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="2.6" style="stroke-width:1"/>');
        if (h[0] === 1) out.push(tx("num", p[0] + 6, p[1] + 3.5, "1", "start"));
        else out.push(tx("num", p[0], p[1] + 13, "4"));
      });
      // the old centre of mass, of the whole L, as a hollow dot, and the new one as its sign
      var g0 = P(GX, GY);
      out.push('<circle class="body" cx="' + f(g0[0]) + '" cy="' + f(g0[1]) + '" r="3.2" style="stroke-width:1"/>');
      out.push(cmMark(g[0], g[1], 6));
      return out.join("");
    }
  };
})());
