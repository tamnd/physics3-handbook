/* E3, chapter 13, fig:lim-prism-spread. A prism of 60 degrees in one of the 26 glasses of SCHOTT of the data set
   (data/E3/refractive-index/extract/glasses.csv), computed, not simulated. The slider g picks the glass, numbered
   from the largest Abbe number (1, N-FK51A) to the smallest (26, N-SF66); N-BK7 is number 4.
   n(lambda) is the Sellmeier formula of SCHOTT, n^2 = 1 + sum B_i L/(L - C_i), L = (lambda / um)^2
   (eq:lim-sellmeier), at the lines F 486.1327, d 587.5618 and C 656.2725 nm.
   The ray comes in at the angle of minimum deviation for d, theta_1 = asin(n_d sin(A/2)). A ray of index n leaves at
   theta_4 = asin(n sin(A - theta_2)), theta_2 = asin(sin theta_1 / n), and is turned by delta = theta_1 + theta_4 - A.
   The readouts give n_d, V_d of the catalogue, theta_1, the minimum deviation of d, delta_m = 2 theta_1 - A, and the
   spread as the text defines it, dmin(n_F) - dmin(n_C), the difference of the minimum deviations of the two lines,
   dmin(n) = 2 asin(n sin(A/2)) - A. At the one incidence of the drawing the F and C rays differ by fix = delta(n_F) -
   delta(n_C), nearly the same for most glasses (0.710 against 0.709 degrees for N-BK7), but 11.6 against 9.97 degrees
   for N-SF66.
   The drawing: the prism (side 1.6, 75 px a unit), the ray in the glass parallel to the base at the height 0.42,
   dotted lines carrying the incoming ray on and the d ray back to where they meet, and the fan from F to C filled in
   the colour of each wavelength (the colours of wl_hex of figs/E3/_e3_12.py at the middle of strips 5 nm wide,
   computed in Python), with the rays of C, d and F as thin lines. The fan is drawn gain times wider, each ray at
   delta_d + gain (delta - delta_d), with gain = the largest whole number up to 10 that keeps the fan within 30
   degrees and the F ray at most 88 degrees from the normal of the face, and 1 at least: 10 for N-BK7, 7 for N-SF11,
   1 for N-SF66. The rays stop above the plot.
   Below: the spread against V_d for the 26 glasses, V_d growing to the left, as in the still figure; the chosen glass
   is the accent dot. The sentence says grazing where the F ray leaves more than 80 degrees from the normal, crown
   where V_d >= 50 and flint elsewhere.
   At the start, N-BK7, the drawing is panel (a) of the still figure e3-13-prism-spread and the plot its panel (b). */
