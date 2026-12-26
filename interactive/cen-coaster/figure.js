/* S15, chapter 4, fig:cen-coaster (02-cen-roller-coaster.md). The coaster of _s15_04a.py: the track has its lowest
   points on the ground, the level of zero, and its highest at A (x = 36 m, 40 m up), C (x = 78 m) and D (x = 110 m),
   with B, the bottom of the first drop, at x = 58 m. Between two of these points it follows half a cosine wave, as
   co_height does. Two sliders set the heights of C and D (25 m and 18 m in the text). The cart of ex:cen-coaster,
   m = 500 kg, starts from rest at A, and from A on only gravity does work: no friction, no drag and no motor. So its
   mechanical energy stays at E = m g (40 m) = 196.2 kJ. At the height h, U_g = m g h and K = E - U_g, so
   v = sqrt(2 g (40 m - h)). A hill higher than A stops the cart on its slope at 40 m, the height of A, where K = 0,
   and the cart rolls back; it never reaches the rest of the track. On a hill exactly as high as A, the cart reaches
   the top with zero speed and goes no further. The drawing is the still figs/S15/s15-04-coaster.py with one moment
   in place of four. Left: the track to scale, 2.7 px per metre, above the hatched ground, with the dashed line of the
   start height (as in s15-04-later-hills.py) and the names and heights of A, B, C and D under the ground. The cart
   stands on the track at its place; where it turns back, it is marked turns back. Right: the bars of K, U_g and
   E_th on one base line at the height of the ground, scaled so that the bar of U_g stands as high as the cart, with
   the scale in kilojoules on the left and the dashed line of E at the height of the start line. E_th has no bar,
   since nothing rubs in this model, but it keeps its name. At A, B, C and D the bars have the head of the point.
   The bar colours are those of BAR_COLORS in figs/S15/_s15_03a.py, put in the colours of the page that the
   chapter 3 figures use: K in the accent (rose in the stills), U_g in the grey of the ground (blue in the stills). */
