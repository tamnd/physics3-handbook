/* B1, chapter 10, fig:col-gamut. Three pure lines at 630 nm, 530 nm and 465 nm. P holds X, Y and Z of each line
   at the power that, with the other two at full power, makes the white of equal power at every wavelength, scaled
   so that the three together give X + Y + Z = 1. It comes from the cone curves of data/B1/cone-fundamentals with
   the matrix of CIE 170-2 (_b1_10.xyz), by solving for the three powers. A mix with the shares s of full power has
   X = sum s P[i][0], and so on, and the point (x, y) = (X, Y)/(X + Y + Z). LOC is the edge of the chart, the points
   of the lines from 390 nm to 700 nm in steps of 5 nm (_b1_10.chroma). Left: three discs of light on a dark wall,
   each drawn in the colour of the reader's screen with the brightness of its share, and their overlaps as sums.
   Right: the chart with the triangle and the point of the mix. */
phbFigure("col-mixing", (function () {
  var W = 480, H = 290, X0 = 256, Y0 = 266, K = 250, DX = 112, DY = 150, DR = 52, DD = 34;
  var P = [[0.23869432, 0.10275037, 0.0], [0.043725381, 0.20623946, 0.0058634431],
    [0.050896802, 0.024308038, 0.32752218]];
  var LOC = [0.1664, 0.0183, 0.166, 0.0187, 0.165, 0.0183, 0.1639, 0.0172, 0.163, 0.0165, 0.1613, 0.0159, 0.1596,
    0.0159, 0.1575, 0.0165, 0.1554, 0.0177, 0.1528, 0.0197, 0.1504, 0.0217, 0.1475, 0.0248, 0.1442, 0.0289, 0.14,
    0.0358, 0.1339, 0.0459, 0.1264, 0.0604, 0.1157, 0.0832, 0.1008, 0.1198, 0.0806, 0.176, 0.0565, 0.2536, 0.0312,
    0.3558, 0.0118, 0.4729, 0.0042, 0.5919, 0.0061, 0.7089, 0.0238, 0.7962, 0.0578, 0.8313, 0.0932, 0.8406, 0.1323,
    0.8286, 0.1709, 0.8062, 0.2067, 0.7798, 0.2431, 0.7491, 0.2781, 0.7174, 0.3116, 0.6858, 0.3452, 0.6533, 0.3806,
    0.6185, 0.4145, 0.585, 0.45, 0.5497, 0.4843, 0.5155, 0.5181, 0.4818, 0.5503, 0.4496, 0.5776, 0.4224, 0.6025,
    0.3975, 0.6246, 0.3754, 0.6441, 0.3559, 0.66, 0.34, 0.6729, 0.3271, 0.6837, 0.3163, 0.6927, 0.3073, 0.6991,
    0.3009, 0.7043, 0.2957, 0.7089, 0.2911, 0.713, 0.287, 0.7153, 0.2847, 0.7172, 0.2828, 0.7191, 0.2809, 0.7206,
    0.2794, 0.7215, 0.2785, 0.7222, 0.2778, 0.7226, 0.2774, 0.723, 0.277, 0.7231, 0.2769, 0.7233, 0.2767, 0.7233,
    0.2767];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function CXp(x) { return X0 + K * x; }
  function CYp(y) { return Y0 - K * y; }
  function point(s) {                  // (x, y) of the mix with the shares s, or null when all are off
    var X = 0, Y = 0, Z = 0, i;
    for (i = 0; i < 3; i++) { X += s[i] * P[i][0]; Y += s[i] * P[i][1]; Z += s[i] * P[i][2]; }
    return X + Y + Z > 0 ? [X / (X + Y + Z), Y / (X + Y + Z)] : null;
  }
  function rgb(c) {
    return "rgb(" + c.map(function (v) { return Math.round(255 * Math.min(1, v)); }).join(",") + ")";
  }
  function disc(i, fill, clip) {
    var a = (150 - 120 * i) * Math.PI / 180;
    return '<circle cx="' + f(DX + DD * Math.cos(a)) + '" cy="' + f(DY - DD * Math.sin(a)) + '" r="' + DR + '"' +
      (clip ? ' clip-path="url(#col-mixing-' + clip + ')"' : "") + ' style="fill:' + fill + ';stroke:none"/>';
  }
  function clipDef(id, i) {
    var a = (150 - 120 * i) * Math.PI / 180;
    return '<clipPath id="col-mixing-' + id + '"><circle cx="' + f(DX + DD * Math.cos(a)) + '" cy="' +
      f(DY - DD * Math.sin(a)) + '" r="' + DR + '"/></clipPath>';
  }
  function white(x, y, s, anchor) {    // a label in white on the dark wall
    return '<text class="num" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + anchor + '" style="fill:#ffffff">' +
      s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = [v.red, v.green, v.blue], p = point(s), off = s.filter(function (q) { return q === 0; }).length;
      return { x: p ? p[0] : null, y: p ? p[1] : null,
        say: off === 3 ? "dark" : off === 2 ? "corner" : off === 1 ? "edge" :
          v.red === v.green && v.green === v.blue ? "white" : "inside" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var r = v.red, g = v.green, b = v.blue;
      // the discs: each light alone, then the overlaps of two, then of all three, as sums of the lights
      out.push("<defs>" + clipDef("r", 0) + clipDef("g", 1) + "</defs>");
      out.push('<rect x="8" y="34" width="208" height="230" rx="4" style="fill:#141414;stroke:none"/>');
      out.push(disc(0, rgb([r, 0, 0])), disc(1, rgb([0, g, 0])), disc(2, rgb([0, 0, b])));
      out.push(disc(1, rgb([r, g, 0]), "r"), disc(2, rgb([r, 0, b]), "r"), disc(2, rgb([0, g, b]), "g"));
      out.push('<g clip-path="url(#col-mixing-r)">' + disc(2, rgb([r, g, b]), "g") + "</g>");
      var names = vi ? ["đỏ", "lục", "lam"] : ["red", "green", "blue"];
      out.push(white(DX - 52, 72, names[0], "middle"), white(DX + 52, 72, names[1], "middle"));
      out.push(white(DX, 254, names[2], "middle"));
      out.push(tx("num", DX, 22, vi ? "trên màn hình của bạn" : "on your own screen"));
      // the chart
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", CXp(k / 5), Y0, CXp(k / 5), Y0 + 4), tx("num", CXp(k / 5), Y0 + 16, t.num(k / 5, 1)));
        out.push(ln("tick", X0, CYp(k / 5), X0 - 4, CYp(k / 5)));
        out.push(tx("num", X0 - 7, CYp(k / 5) + 4, t.num(k / 5, 1), "end"));
      }
      out.push(ln("axis", X0, Y0, CXp(0.86), Y0), ln("axis", X0, Y0, X0, CYp(0.88)));
      out.push(tx("num", CXp(0.86), Y0 - 6, it("x"), "end"), tx("num", X0 + 8, CYp(0.88) + 4, it("y"), "start"));
      var pts = [];
      for (k = 0; k < LOC.length; k += 2) pts.push(f(CXp(LOC[k])) + "," + f(CYp(LOC[k + 1])));
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", CXp(LOC[0]), CYp(LOC[1]), CXp(LOC[LOC.length - 2]), CYp(LOC[LOC.length - 1])));
      var c = [point([1, 0, 0]), point([0, 1, 0]), point([0, 0, 1])];
      out.push('<polygon class="soft" fill-opacity="0.8" points="' +
        c.map(function (q) { return f(CXp(q[0])) + "," + f(CYp(q[1])); }).join(" ") + '"/>');
      out.push(tx("num", CXp(c[0][0]) + 6, CYp(c[0][1]) - 6, "630", "start"));
      out.push(tx("num", CXp(c[1][0]) + 8, CYp(c[1][1]) + 2, "530", "start"));
      out.push(tx("num", CXp(c[2][0]) - 7, CYp(c[2][1]) + 4, "465", "end"));
      var w = point([1, 1, 1]);
      out.push('<circle class="dot" cx="' + f(CXp(w[0])) + '" cy="' + f(CYp(w[1])) + '" r="2.2"/>');
      out.push(tx("num", CXp(w[0]) - 6, CYp(w[1]) + 12, "W", "end"));
      if (m.x !== null) {
        out.push('<circle class="dot-a" cx="' + f(CXp(m.x)) + '" cy="' + f(CYp(m.y)) + '" r="4"/>');
      }
      return out.join("");
    },
  };
})());
