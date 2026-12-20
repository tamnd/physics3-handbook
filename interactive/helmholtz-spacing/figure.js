/* E1, chapter 8, fig:bsv-helmholtz-spacing. The field on the axis of two equal coils of radius R at z = -d/2 and
   z = +d/2, eq:bsv-two-coils, in units of mu0 N I/R against z/R, as in figs/E1/e1-08-helmholtz-spacing.py: each coil
   gives (1/2)/(1 + (z -+ d/2)^2)^(3/2) (loop_axis/2 of _e1_08.py). The curves of the still picture, d = R/2, R and
   3R/2, stay in grey; the live spacing is in the accent. The band is where the live field stays within 1 percent of
   its centre value: a scan in steps of 0.001 R finds the first step out of the band, and 60 halvings of that step find
   its edge, as the bisection of the still program does for d = R (0.314 R). The readout is the centre value, 8/5^(3/2)
   = 0.7155 at d = R (eq:bsv-helmholtz-centre), the half width of the band, and the centre field of the pair of
   ex:bsv-helmholtz-pair: R = 15 cm, 100 turns, 2.0 A, mu0 = 1.25663706127e-6 N/A^2, 1.20e-3 T at d = R. The
   slider stops at 3R/2, so that the live curve stays under the name of the dashed curve. */
phbFigure("helmholtz-spacing", (function () {
  var MU0 = 1.25663706127e-6, NI = 100 * 2.0, RC = 0.15;
  var W = 330, H = 200, GX0 = 54, GX1 = 294, GY0 = 152, GY1 = 32;
  function GX(z) { return GX0 + (GX1 - GX0) * (z + 2) / 4; }
  function GY(b) { return GY0 - (GY0 - GY1) * b; }
  function loop(z) { return 1 / Math.pow(1 + z * z, 1.5); }
  function pair(z, d) { return 0.5 * (loop(z - d / 2) + loop(z + d / 2)); }
  function band(d) {
    var b0 = pair(0, d), z = 0, k, lo, hi;
    function inside(x) { return Math.abs(pair(x, d) - b0) < 0.01 * b0; }
    while (z < 2 && inside(z + 0.001)) z += 0.001;
    if (z >= 2) return 2;
    lo = z; hi = z + 0.001;
    for (k = 0; k < 60; k++) {
      var mid = (lo + hi) / 2;
      if (inside(mid)) lo = mid; else hi = mid;
    }
    return lo;
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function curve(c, d, extra) {
    var pts = [], k, n = 200;
    for (k = 0; k <= n; k++) {
      var z = -2 + 4 * k / n;
      pts.push(f(GX(z)) + "," + f(GY(pair(z, d))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(x, y, dx, dy) {
    return '<polygon class="fill-ink" points="' + f(x) + "," + f(y) + " " + f(x - 6 * dx - 2.6 * dy) + "," +
      f(y - 6 * dy - 2.6 * dx) + " " + f(x - 6 * dx + 2.6 * dy) + "," + f(y - 6 * dy + 2.6 * dx) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = v.d, b0 = pair(0, d), h = 1e-3, curv = (pair(h, d) - 2 * b0 + pair(-h, d)) / (h * h);
      return { d: d, B0: b0, z1: band(d), Bt: b0 * MU0 * NI / RC * 1e3,
        say: Math.abs(d - 1) < 1e-9 ? "flat" : (curv < 0 ? "peak" : "dip") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      // the band of 1 percent for the live spacing
      out.push('<rect class="fill-soft" x="' + f(GX(-m.z1)) + '" y="' + f(GY(1)) + '" width="' + f(GX(m.z1) - GX(-m.z1)) +
        '" height="' + f(GY(0) - GY(1)) + '"/>');
      [-2, -1, 0, 1, 2].forEach(function (z) {
        out.push(ln("grid", GX(z), GY(0), GX(z), GY(1)), tx("num", GX(z), GY(0) + 13, z < 0 ? "−" + (-z) : String(z)));
      });
      [0, 0.25, 0.5, 0.75, 1].forEach(function (b) {
        out.push(ln("grid", GX(-2), GY(b), GX(2), GY(b)), tx("num", GX0 - 5, GY(b) + 3.5, t.num(b, b === 0 || b === 1 ? 0 : 2), "end"));
      });
      out.push(ln("axis", GX0, GY0, GX1 + 14, GY0), head(GX1 + 18, GY0, 1, 0));
      out.push(ln("axis", GX0, GY0, GX0, GY1 - 10), head(GX0, GY1 - 14, 0, -1));
      out.push(tx("lab", GX1 + 20, GY0 - 6, it("z") + "/" + it("R"), "end"));
      out.push(tx("lab", GX0 + 8, GY1 - 14, it("B") + " / (" + it("μ") + '<tspan class="sub" dy="3">0</tspan><tspan dy="-3">' +
        "</tspan>" + it("N") + it("I") + "/" + it("R") + ")", "start"));
      // the curves of the still picture in grey, and the live spacing
      out.push(curve("muted", 0.5), curve("muted", 1.0), curve("muted", 1.5, ' stroke-dasharray="4 3"'));
      out.push(tx("lab", GX(0.3) + 4, GY(pair(0.3, 0.5)) - 4, it("d") + " = " + it("R") + "/2", "start"));
      out.push(tx("lab", GX(0), GY(pair(0, 1)) - 5, it("d") + " = " + it("R")));
      out.push(tx("lab", GX(1.3) + 4, GY(pair(1.3, 1.5)) - 5, it("d") + " = 3" + it("R") + "/2", "start"));
      out.push(curve("path", v.d));
      if (m.z1 > 0.12) out.push(tx("num a", GX(0), GY(0.12) + 3.5, vi ? "1 phần trăm" : "1 percent"));
      out.push(tx("num", (GX0 + GX1) / 2, H - 6, it("d") + " = " + t.num(v.d, 2) + " " + it("R")));
      return out.join("");
    },
  };
})());
