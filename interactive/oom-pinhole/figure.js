/* F1, chapter 2, fig:oom-lab-setup. The pinhole camera of lab:oom-pinhole-sun. (a) As panel (a) of
   figs/F1/f1-02-lab-setup.py: rays from the two edges of the Sun cross at the pinhole and make the image of diameter
   d on a card at the distance L, with the two similar triangles shaded (sec The similar triangles); the angles are
   not to scale. (b) The diameter of the image against L: the dashed line d = theta L of a point hole, with the angle
   of the Sun theta = 9.30 mm/m (eq:oom-pinhole), and the line d = theta L + p of a hole of diameter p, which adds the
   same p at each distance (sec The analysis). The reader sets L and p. The readouts give d, the ratio d/L, the
   diameter of the Sun that the ratio gives with r = 1.496 x 10^11 m, and the error of the ratio. At the start values,
   L = 1 m and p = 1 mm, panel (a) is the still picture with a hole of the size of the intercept of the fit. */
phbFigure("oom-pinhole", (function () {
  var W = 380, H = 344, THETA = 9.30, R_SUN = 1.496e11;
  // (a) the drawing, not to scale: the Sun, the pinhole, and 80 px of drawing for each metre of L
  var SX = 46, SR = 28, CY = 82, PX = 150, PXM = 80;
  // (b) the graph
  var GX0 = 62, GX1 = 350, GYT = 192, GYB = 304, LMAX = 2.5, DMAX = 30;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, extra) {
    return '<polygon class="' + c + '"' + (extra || "") + ' points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = THETA * v.L + v.p, ratio = d / v.L;
      return { d: d, ratio: ratio, D: ratio * 1e-3 * R_SUN / 1e9, err: (ratio / THETA - 1) * 100,
        say: v.p === 0 ? "exact" : "hole" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a) the hole is drawn 3 px for each mm; a ray from one edge of the Sun passes the far edge of the hole
      var h = 1.5 * v.p, CX = PX + PXM * v.L, s = (SR + h) / (PX - SX), half = h + s * (CX - PX);
      out.push(tx("lab", 8, 16, en ? "(a) similar triangles" : "(a) tam giác đồng dạng", "start"));
      out.push(poly("fill-soft", [[SX, CY - SR], [SX, CY + SR], [PX, CY]]));
      out.push(poly("fill-soft", [[PX, CY], [CX, CY - half], [CX, CY + half]]));
      out.push('<circle class="body" cx="' + SX + '" cy="' + CY + '" r="' + SR + '"/>');
      out.push(ln("ref", SX, CY - SR, SX, CY + SR));
      out.push(tx("lab", SX + 5, CY + 4, it("D"), "start"));
      out.push(tx("lab", SX, CY + SR + 16, en ? "Sun" : "Mặt Trời"));
      // the foil with its hole, and the card
      out.push(ln("line", PX, CY - 50, PX, CY - h), ln("line", PX, CY + h, PX, CY + 50));
      out.push(tx("lab", PX, CY - 56, en ? "pinhole" : "lỗ kim"));
      out.push(ln("line", CX, CY - 64, CX, CY + 64, ' style="stroke-width:2"'));
      out.push(tx("lab", CX, CY - 70, en ? "card" : "tấm bìa"));
      // the two rays: from the top of the Sun to the bottom of the image, and from the bottom to the top
      out.push(ln("path", SX, CY - SR, CX, CY + half, ' style="stroke-width:1.2"'));
      out.push(ln("path", SX, CY + SR, CX, CY - half, ' style="stroke-width:1.2"'));
      out.push(ln("path", CX + 4, CY - half, CX + 4, CY + half, ' style="stroke-width:3"'));
      out.push(tx("lab a", CX + 9, CY + 4, it("d"), "start"));
      // the distances r (not to scale) and L
      var dy = CY + 52;
      out.push(ln("axis", SX, dy, PX, dy), ln("axis", SX, dy - 3, SX, dy + 3), ln("axis", PX, dy - 3, PX, dy + 3));
      out.push(tx("lab", (SX + PX) / 2, dy + 14, it("r")));
      out.push(ln("axis", PX, dy + 18, CX, dy + 18), ln("axis", CX, dy + 15, CX, dy + 21), ln("axis", PX, dy + 15, PX, dy + 21));
      out.push(tx("lab", (PX + CX) / 2, dy + 32, it("L")));
      // (b) the graph of d against L
      function X(L) { return GX0 + (GX1 - GX0) * L / LMAX; }
      function Y(d) { return GYB - (GYB - GYT) * d / DMAX; }
      var k;
      out.push(tx("lab", 8, GYT - 22, en ? "(b) image against distance" : "(b) ảnh theo khoảng cách", "start"));
      for (k = 0; k <= 5; k++) out.push(ln("axis", X(k / 2), GYB, X(k / 2), GYB + 4), tx("num", X(k / 2), GYB + 15, t.num(k / 2, k % 2 ? 1 : 0)));
      for (k = 0; k <= 30; k += 10) out.push(ln("grid", GX0, Y(k), GX1, Y(k)), tx("num", GX0 - 4, Y(k) + 3.5, String(k), "end"));
      out.push(ln("axis", GX0, GYB, GX1, GYB), ln("axis", GX0, GYB, GX0, GYT));
      out.push(tx("lab", GX0 - 4, GYT - 8, it("d") + " (mm)", "start"));
      out.push(tx("lab", GX1, GYB + 32, it("L") + " (m)", "end"));
      out.push(ln("ref", X(0), Y(0), X(LMAX), Y(THETA * LMAX)));
      out.push(ln("path", X(0), Y(v.p), X(LMAX), Y(THETA * LMAX + v.p), ' style="stroke-width:1.5"'));
      out.push(tx("lab", X(2.08), Y(THETA * 2.08) + 16, (en ? "point hole, " : "lỗ điểm, ") + it("θL"), "start"));
      if (v.p > 0) out.push(tx("lab a", X(1.1), Y(THETA * 1.1 + v.p) - 8, it("θL") + " + " + it("p"), "end"));
      out.push(ln("axis", X(v.L), GYB, X(v.L), Y(m.d), ' style="stroke-dasharray:2 2"'));
      out.push('<circle class="dot-a" cx="' + f(X(v.L)) + '" cy="' + f(Y(m.d)) + '" r="3"/>');
      return out.join("");
    },
  };
})());
