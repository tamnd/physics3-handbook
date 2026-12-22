/* A1, chapter 4, fig:tel-magnitude-ratio. Two stars and the scale of magnitudes. The reader sets the fluxes F_V,1 and
   F_V,2 of two stars in the band V at the Earth, on log sliders: each input is log10 of the flux in W/m^2, from 1e-12
   to 1e-6 W/m^2. The top panel puts the two fluxes and their sum on one log axis of flux, with the magnitude scale
   of the band V under it, m_V = -2.5 log10(F_V/F_V,0) with F_V,0 = 3.24e-9 W/m^2 (eq:tel-zero-point). The model
   gives the magnitude of each star, the difference m_V,1 - m_V,2 = -2.5 log10(F_V,1/F_V,2)
   (eq:tel-magnitude-difference), the ratio of the brighter flux to the fainter, 10^(0.4 |m_V,1 - m_V,2|)
   (eq:tel-flux-ratio), the magnitude of the light of the two together, -2.5 log10(10^(-0.4 m_V,1) + 10^(-0.4 m_V,2))
   (eq:tel-sum), how much brighter the pair is than the brighter star, and the share of light that the fainter star
   adds. The graph below is figs/A1/a1-04-magnitude-ratio.py: the ratio of the fluxes against the difference of the
   magnitudes, on a log scale, with the marks of the still at 1, 2.5, 5, 7.5 and 10 magnitudes and the point of Sirius
   and Polaris (ex:tel-sirius-polaris). As in the still, star 1 of the graph is the fainter star, so the graph runs
   from 0 to 10.5 magnitudes; when the reader makes star 1 the brighter, the axis titles swap 1 and 2. The current
   point has lines to both axes; past 10.5 magnitudes (up to 15 on the sliders) an arrow at the corner of the graph
   marks it. At the start values, star 1 is Polaris (5.035e-10 W/m^2, V = 2.02) and star 2 is Sirius (1.239e-8 W/m^2,
   V = -1.46), the nearest values of the sliders to the fluxes of the example; the current point sits on the mark of
   Sirius and Polaris at 3.48 magnitudes and a ratio of 24.6, and the graph is the still picture. */
