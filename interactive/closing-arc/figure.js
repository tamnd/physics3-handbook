/* F4, chapter 2, fig:ctr-closing. Closing the path for the integral of 1/(1 + z^2) along the real line. The closed
   path runs along the real axis from -R to R and back along the half circle C_R of radius R in the upper half plane,
   counterclockwise. Its integral is 2 pi i times the residue inside: pi once the pole at i is inside (R > 1) and 0
   while it is outside (R < 1). The segment gives 2 arctan R, so the half circle gives pi - 2 arctan R for R > 1 and
   -2 arctan R for R < 1, and its size stays below the bound pi R/|R^2 - 1|, the length of C_R times the largest
   |1/(1 + z^2)| on it. At the start value, R = 2, the picture is the still one, figs/F4/f4-02-closing.py: the part of
   the half circle is 0.927 at R = 2, 0.395 at R = 5 and 0.199 at R = 10 (dots). (a) The plane, which zooms out as R
   grows past 5; the half circle of radius 5 is dashed. (b) The part of the half circle (accent), its bound (dashed)
   and the part of the segment (ink) against R; the grey dashed line is their sum, 0 and then pi. The slider steps by
   0.15 from 0.2, so R is never 1, where the pole would lie on the path. */
phbFigure("closing-arc", (function () {
  var W = 400, H = 200;
  var AX = 112, AY = 150, AS = 98;                          // panel (a): the origin and the half width in px
  var BX0 = 262, BX1 = 390, BT = 22, BB = 168, RMAX = 10.5, YLO = -1.8, YHI = 3.4;   // panel (b)

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function head(c, x, y, ux, uy) {             // an arrowhead with its tip at (x, y), pointing along (ux, uy)
    var bx = x - 6 * ux, by = y - 6 * uy;
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(bx - 3 * uy) + "," +
      f(by + 3 * ux) + " " + f(bx + 3 * uy) + "," + f(by - 3 * ux) + '"/>';
  }
  function seg(R) { return 2 * Math.atan(R); }
  function part(R) { return (R > 1 ? Math.PI : 0) - seg(R); }
  function bound(R) { return Math.PI * R / Math.abs(R * R - 1); }
  function PX(r) { return BX0 + (BX1 - BX0) * r / RMAX; }
  function PY(y) { return BB - (BB - BT) * (y - YLO) / (YHI - YLO); }
  // a curve of panel (b) over R from a to b, cut where it leaves the box
  function curve(c, g, a, b, n) {
    var out = [], run = [], k, r, y;
    for (k = 0; k <= n; k++) {
      r = a + (b - a) * k / n;
      y = g(r);
      if (y >= YLO && y <= YHI) run.push(f(PX(r)) + "," + f(PY(y)));
      else if (run.length) { if (run.length > 1) out.push(poly(c, run)); run = []; }
    }
    if (run.length > 1) out.push(poly(c, run));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R = v.R, s = seg(R), sum = R > 1 ? Math.PI : 0;
      return { seg: s, arc: sum - s, sum: sum, bound: bound(R), say: R > 1 ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, R = v.R;
      // (a) the plane: the scale keeps the half circle of radius 5 and the live one in view
      var hw = Math.max(5.5, 1.1 * R), s = AS / hw;
      function ZX(x) { return AX + s * x; }
      function ZY(y) { return AY - s * y; }
      out.push(ln("axis", AX - AS - 4, AY, AX + AS + 4, AY), ln("axis", AX, AY + 26, AX, ZY(Math.min(1.1 * R, hw))));
      var ref = [], live = [];
      for (k = 0; k <= 90; k++) {
        a = Math.PI * k / 90;
        ref.push(f(ZX(5 * Math.cos(a))) + "," + f(ZY(5 * Math.sin(a))));
        live.push(f(ZX(R * Math.cos(a))) + "," + f(ZY(R * Math.sin(a))));
      }
      out.push(poly("ref", ref));
      out.push(ln("path", ZX(-R), AY, ZX(R), AY), poly("path", live));
      out.push(head("force", ZX(R / 2) + 3, AY, 1, 0), head("force", ZX(0) - 3, ZY(R), -1, 0));
      out.push(tx("lab a", ZX(R * Math.cos(0.75)) + 6, ZY(R * Math.sin(0.75)) - 4, it("C") + sb(it("R")), "start"));
      // the ticks at -R and R, and at -5 and 5 where they do not crowd them
      [[-R, "−" + it("R")], [R, it("R")]].forEach(function (p) {
        out.push(ln("tick", ZX(p[0]), AY - 3, ZX(p[0]), AY + 3), tx("lab", ZX(p[0]), AY + 14, p[1]));
      });
      if (Math.abs(R - 5) * s > 16) {
        [-5, 5].forEach(function (x) {
          out.push(ln("tick", ZX(x), AY - 3, ZX(x), AY + 3), tx("num", ZX(x), AY + 13, x < 0 ? "−5" : "5"));
        });
      }
      // the poles: the one at i is inside once R passes 1, the one at -i never is
      out.push(dot(R > 1 ? "dot" : "body", AX, ZY(1), 3), dot("body", AX, ZY(-1), 3));
      out.push(tx("lab", AX + 7, ZY(1) + 4, it("i"), "start"), tx("lab", AX + 7, ZY(-1) + 4, "−" + it("i"), "start"));
      out.push(tx("lab", 12, 14, "(a)", "start"), tx("lab", BX0 - 34, 14, "(b)", "start"));
      // (b) the parts against R
      for (k = -1; k <= 3; k++) {
        out.push(ln(k ? "grid" : "tick", PX(0), PY(k), PX(RMAX), PY(k)));
        out.push(tx("num", PX(0) - 4, PY(k) + 3.5, k < 0 ? "−1" : String(k), "end"));
      }
      for (k = 2; k <= 10; k += 2) out.push(tx("num", PX(k), BB + 12, String(k)));
      out.push(tx("num", PX(0), BB + 12, "0"));
      out.push(ln("axis", PX(0), BB, PX(RMAX), BB), ln("axis", PX(0), BB, PX(0), BT));
      out.push(tx("lab", PX(RMAX), BB + 26, it("R"), "end"));
      out.push(ln("alt", PX(0), PY(0), PX(1), PY(0)), ln("alt", PX(1), PY(Math.PI), PX(RMAX), PY(Math.PI)));
      out.push(tx("num", PX(RMAX) + 2, PY(Math.PI) - 4, it("π"), "end"));
      out.push(curve("line", seg, 0, RMAX, 200));
      out.push(curve("ref", function (r) { return -bound(r); }, 0, 0.999, 300));
      out.push(curve("ref", bound, 1.001, RMAX, 600));
      out.push(curve("path", part, 0, 0.999, 100), curve("path", part, 1.001, RMAX, 300));
      [2, 5, 10].forEach(function (r) { out.push(dot("dot", PX(r), PY(part(r)), 2.2)); });
      out.push(ln("ref", PX(R), BT, PX(R), BB), dot("dot-a", PX(R), PY(m.arc), 3.4));
      out.push(tx("lab a", PX(6.2), PY(part(6.2)) - 14, it("C") + sb(it("R")), "start"));
      out.push(tx("num", PX(4.6), PY(seg(4.6)) + 13, "2 arctan " + it("R"), "start"));
      return out.join("");
    },
  };
})());
