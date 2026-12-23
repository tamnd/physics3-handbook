/* F4, chapter 2, fig:ctr-circle-square. The integral of dz/z round a square that the reader moves. The square has
   the side 2 and its centre at cx + i cy; it runs counterclockwise from its lower left corner. Panel (b) plots the
   imaginary part of the running integral of dz/z, the angle turned, against the fraction l/L of the length of the path
   run, from sums of Im log(z_k+1/z_k) over 600 steps of the path, not from the angle of z. It ends at 2 pi when 0 is
   inside the square and at 0 when it is outside, so the closed integral jumps by 2 pi i as the square crosses 0.
   The unit circle (grey) and the square with the corners 2 +- i and 4 +- i (dashed) stay as in the still picture,
   figs/F4/f4-02-circle-square.py; at the start, centre 0, the live square is its square with the corners +-1 +- i,
   and its curve climbs by pi/2 on each side. The centre moves in steps of 0.15 from 0, so a side never runs through
   0, where 1/z has its pole. */
phbFigure("path-pole", (function () {
  var W = 400, H = 196;
  var AX = 92, AY = 96, AS = 24;                             // (a): the origin and px per unit
  var BX0 = 262, BX1 = 388, BT = 24, BB = 168, YLO = -3.6, YHI = 6.9;   // (b)
  var NS = 150;                                              // steps on each side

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
  function head(c, x, y, ux, uy) {
    var bx = x - 6 * ux, by = y - 6 * uy;
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(bx - 3 * uy) + "," +
      f(by + 3 * ux) + " " + f(bx + 3 * uy) + "," + f(by - 3 * ux) + '"/>';
  }
  function ZX(x) { return AX + AS * x; }
  function ZY(y) { return AY - AS * y; }
  function PX(l) { return BX0 + (BX1 - BX0) * l; }
  function PY(y) { return BB - (BB - BT) * (y - YLO) / (YHI - YLO); }
  // the points of the square of side 2 centred at (cx, cy), counterclockwise from its lower left corner
  function square(cx, cy) {
    var c = [[cx - 1, cy - 1], [cx + 1, cy - 1], [cx + 1, cy + 1], [cx - 1, cy + 1], [cx - 1, cy - 1]], zs = [], i, k;
    for (i = 0; i < 4; i++) {
      for (k = i ? 1 : 0; k <= NS; k++) {
        zs.push([c[i][0] + (c[i + 1][0] - c[i][0]) * k / NS, c[i][1] + (c[i + 1][1] - c[i][1]) * k / NS]);
      }
    }
    return zs;
  }
  // the running sum of Im log(z_k+1/z_k), the angle turned
  function turned(zs) {
    var a = [0], k, x, y;
    for (k = 1; k < zs.length; k++) {
      x = zs[k][0] * zs[k - 1][0] + zs[k][1] * zs[k - 1][1];
      y = zs[k][1] * zs[k - 1][0] - zs[k][0] * zs[k - 1][1];
      a.push(a[k - 1] + Math.atan2(y, x));
    }
    return a;
  }
  function curve(c, a) {
    return poly(c, a.map(function (y, k) { return f(PX(k / (a.length - 1))) + "," + f(PY(y)); }));
  }
  var REF = turned(square(3, 0));

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = turned(square(v.cx, v.cy)), dx = Math.abs(v.cx) - 1, dy = Math.abs(v.cy) - 1;
      var wind = Math.round(a[a.length - 1] / (2 * Math.PI)) + 0;
      var dist = dx < 0 && dy < 0 ? -Math.max(dx, dy) : Math.hypot(Math.max(dx, 0), Math.max(dy, 0));
      return { turn: 2 * Math.PI * wind, wind: wind, peak: Math.max.apply(null, a), dist: dist,
               say: wind ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a;
      // (a) the plane: the unit circle and the dashed square stay; the live square moves
      out.push(ln("axis", ZX(-3.6), AY, ZX(4.8), AY), ln("axis", AX, ZY(-2.7), AX, ZY(2.7)));
      [-3, -2, -1, 1, 2, 3, 4].forEach(function (x) { out.push(ln("tick", ZX(x), AY - 2.5, ZX(x), AY + 2.5)); });
      [-2, 3].forEach(function (x) { out.push(tx("num", ZX(x), AY + 13, x < 0 ? "−2" : String(x))); });
      var circ = [];
      for (k = 0; k <= 120; k++) {
        a = 2 * Math.PI * k / 120;
        circ.push(f(ZX(Math.cos(a))) + "," + f(ZY(Math.sin(a))));
      }
      out.push(poly("muted", circ));
      out.push('<rect class="alt" x="' + f(ZX(2)) + '" y="' + f(ZY(1)) + '" width="' + f(2 * AS) + '" height="' +
        f(2 * AS) + '"/>');
      out.push('<rect class="path" x="' + f(ZX(v.cx - 1)) + '" y="' + f(ZY(v.cy + 1)) + '" width="' + f(2 * AS) +
        '" height="' + f(2 * AS) + '"/>');
      out.push(head("force", ZX(v.cx) + 4, ZY(v.cy - 1), 1, 0), head("force", ZX(v.cx) - 4, ZY(v.cy + 1), -1, 0));
      out.push(dot("soft", ZX(v.cx - 1), ZY(v.cy - 1), 3), dot("dot", AX, AY, 2.6));
      out.push(tx("lab", AX - 5, AY - 6, "0", "end"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 44, 14, "(b)", "start"));
      // (b) the angle turned against the fraction of the path run
      var ys = [[-Math.PI, "−" + it("π")], [0, "0"], [Math.PI, it("π")], [2 * Math.PI, "2" + it("π")]];
      ys.forEach(function (p) {
        out.push(ln(p[0] ? "grid" : "tick", PX(0), PY(p[0]), PX(1), PY(p[0])));
        out.push(tx("num", PX(0) - 4, PY(p[0]) + 3.5, p[1], "end"));
      });
      for (k = 0; k <= 4; k++) out.push(ln("tick", PX(k / 4), BB, PX(k / 4), BB + 3));
      [[0, "0"], [0.5, t.num(0.5, 1)], [1, "1"]].forEach(function (p) {
        out.push(tx("num", PX(p[0]), BB + 13, p[1]));
      });
      out.push(ln("axis", PX(0), BB, PX(1), BB), ln("axis", PX(0), BB, PX(0), BT));
      out.push(tx("lab", PX(1), BB + 26, it("ℓ") + "/" + it("L"), "end"));
      out.push(tx("lab", PX(0) + 4, BT - 8, "Im ∫ d" + it("z") + "/" + it("z"), "start"));
      out.push(ln("muted", PX(0), PY(0), PX(1), PY(2 * Math.PI)), curve("alt", REF));
      out.push(curve("path", turned(square(v.cx, v.cy))), dot("dot-a", PX(1), PY(m.turn), 3.2));
      return out.join("");
    },
  };
})());