phbFigure("tel-magnitudes", (function () {
  var W = 600, H = 460;
  var F0 = 3.24e-9, L0 = Math.log10(F0);           // W/m^2, the flux of a star of V = 0 (eq:tel-zero-point)
  var LMIN = -12, LMAX = -6;                        // the ends of the sliders, log10 of the flux in W/m^2
  // the flux panel: the log axis of flux from LMIN to LMAX, three rows above it
  var FL = 104, FR = 548, ROWS = [22, 42, 62], AXF = 82, AXM = 110;
  // the graph of the still: the difference 0 to 10.5 magnitudes, the ratio 1 to 10^4.2
  var GL = 70, GR = 510, GT = 170, GB = 430, DMAX = 10.5, YMAX = 4.2;
  var MARKS = [1, 2.5, 5, 7.5, 10];
  var SP = 2.02 - (-1.46);                          // Sirius against Polaris, 3.48 magnitudes (ex:tel-sirius-polaris)
  var SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻" };

  function f(x) { return Number(x).toFixed(2); }
  function XF(lg) { return FL + (FR - FL) * (lg - LMIN) / (LMAX - LMIN); }
  function XG(dm) { return GL + (GR - GL) * dm / DMAX; }
  function YG(lr) { return GB - (GB - GT) * lr / YMAX; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // a symbol with the index "band,i", as m_{X,1}; the text after it goes back up with up()
  function sym(s, band, i) { return it(s) + '<tspan class="sub" dy="3">' + it(band) + "," + i + "</tspan>"; }
  function up(s) { return '<tspan dy="-3">' + s + "</tspan>"; }
  function pow10(k) { return "10" + '<tspan class="sup" dy="-4">' + (k < 0 ? "−" + (-k) : k) + "</tspan>"; }
  // a flux in W/m^2 as a × 10^e with three figures: for the drawing (svg) or for the words of the readout
  function sci(F, comma, svg) {
    var e = Math.floor(Math.log10(F)), a = (F / Math.pow(10, e)).toFixed(2);
    if (a === "10.00") { a = "1.00"; e += 1; }
    if (comma) a = a.replace(".", ",");
    if (svg) return a + " × " + pow10(e);
    return a + " × 10" + String(e).split("").map(function (c) { return SUP[c]; }).join("");
  }
  function mag(lg) { return -2.5 * (lg - L0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F1 = Math.pow(10, v.lg1), F2 = Math.pow(10, v.lg2);
      var m1 = mag(v.lg1), m2 = mag(v.lg2), dm = -2.5 * (v.lg1 - v.lg2);
      var mp = -2.5 * Math.log10(Math.pow(10, -0.4 * m1) + Math.pow(10, -0.4 * m2));
      var hi = Math.max(F1, F2), lo = Math.min(F1, F2);
      return {
        m1: m1, m2: m2, dm: dm, adm: Math.abs(dm), R: Math.pow(10, 0.4 * Math.abs(dm)), mp: mp,
        gain: Math.min(m1, m2) - mp, pct: 100 * lo / hi,
        F1_en: sci(F1, false), F1_vi: sci(F1, true), F2_en: sci(F2, false), F2_vi: sci(F2, true),
        say: v.lg1 === v.lg2 ? "equal" : dm < 0 ? "one" : "two",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var F1 = Math.pow(10, v.lg1), F2 = Math.pow(10, v.lg2), lgp = Math.log10(F1 + F2);

      // the flux panel: a row for each star and one for the pair, each with a dot at its flux and its magnitude
      var rows = [[v.lg1, m.m1, vi ? "sao 1" : "star 1", "dot"], [v.lg2, m.m2, vi ? "sao 2" : "star 2", "dot"],
        [lgp, m.mp, vi ? "cặp sao" : "pair", "dot-a"]];
      // the label m_V = ... goes right of its dot, or left of it near the right end, with its width from its letters
      rows.forEach(function (r, i) {
        var y = ROWS[i], x = XF(r[0]), num = t.num(r[1], 2), w = 30 + 6.4 * num.length, right = x + 8 + w < W - 4;
        out.push(ln("grid", FL, y, FR, y), tx("lab", FL - 8, y + 4, r[2], "end"), circ(r[3], x, y, 4));
        out.push(tx("lab" + (i === 2 ? " a" : ""), right ? x + 8 : x - 11 - w, y + 4,
          it("m") + '<tspan class="sub it" dy="3">V</tspan>' + up(" = " + num), "start"));
      });
      // the log axis of flux, with a tick at each power of ten and the minor ticks between them
      out.push(ln("axis", FL, AXF, FR, AXF));
      for (k = LMIN; k <= LMAX; k++) {
        out.push(ln("tick", XF(k), AXF, XF(k), AXF + 4), tx("num", XF(k), AXF + 16, pow10(k)));
        if (k < LMAX) for (var j = 2; j <= 9; j++) out.push(ln("tick", XF(k + Math.log10(j)), AXF, XF(k + Math.log10(j)), AXF + 2));
      }
      out.push(tx("lab", 12, AXF + 16, it("F") + '<tspan class="sub it" dy="3">V</tspan>' + up(" (W/m²)"), "start"));
      // the magnitude scale of the band V under it, running the other way (eq:tel-zero-point)
      out.push(ln("axis", FL, AXM, FR, AXM));
      for (k = -6; k <= 8; k += 1) {
        var xm = XF(L0 - 0.4 * k);
        out.push(ln("tick", xm, AXM, xm, AXM + (k % 2 === 0 ? 4 : 2)));
        if (k % 2 === 0) out.push(tx("num", xm, AXM + 15, t.num(k, 0)));
      }
      out.push(tx("lab", 12, AXM + 15, it("m") + '<tspan class="sub it" dy="3">V</tspan>', "start"));

      // the graph of the still: the grid, the axes, the ticks and the titles
      var s1 = m.dm >= 0 ? 1 : 2, s2 = 3 - s1;    // star 1 of the graph is the fainter star
      for (k = 1; k <= 10; k++) out.push(ln("grid", XG(k), GT, XG(k), GB));
      for (k = 1; k <= 4; k++) out.push(ln("grid", GL, YG(k), GR, YG(k)));
      out.push(ln("axis", GL, GB, GR + 12, GB), ln("axis", GL, GB, GL, GT - 12));
      for (k = 0; k <= 10; k++) out.push(ln("tick", XG(k), GB, XG(k), GB + 4), tx("num", XG(k), GB + 15, String(k)));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", GL - 4, YG(k), GL, YG(k)),
          tx("num", GL - 7, YG(k) + 3.5, k === 4 ? pow10(4) : String(Math.pow(10, k)), "end"));
        if (k < 4) for (j = 2; j <= 9; j++) out.push(ln("tick", GL - 2, YG(k + Math.log10(j)), GL, YG(k + Math.log10(j))));
      }
      out.push(tx("lab", GR + 16, GB + 4, sym("m", "X", s1) + up(" − ") + sym("m", "X", s2), "start"));
      out.push(tx("lab", GL + 8, GT - 6, sym("F", "X", s2) + up("/") + sym("F", "X", s1), "start"));
      // the line of eq:tel-flux-ratio and the marks of the still
      out.push(ln("path", XG(0), YG(0), XG(DMAX), YG(0.4 * DMAX)));
      MARKS.forEach(function (d) {
        var x = XG(d), y = YG(0.4 * d);
        out.push(circ("dot", x, y, 3));
        out.push(tx("lab", x - 4, y - 7, d === 1 ? t.num(Math.pow(10, 0.4), 3) : d === 10 ? pow10(4) :
          t.num(Math.pow(10, 0.4 * d), 0), "end"));
      });
      // the mark of Sirius and Polaris
      var xs = XG(SP), ys = YG(0.4 * SP);
      out.push(circ("dot", xs, ys, 3), tx("lab", xs + 8, ys + 18, vi ? "Sirius và Polaris" : "Sirius and Polaris", "start"));
      // the current point, with lines to both axes; past the end of the graph an arrow at its corner
      if (m.adm <= DMAX) {
        var xc = XG(m.adm), yc = YG(0.4 * m.adm);
        out.push(ln("ref", GL, yc, xc, yc), ln("ref", xc, GB, xc, yc), circ("dot-a", xc, yc, 4.2));
      } else {
        // the direction of the line on the page, (dx, dy), and the normal to it, (px, py)
        var ax = XG(DMAX), ay = YG(YMAX), n = Math.hypot(GR - GL, 0.4 * DMAX / YMAX * (GB - GT));
        var dx = (GR - GL) / n, dy = -0.4 * DMAX / YMAX * (GB - GT) / n, px = -dy, py = dx;
        out.push('<polygon class="fill-a" points="' + f(ax + 6 * dx) + "," + f(ay + 6 * dy) + " " +
          f(ax - 6 * dx + 5 * px) + "," + f(ay - 6 * dy + 5 * py) + " " + f(ax - 6 * dx - 5 * px) + "," +
          f(ay - 6 * dy - 5 * py) + '"/>');
        out.push(tx("lab a", ax - 14, GT - 6, (vi ? "ngoài đồ thị, " : "off the graph, ") + t.num(m.adm, 2), "end"));
      }
      return out.join("");
    },
  };
})());
