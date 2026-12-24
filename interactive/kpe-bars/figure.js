/* S15, chapter 3, fig:kpe-drop-bars (05-kpe-bar-charts.md). The fall of ex:kpe-drop: a ball of m = 0.50 kg falls from
   rest through 2.0 m to the floor, the level of zero, with no drag. After a fall of s it is h = 2.0 m - s above the
   floor, with U_g = m g h (eq:kpe-gravity) and K = m g s, the work of gravity, so v = sqrt(2 g s). With no drag and
   no work from outside the ball and the Earth, the total K + U_g stays at 9.81 J. The drawing is the still
   figs/S15/s15-03-drop-bars.py with one moment in place of three. Left: the dashed path above the hatched floor,
   marked level of zero, the drop of 2.0 m, 110 px per metre, faint outlines of the ball at the three moments of the
   still (top, halfway, at the floor), the ball at its height and the measure of h. Right: the bars of K and U_g on
   one base line at the height of the floor, scaled as in the still so that the bar of U_g stands as high as the
   ball, 110 / (m g) px per joule, with the scale in joules on the left, and a dashed line at the total K + U_g. A bar
   of zero is not drawn, but it keeps its name; at the three moments of the still the group has its head. The bar
   colours are those of BAR_COLORS in figs/S15/_s15_03a.py, put in the colours of the page that the chapter 2
   figures use: K in the accent (rose in the stills), U_g in the grey of the ground (blue in the stills). */
phbFigure("kpe-bars", (function () {
  var M = 0.5, G = 9.81, H = 2, TOL = 1e-9;
  var SW = 560, SH = 330, FY = 280, PM = 110, PX = 90, R = 11, AX = 286, CX = 410, BW = 40, GAP = 24;
  var KE = PM / (M * G);
  var WORDS = {
    zero: ["level of zero", "mức không"],
    heads: [["top", "trên cùng"], ["halfway", "nửa đường"], ["at the floor", "sát sàn"]]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, p, extra) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var DOT = ' style="stroke-dasharray:1.5 2.5"', DASH = ' style="stroke-dasharray:3 3"', THIN = ' style="stroke-width:1"';
  // a small filled arrowhead at (x, y), pointing up (d = -1) or down (d = 1)
  function head(x, y, d) { return poly("fill-ink", [[x, y], [x - 3, y - 7 * d], [x + 3, y - 7 * d]]); }
  // the centre of the ball after a fall of s; at the floor it rests on the floor, as in the still
  function ballY(s) { return Math.min(FY - PM * (H - s), FY - R); }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var s = v.s, h = H - s, say;
      if (s <= TOL) say = "top";
      else if (Math.abs(s - 1) < TOL) say = "half";
      else if (s >= H - TOL) say = "floor";
      else say = "fall";
      return { s: s, h: h, Ug: M * G * h, K: M * G * s, E: M * G * H, v: Math.sqrt(2 * G * s), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], k;
      var vi = t.lang === "vi" ? 1 : 0, yt = FY - PM * H, yb = FY - PM * m.h;
      // the floor, hatched below, and the level of zero
      out.push(ln("line", 20, FY, 190, FY));
      for (k = 0; k < 17; k++) out.push(ln("tick", 24 + 10 * k, FY, 18 + 10 * k, FY + 6));
      out.push(tx("lab", 20, FY + 22, WORDS.zero[vi]));
      // the path, the outlines of the three moments of the still and the ball
      out.push(ln("muted", PX, yt, PX, FY - R, DASH));
      [0, 1, 2].forEach(function (s) { out.push(circ("muted", PX, ballY(s), R, DOT)); });
      out.push(circ("body", PX, ballY(m.s), R));
      // the drop of 2.0 m
      var dx = PX + 42;
      out.push(ln("muted", dx, yt + 2, dx, FY - 2), head(dx, yt, -1), head(dx, FY, 1));
      out.push(ln("muted", dx - 5, yt, dx + 5, yt));
      out.push(tx("lab", dx + 6, (yt + FY) / 2 + 4, t.num(H, 1) + " m"));
      // the height h of the ball, on the left of the path
      if (m.h * PM >= 1) {
        var hx = PX - 30;
        out.push(ln("muted", hx, yb, hx, FY), ln("muted", hx - 4, yb, hx + 4, yb));
        if (m.h * PM >= 16) out.push(tx("lab", hx - 5, (yb + FY) / 2 + 4, it("h"), "end"));
        else out.push(tx("lab", hx, yb - 5, it("h"), "middle"));
      }
      // the scale of the bars in joules
      out.push(ln("axis", AX, FY, AX, FY - KE * 10 - 8));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", AX - 4, FY - KE * 2 * k, AX, FY - KE * 2 * k));
        out.push(tx("num", AX - 7, FY - KE * 2 * k + 4, t.num(2 * k, 0), "end"));
      }
      out.push(tx("num", AX, FY - KE * 10 - 14, "(J)", "middle"));
      // the bars of K and U_g, a bar of zero not drawn, with their names under the base line
      var x = CX - BW - GAP / 2;
      [["K", m.K], ["Ug", m.Ug]].forEach(function (b, j) {
        var bx = x + j * (BW + GAP), hb = KE * b[1];
        if (hb >= 0.5) out.push(rect(b[0] === "K" ? "soft" : "ground", bx, FY - hb, BW, hb));
        out.push(tx(b[0] === "K" ? "lab a" : "lab", bx + BW / 2, FY + 15, b[0] === "K" ? it("K") : sym("U", "g"),
          "middle"));
      });
      out.push(ln("line", AX + 10, FY, CX + BW + GAP / 2 + 22, FY));
      // the head of the group at the three moments of the still
      var i = [0, 1, 2].filter(function (s) { return Math.abs(m.s - s) < TOL; });
      if (i.length) out.push(tx("lab", CX, FY + 34, WORDS.heads[i[0]][vi], "middle"));
      // the total K + U_g, dashed, the same at every moment
      var ye = FY - KE * m.E, xe = CX + BW + GAP / 2 + 40;
      out.push(ln("ref", AX + 10, ye, xe, ye));
      out.push(tx("lab", xe + 6, ye + 4, it("K") + " + " + sym("U", "g")));
      return out.join("");
    }
  };
})());
