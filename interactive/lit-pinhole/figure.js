/* E3, chapter 1, fig:lit-pinhole-blur. The blur of a pinhole camera, eq:lit-pinhole-blur: a point far away makes a
   patch of width b = a + 2.44 lambda d'/a on the screen, the hole a itself plus the diffraction spot, with lambda =
   550 nm. The blur is least, b = 2 a*, for the best hole a* = sqrt(2.44 lambda d'). Left, the graph of the still
   picture, figs/E3/e3-01-pinhole-blur.py: the hole (dashed line), the diffraction spot (dashed curve) and their sum
   against a, for the distance d' that the reader sets, with the least blur as a dot and the hole of the reader as a
   ring on the sum. Right, the screen, 40 mm square: the image of the Sun, d' alpha wide with alpha = 9.30 mrad
   (eq:lit-sun-angle), as the ray model draws it from a point hole (dashed circle), and the image that the hole makes.
   Each point of the Sun gives a patch of width b, taken here as a uniform disc, so the image is the disc of the Sun
   spread by that patch, drawn in rings and scaled to its own brightest point. At d' = 1.0 m and a = 1.16 mm the
   graph is the still picture, and the blur is least, 2.32 mm. */
phbFigure("lit-pinhole", (function () {
  var LAM = 550e-9, SUN = 1.392e9 / 1.496e11, W = 380, H = 190;
  var PX0 = 40, PX1 = 228, PY0 = 160, PY1 = 16, AM = 4, BM = 7;          // the graph: a from 0 to 4 mm, b to 7 mm
  var SX = 312, SY = 84, SH = 60, SK = 3;                                // the screen: centre, half side, px per mm
  var WORDS = {
    en: { hole: "hole", dif: "diffraction", blur: "blur", img: "image of the Sun" },
    vi: { hole: "lỗ", dif: "nhiễu xạ", blur: "độ nhòe", img: "ảnh của Mặt Trời" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function X(a) { return PX0 + (PX1 - PX0) * a / AM; }
  function Y(b) { return PY0 - (PY0 - PY1) * b / BM; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // a curve b = g(a) from a0 to 4 mm, only where it lies inside the graph
  function curve(c, g, a0, extra) {
    var pts = [], k, a, b;
    for (k = 0; k <= 200; k++) {
      a = a0 + (AM - a0) * k / 200;
      b = g(a);
      if (b <= BM) pts.push(f(X(a)) + "," + f(Y(b)));
    }
    return pts.length > 1 ? '<polyline class="' + c + '" points="' + pts.join(" ") + '"' + (extra || "") + "/>" : "";
  }
  // the area that two discs of radii p and q share when their centres are s apart
  function shared(p, q, s) {
    if (s >= p + q) return 0;
    if (s <= Math.abs(p - q)) return Math.PI * Math.min(p, q) * Math.min(p, q);
    var u = Math.acos((s * s + p * p - q * q) / (2 * s * p)), w = Math.acos((s * s + q * q - p * p) / (2 * s * q));
    return p * p * u + q * q * w - 0.5 * Math.sqrt((-s + p + q) * (s + p - q) * (s - p + q) * (s + p + q));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = 2.44 * LAM * v.d * 1e6;                       // 2.44 lambda d' in mm^2
      var astar = Math.sqrt(k), dif = k / v.a, b = v.a + dif;
      var say = Math.abs(v.a - astar) <= 0.02 ? "best" : v.a < astar ? "small" : "large";
      return { a: v.a, astar: astar, bmin: 2 * astar, b: b, geo: v.a, dif: dif, img: v.d * SUN * 1e3, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, A = '<tspan class="it">a</tspan>', B = '<tspan class="it">b</tspan>';
      var kk = 2.44 * LAM * v.d * 1e6;
      // the graph: a light grid, the axes with their ticks, the three curves, the least blur and the hole of the reader
      for (k = 1; k <= 3; k++) out.push(ln("grid", PX0, Y(2 * k), PX1, Y(2 * k)));
      out.push(ln("axis", PX0, PY0, PX1 + 6, PY0), ln("axis", PX0, PY0, PX0, PY1 - 6));
      for (k = 0; k <= 4; k++) out.push(ln("tick", X(k), PY0, X(k), PY0 + 3), tx("num", X(k), PY0 + 13, String(k)));
      for (k = 0; k <= 3; k++) out.push(ln("tick", PX0 - 3, Y(2 * k), PX0, Y(2 * k)), tx("num", PX0 - 5, Y(2 * k) + 3.5, String(2 * k), "end"));
      out.push(tx("lab", PX1 + 8, PY0 + 4, A + " (mm)", "start"));
      out.push(tx("lab", PX0 + 4, PY1 - 4, B + " (mm)", "start"));
      out.push(curve("ref", function (a) { return a; }, 0));
      out.push(curve("ref", function (a) { return kk / a; }, 0.05));
      out.push(curve("path", function (a) { return a + kk / a; }, 0.05));
      out.push(tx("lab", X(3.55), Y(3.55) + 14, w.hole, "middle"));
      out.push(tx("lab", X(2.9), Y(kk / 2.9) - 6, w.dif, "middle"));
      out.push(tx("lab", X(3.85), Y(3.85 + kk / 3.85) - 7, w.blur, "end"));
      out.push('<circle class="dot-a" cx="' + f(X(m.astar)) + '" cy="' + f(Y(m.bmin)) + '" r="2.8"/>');
      out.push(tx("lab a", X(m.astar), Y(m.bmin) + 17, t.num(m.astar, 2) + " mm"));
      if (m.b <= BM) out.push('<circle class="line" cx="' + f(X(v.a)) + '" cy="' + f(Y(m.b)) + '" r="5"/>');
      else out.push(ln("line", X(v.a), PY1 + 10, X(v.a), PY1 - 2) + '<polygon class="fill-ink" points="' +
        f(X(v.a)) + "," + f(PY1 - 6) + " " + f(X(v.a) - 3.5) + "," + f(PY1 + 1) + " " + f(X(v.a) + 3.5) + "," + f(PY1 + 1) + '"/>');
      // the screen: the image that the hole makes, in rings, under the sharp image of the ray model
      var R = m.img / 2, r = m.b / 2, top = Math.min(R, r) * Math.min(R, r) * Math.PI, rim = Math.min(R + r, SH / SK + 1);
      out.push('<clipPath id="lit-pinhole-screen"><rect x="' + (SX - SH) + '" y="' + (SY - SH) + '" width="' + 2 * SH +
        '" height="' + 2 * SH + '"/></clipPath>');
      out.push('<rect class="fill-grid" x="' + (SX - SH) + '" y="' + (SY - SH) + '" width="' + 2 * SH + '" height="' +
        2 * SH + '" fill-opacity="0.45"/>');
      var n = 48, dr = rim / n, rings = [];
      for (k = 0; k < n; k++) {
        var s = (k + 0.5) * dr, o = shared(R, r, s) / top;
        if (o > 0.004) {
          rings.push('<circle class="path" cx="' + SX + '" cy="' + SY + '" r="' + f(s * SK) + '" style="stroke-width:' +
            f(dr * SK + 0.3) + "px;stroke-opacity:" + Math.min(1, o).toFixed(3) + '"/>');
        }
      }
      out.push('<g clip-path="url(#lit-pinhole-screen)">' + rings.join("") + "</g>");
      out.push('<circle class="ref" cx="' + SX + '" cy="' + SY + '" r="' + f(R * SK) + '"/>');
      out.push('<rect class="muted" x="' + (SX - SH) + '" y="' + (SY - SH) + '" width="' + 2 * SH + '" height="' + 2 * SH + '"/>');
      out.push(tx("lab", SX, SY - SH - 6, w.img));
      out.push(ln("line", SX + SH - 10 * SK, SY + SH + 10, SX + SH, SY + SH + 10));
      out.push(ln("tick", SX + SH - 10 * SK, SY + SH + 7, SX + SH - 10 * SK, SY + SH + 13), ln("tick", SX + SH, SY + SH + 7, SX + SH, SY + SH + 13));
      out.push(tx("num", SX + SH - 10 * SK - 5, SY + SH + 13.5, "10 mm", "end"));
      return out.join("");
    },
  };
})());