phbFigure("cen-coaster", (function () {
  var G = 9.81, M = 500, H1 = 40, XA = 36, TOL = 1e-9;
  var SW = 560, SH = 212, TX = 16, PM = 2.7, FY = 164, AX = 430, BW = 24, GAP = 10, BX = 446;
  var KE = PM * H1 / (M * G * H1 / 1000);          // px per kJ: the bar of U_g as high as the cart
  var WORDS = {
    zero: ["level of zero", "mức không"],
    start: ["start height", "độ cao xuất phát"],
    back: ["turns back", "quay lại"]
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
  function pl(c, p, extra) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var DASH = ' style="stroke-dasharray:3 3"';
  // the highest and lowest points of the track (x, h) in metres, with C and D at the heights hc and hd
  function knots(hc, hd) {
    return [[0, 0], [8, 0], [XA, H1], [58, 0], [78, hc], [96, 0], [110, hd], [122, 0], [140, 0]];
  }
  // the height of the track at x, and its slope dh/dx: half a cosine wave between two knots
  function track(k, x) {
    for (var i = 0; i + 1 < k.length; i++) {
      var x0 = k[i][0], h0 = k[i][1], x1 = k[i + 1][0], h1 = k[i + 1][1];
      if (x >= x0 - TOL && x <= x1 + TOL) {
        var s = (x - x0) / (x1 - x0);
        return [h0 + (h1 - h0) * (1 - Math.cos(Math.PI * s)) / 2, (h1 - h0) * Math.PI * Math.sin(Math.PI * s) / (2 * (x1 - x0))];
      }
    }
    return [0, 0];
  }
  function X(x) { return TX + PM * x; }
  function Y(h) { return FY - PM * h; }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var k = knots(v.hc, v.hd), E = M * G * H1 / 1000, xc = v.x, hill = null, hh = null, say;
      // the first hill as high as A or higher stops the cart at 40 m on its rising slope
      [["C", 58, 78, v.hc], ["D", 96, 110, v.hd]].forEach(function (q) {
        if (hill !== null || q[3] < H1 - TOL) return;
        var xt = q[3] > H1 + TOL ? q[1] + (q[2] - q[1]) * Math.acos(1 - 2 * H1 / q[3]) / Math.PI : q[2];
        if (v.x >= xt - TOL) { hill = q[0]; hh = q[3]; xc = xt; }
      });
      var h = hill !== null ? H1 : track(k, xc)[0], K = Math.max(0, E - M * G * h / 1000);
      if (hill !== null) say = hh > H1 + TOL ? "back" : "level";
      else if (Math.abs(v.x - XA) < TOL) say = "rest";
      else if (h < TOL) say = "ground";
      else if (Math.abs(v.x - 78) < TOL) { say = "top"; hill = "C"; hh = v.hc; }
      else if (Math.abs(v.x - 110) < TOL) { say = "top"; hill = "D"; hh = v.hd; }
      else say = "ride";
      return { x: v.x, xc: xc, h: h, Ug: M * G * h / 1000, K: K, E: E, v: Math.sqrt(2 * K * 1000 / M), hill: hill,
        hh: hh, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], i;
      var vi = t.lang === "vi" ? 1 : 0, k = knots(v.hc, v.hd), yl = Y(H1);
      // the ground, hatched below, with the level of zero under it on the left
      out.push(ln("line", TX - 4, FY, X(140) + 4, FY));
      for (i = 0; i < 38; i++) out.push(ln("tick", TX + 2 + 10 * i, FY, TX - 4 + 10 * i, FY + 6));
      out.push(tx("lab", TX - 4, FY + 19, WORDS.zero[vi]));
      // the dashed line of the start height, with its name on the left of A
      out.push(ln("ref", TX, yl, X(140), yl));
      out.push(tx("lab", X(XA) - 17, yl - 5, WORDS.start[vi], "end"));
      // the track
      var pts = [];
      for (i = 0; i <= 280; i++) pts.push([X(i / 2), Y(track(k, i / 2)[0])]);
      out.push(pl("line", pts));
      // the points A, B, C and D, with their names and heights under the ground
      [["A", XA, H1], ["B", 58, 0], ["C", 78, v.hc], ["D", 110, v.hd]].forEach(function (p) {
        out.push(circ("dot", X(p[1]), Y(p[2]), 2.2));
        out.push(tx("lab", X(p[1]), FY + 19, p[0], "middle"));
        out.push(tx("lab", X(p[1]), FY + 33, t.num(p[2], 0) + " m", "middle"));
      });
      // the cart, on the track at its place, along the slope
      var c = track(k, m.xc), hc = m.say === "back" || m.say === "level" ? H1 : c[0];
      var ang = -Math.atan(c[1]) * 180 / Math.PI, cx = X(m.xc), cy = Y(hc);
      out.push('<g transform="translate(' + f(cx) + "," + f(cy) + ") rotate(" + f(ang) + ')">' +
        rect("ground", -8, -12, 16, 7) + circ("body", -4.5, -2.6, 2.4) + circ("body", 4.5, -2.6, 2.4) + "</g>");
      if (m.say === "back") out.push(tx("lab", cx - 18, yl - 6, WORDS.back[vi], "end"));
      // the scale of the bars in kilojoules
      out.push(ln("axis", AX, FY, AX, FY - KE * 200 - 8));
      for (i = 0; i <= 4; i++) {
        out.push(ln("tick", AX - 4, FY - KE * 50 * i, AX, FY - KE * 50 * i));
        out.push(tx("num", AX - 7, FY - KE * 50 * i + 4, t.num(50 * i, 0), "end"));
      }
      out.push(tx("num", AX, FY - KE * 200 - 14, "(kJ)", "middle"));
      // the bars of K, U_g and E_th, a bar of zero not drawn, with their names under the base line
      [["K", m.K], ["Ug", m.Ug], ["Eth", 0]].forEach(function (b, j) {
        var bx = BX + j * (BW + GAP), hb = KE * b[1];
        if (hb >= 0.5) out.push(rect(b[0] === "K" ? "soft" : "ground", bx, FY - hb, BW, hb));
        out.push(tx(b[0] === "K" ? "lab a" : "lab", bx + BW / 2, FY + 15, b[0] === "K" ? it("K") :
          b[0] === "Ug" ? sym("U", "g") : sym("E", "th"), "middle"));
      });
      out.push(ln("line", AX + 6, FY, BX + 3 * BW + 2 * GAP + 6, FY));
      // the head of the group at A, B, C and D, where the cart gets there
      var heads = { 36: "A", 58: "B", 78: "C", 110: "D" };
      if (heads[v.x] && Math.abs(m.xc - v.x) < TOL) out.push(tx("lab", BX + 1.5 * BW + GAP, FY + 32, heads[v.x], "middle"));
      // the mechanical energy E, dashed, the same at every point
      var ye = FY - KE * m.E, xe = BX + 3 * BW + 2 * GAP + 6;
      out.push(ln("ref", AX + 6, ye, xe, ye));
      out.push(tx("lab", xe + 4, ye + 4, it("E")));
      return out.join("");
    }
  };
})());