phbFigure("lim-prism", (function () {
  "use strict";
  var W = 400, H = 380;
  var A = 60, LF = 486.1327, LD = 587.5618, LC = 656.2725;
  // name, n_d, V_d, [B1, B2, B3], [C1, C2, C3] (C in um^2), in the order of falling V_d
  var GLASS = [
    ["N-FK51A", 1.48656, 84.47, [0.971247817, 0.216901417, 0.904651666], [0.00472301995, 0.0153575612, 168.68133]],
    ["N-PK52A", 1.497, 81.61, [1.029607, 0.1880506, 0.736488165], [0.00516800155, 0.0166658798, 138.964129]],
    ["N-FK5", 1.48749, 70.41, [0.844309338, 0.344147824, 0.910790213], [0.00475111955, 0.0149814849, 97.8600293]],
    ["N-BK7", 1.5168, 64.17, [1.03961212, 0.231792344, 1.01046945], [0.00600069867, 0.0200179144, 103.560653]],
    ["N-ZK7", 1.50847, 61.19, [1.07715032, 0.168079109, 0.851889892], [0.00676601657, 0.0230642817, 89.0498778]],
    ["N-SK16", 1.62041, 60.32, [1.34317774, 0.241144399, 0.994317969], [0.00704687339, 0.0229005, 92.7508526]],
    ["N-K5", 1.52249, 59.48, [1.08511833, 0.199562005, 0.930511663], [0.00661099503, 0.024110866, 111.982777]],
    ["N-BAK4", 1.56883, 55.98, [1.28834642, 0.132817724, 0.945395373], [0.00779980626, 0.0315631177, 105.965875]],
    ["N-LAK9", 1.691, 54.71, [1.46231905, 0.344399589, 1.15508372], [0.00724270156, 0.0243353131, 85.4686868]],
    ["N-BALF4", 1.57956, 53.87, [1.31004128, 0.142038259, 0.964929351], [0.0079659645, 0.0330672072, 109.19732]],
    ["N-LAK33B", 1.755, 52.3, [1.42288601, 0.593661336, 1.1613526], [0.00670283452, 0.021941621, 80.7407701]],
    ["N-KF9", 1.52346, 51.54, [1.19286778, 0.0893346571, 0.920819805], [0.00839154696, 0.0404010786, 112.572446]],
    ["N-SSK8", 1.61773, 49.83, [1.44857867, 0.117965926, 1.06937528], [0.00869310149, 0.0421566593, 111.300666]],
    ["N-LAF21", 1.788, 47.49, [1.87134529, 0.25078301, 1.22048639], [0.0093332228, 0.0345637762, 83.2404866]],
    ["N-BAF10", 1.67003, 47.11, [1.5851495, 0.143559385, 1.08521269], [0.00926681282, 0.0424489805, 105.613573]],
    ["N-KZFS4", 1.61336, 44.49, [1.35055424, 0.197575506, 1.09962992], [0.0087628207, 0.0371767201, 90.3866994]],
    ["N-BASF64", 1.704, 39.38, [1.65554268, 0.17131977, 1.33664448], [0.0104485644, 0.0499394756, 118.961472]],
    ["N-F2", 1.62005, 36.43, [1.39757037, 0.159201403, 1.2686543], [0.00995906143, 0.0546931752, 119.248346]],
    ["N-SF2", 1.64769, 33.82, [1.47343127, 0.163681849, 1.36920899], [0.0109019098, 0.0585683687, 127.404933]],
    ["N-SF5", 1.67271, 32.25, [1.52481889, 0.187085527, 1.42729015], [0.011254756, 0.0588995392, 129.141675]],
    ["N-LASF9", 1.85025, 32.17, [2.00029547, 0.298926886, 1.80691843], [0.0121426017, 0.0538736236, 156.530829]],
    ["N-SF10", 1.72828, 28.53, [1.62153902, 0.256287842, 1.64447552], [0.0122241457, 0.0595736775, 147.468793]],
    ["N-SF11", 1.78472, 25.68, [1.73759695, 0.313747346, 1.89878101], [0.013188707, 0.0623068142, 155.23629]],
    ["N-SF6", 1.80518, 25.36, [1.77931763, 0.338149866, 2.08734474], [0.0133714182, 0.0617533621, 174.01759]],
    ["N-SF57", 1.84666, 23.78, [1.87543831, 0.37375749, 2.30001797], [0.0141749518, 0.0640509927, 177.389795]],
    ["N-SF66", 1.92286, 20.88, [2.0245976, 0.470187196, 2.59970433], [0.0147053225, 0.0692998276, 161.817601]],
  ];
  // the edges of the strips of the fan (nm) and the colour of each strip, wl_hex at its middle
  var EDGES = [LF];
  for (var e0 = 490; e0 <= 655; e0 += 5) EDGES.push(e0);
  EDGES.push(LC);
  var COLS = ["#00F7FF", "#00FFE5", "#00FFAF", "#00FF74", "#00FF30", "#12FF00", "#2BFF00", "#40FF00", "#54FF00",
    "#67FF00", "#79FF00", "#8AFF00", "#9BFF00", "#ABFF00", "#BBFF00", "#CBFF00", "#DAFF00", "#E9FF00", "#F8FF00",
    "#FFF700", "#FFE700", "#FFD700", "#FFC600", "#FFB600", "#FFA400", "#FF9200", "#FF8000", "#FF6D00", "#FF5900",
    "#FF4400", "#FF2D00", "#FF1300", "#FF0000", "#FF0000", "#FF0000"];
  var WORDS = {
    en: { gain: function (g) { return g === 1 ? "fan drawn at its true width" : "fan drawn " + g + " times wider"; },
      plot: "spread of the prism of 60°" },
    vi: { gain: function (g) {
      return g === 1 ? "chùm tia vẽ đúng độ rộng" : "chùm tia vẽ rộng gấp " + g + " lần"; },
      plot: "độ tán của lăng kính 60°" },
  };
  // the prism, in px: apex up, side 1.6 at 75 px a unit, base on y = 150
  var U = 75, BASE = 150, LX = 40, RX = LX + 1.6 * U, AY = BASE - 0.8 * Math.sqrt(3) * U, HY = 0.42 * U;
  var APX = (LX + RX) / 2, Q = HY / (BASE - AY);
  var EIN = [LX + Q * (APX - LX), BASE - HY], EOUT = [RX + Q * (APX - RX), BASE - HY];
  var CLIP = 214;                                            // the rays stop above this line
  var PX0 = 52, PX1 = 386, VL = 92, VR = 15;                 // the plot: V_d from 92 (left) to 15 (right)
  var PB = 344, PT = 248, SMAX = 10.5;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function sym(a, k) {
    return it(a) + '<tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function rad(d) { return d * Math.PI / 180; }
  function deg(r) { return r * 180 / Math.PI; }
  function index(g, nm) {
    var L = (nm / 1000) * (nm / 1000), s = 1, i;
    for (i = 0; i < 3; i++) s += g[3][i] * L / (L - g[4][i]);
    return Math.sqrt(s);
  }
  function theta4(n, t1) {
    var t2 = deg(Math.asin(Math.sin(rad(t1)) / n));
    return deg(Math.asin(n * Math.sin(rad(A - t2))));
  }
  function dmin(n) { return 2 * deg(Math.asin(n * Math.sin(rad(A / 2)))) - A; }
  function inputs(v) { return { g: Math.max(1, Math.min(26, Math.round(Number(v.g) || 4))) }; }
  function str(x, d) { var s = x.toFixed(d); return { E: s, V: s.replace(".", ",") }; }

  function model(v0) {
    var v = inputs(v0), gl = GLASS[v.g - 1];
    var nF = index(gl, LF), nd = index(gl, LD), nC = index(gl, LC);
    var t1 = deg(Math.asin(nd * Math.sin(rad(A / 2))));
    var t4d = theta4(nd, t1), t4F = theta4(nF, t1), t4C = theta4(nC, t1);
    var dev = 2 * t1 - A, spread = dmin(nF) - dmin(nC), fix = t4F - t4C;
    var gain = Math.max(1, Math.floor(Math.min(10, 30 / fix, (88 - t4d) / (t4F - t4d))));
    var say = t4F > 80 ? "grazing" : (gl[2] >= 50 ? "crown" : "flint");
    var a = str(dev, 2), b = str(spread, spread < 1 ? 3 : 2), c = str(gl[2], 2), d = str(t4F, 1);
    return { g: v.g, name: gl[0], nd: gl[1], Vd: gl[2], n: nd, th1: t1, dev: dev, spread: spread, fix: fix,
      th4F: t4F, gain: gain, gainS: String(gain), devE: a.E, devV: a.V, sprE: b.E, sprV: b.V, vdE: c.E, vdV: c.V,
      th4E: d.E, th4V: d.V, say: say };
  }

  function draw(v0, m, t) {
    var w = WORDS[t.lang] || WORDS.en, out = [], k, gl = GLASS[m.g - 1];
    function num(x, d) { return t.num(x, d).replace("-", "\u2212"); }
    function X(vd) { return PX0 + (PX1 - PX0) * (VL - vd) / (VL - VR); }
    function Y(s) { return PB - (PB - PT) * s / SMAX; }
    var dd = m.dev, half = dd / 2;
    // a ray of index n leaves along the angle phi (degrees, counterclockwise from +x) on the page
    function phi(n) { return half - (dd + m.gain * (m.th1 + theta4(n, m.th1) - A - dd)); }
    function end(n) {
      var p = rad(phi(n)), cx = Math.cos(p), sy = -Math.sin(p), L = 230;
      if (sy > 0) L = Math.min(L, (CLIP - EOUT[1]) / sy);
      return [EOUT[0] + L * cx, EOUT[1] + L * sy];
    }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    out.push(tx("num", 10, 16, m.name + ",  " + sym("n", "d") + " = " + num(m.nd, 5) + ",  " + w.gain(m.gain)));
    // the fan
    for (k = 0; k < COLS.length; k++) {
      var p1 = end(index(gl, EDGES[k])), p2 = end(index(gl, EDGES[k + 1]));
      out.push('<polygon style="fill:' + COLS[k] + ';stroke:none" points="' + f(EOUT[0]) + "," + f(EOUT[1]) + " " +
        f(p1[0]) + "," + f(p1[1]) + " " + f(p2[0]) + "," + f(p2[1]) + '"/>');
    }
    // the prism, the rays in and through it, the dotted lines
    out.push('<polygon class="fill-grid" points="' + f(LX) + "," + f(BASE) + " " + f(RX) + "," + f(BASE) + " " +
      f(APX) + "," + f(AY) + '"/>');
    out.push('<polygon class="line" style="fill:none" points="' + f(LX) + "," + f(BASE) + " " + f(RX) + "," +
      f(BASE) + " " + f(APX) + "," + f(AY) + '"/>');
    var cx = Math.cos(rad(half)), sy = -Math.sin(rad(half)), L0 = Math.min(70, (EIN[0] - 4) / cx);
    out.push(ln("line", EIN[0] - L0 * cx, EIN[1] - L0 * sy, EIN[0], EIN[1]));
    out.push(ln("line", EIN[0], EIN[1], EOUT[0], EOUT[1], ' style="stroke-width:1"'));
    var t0 = (APX - EIN[0]) / cx, vx = APX, vy = EIN[1] + t0 * sy, L1 = Math.min(150, (vy - 34) / -sy);
    out.push(ln("ref", vx, vy, vx + L1 * cx, vy + L1 * sy, ' style="stroke-dasharray:1.5 2.5"'));
    out.push(ln("ref", vx, vy, EOUT[0], EOUT[1], ' style="stroke-dasharray:1.5 2.5"'));
    var lines = [["C", index(gl, LC)], ["d", index(gl, LD)], ["F", index(gl, LF)]];
    for (k = 0; k < 3; k++) {
      var q = end(lines[k][1]), ux = q[0] - EOUT[0], uy = q[1] - EOUT[1], r = Math.sqrt(ux * ux + uy * uy);
      ux /= r; uy /= r;
      out.push(ln("line", EOUT[0], EOUT[1], q[0], q[1], ' style="stroke-width:.8"'));
      var side = 8 * (1 - k);                                 // C on the side of less deviation, F on the other
      out.push(tx("num", q[0] + 9 * ux + side * uy, q[1] + 9 * uy - side * ux + 4, lines[k][0], "middle"));
    }
    // the plot of the spread against V_d
    out.push(tx("num", 10, PT - 12, w.plot + ":  " + sym("δ", "F") + " \u2212 " + sym("δ", "C") + " (°)"));
    for (k = 0; k <= 10; k += 2) {
      out.push(tx("num", PX0 - 6, Y(k) + 3.5, num(k, 0), "end"));
      if (k > 0) out.push(ln("grid", PX0, Y(k), PX1, Y(k)));
    }
    out.push(ln("axis", PX0, PB, PX1, PB), ln("axis", PX0, PB, PX0, PT - 4));
    [90, 70, 50, 30].forEach(function (vd) {
      out.push(ln("tick", X(vd), PB, X(vd), PB + 3), tx("num", X(vd), PB + 13, num(vd, 0), "middle"));
    });
    out.push(tx("num", PX1 - 4, PB + 13, sym("V", "d"), "end"));
    for (k = 0; k < GLASS.length; k++) {
      var s = dmin(index(GLASS[k], LF)) - dmin(index(GLASS[k], LC));
      if (k !== m.g - 1) out.push('<circle class="dot" cx="' + f(X(GLASS[k][2])) + '" cy="' + f(Y(s)) + '" r="2.2"/>');
    }
    out.push('<circle class="dot-a" cx="' + f(X(m.Vd)) + '" cy="' + f(Y(m.spread)) + '" r="3.6"/>');
    return out.join("");
  }

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
