/* Q1, chapter 1, fig:cri-firas. The 43 points of the COBE FIRAS monopole spectrum (data/Q1/cobe-firas, Fixsen and
   others 1996, Table 4: wavenumber in 1/cm and radiance in MJy/sr), on the axes of figs/Q1/q1-01-firas.py: 0 to
   650 GHz and 0 to 800 MJy/sr. The curve in colour is the Rayleigh-Jeans law B = 2 nu^2 k_B T / c^2 at the
   temperature that the reader sets; the thin curve is the law at 2.725 K, the curve of the still picture. The
   readout gives the law over the measured value at the first point (2.27/cm), at the peak (5.45/cm) and at
   9.98/cm, the three numbers of ex:cri-firas-low, and the number of points that lie above the curve. */
phbFigure("rayleigh-jeans", (function () {
  var C = 299792458.0, K_B = 1.380649e-23, MJY = 1e-20, T0 = 2.725;
  var RAW = [
    [2.27, 200.723], [2.72, 249.508], [3.18, 293.024], [3.63, 327.770], [4.08, 354.081], [4.54, 372.079],
    [4.99, 381.493], [5.45, 383.478], [5.90, 378.901], [6.35, 368.833], [6.81, 354.063], [7.26, 336.278],
    [7.71, 316.076], [8.17, 293.924], [8.62, 271.432], [9.08, 248.239], [9.53, 225.940], [9.98, 204.327],
    [10.44, 183.262], [10.89, 163.830], [11.34, 145.750], [11.80, 128.835], [12.25, 113.568], [12.71, 99.451],
    [13.16, 87.036], [13.61, 75.876], [14.07, 65.766], [14.52, 57.008], [14.97, 49.223], [15.43, 42.267],
    [15.88, 36.352], [16.34, 31.062], [16.79, 26.580], [17.24, 22.644], [17.70, 19.255], [18.15, 16.391],
    [18.61, 13.811], [19.06, 11.716], [19.51, 9.921], [19.97, 8.364], [20.42, 7.087], [20.87, 5.801],
    [21.33, 4.523]];
  var PTS = RAW.map(function (r) { return [r[0] * 100 * C / 1e9, r[1]]; });   // GHz, MJy/sr
  var LM = 50, TOP = 24, SX = 300 / 650, SY = 192 / 800, W = LM + 300 + 20, H0 = TOP + 192, HT = H0 + 32;
  function rj(g, t) { return 2 * Math.pow(g * 1e9, 2) * K_B * t / (C * C) / MJY; }
  function f(x) { return Number(x).toFixed(2); }
  function px(g) { return LM + SX * g; }
  function py(b) { return H0 - SY * b; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function curve(t, cls) {                  // the law from 0 to where it leaves the top or the right of the plot
    var top = Math.min(650, Math.sqrt(800 * MJY * C * C / (2 * K_B * t)) / 1e9), p = [];
    for (var i = 0; i <= 120; i++) { var g = top * i / 120; p.push(f(px(g)) + "," + f(py(rj(g, t)))); }
    return '<polyline class="' + cls + '" points="' + p.join(" ") + '"/>';
  }
  function ratio(i, t) { return rj(PTS[i][0], t) / PTS[i][1]; }

  return {
    view: "0 0 " + f(W) + " " + f(HT),
    model: function (v) {
      var above = PTS.filter(function (p) { return p[1] > rj(p[0], v.T); }).length;
      return { r1: ratio(0, v.T), rp: ratio(7, v.T), r3: ratio(17, v.T), above: above,
        say: above === 0 ? "over" : "across" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(HT) + '"/>'], k;
      for (k = 0; k <= 600; k += 100) {
        out.push(ln("tick", px(k), H0, px(k), H0 + 3), tx("num", px(k), H0 + 13, String(k)));
      }
      for (k = 0; k <= 800; k += 200) {
        out.push(ln("tick", px(0) - 3, py(k), px(0), py(k)), tx("num", px(0) - 5, py(k) + 3.5, String(k), "end"));
      }
      out.push(ln("axis", px(0), H0, px(650), H0), ln("axis", px(0), H0, px(0), py(800)));
      out.push(tx("lab", px(650), H0 + 28, it("ν") + " (GHz)", "end"));
      out.push(tx("lab", px(0) - 40, TOP - 10, it("B") + '<tspan class="sub it" dy="3">ν</tspan>' +
        '<tspan dy="-3"> (MJy/sr)</tspan>', "start"));
      if (Math.abs(v.T - T0) > 1e-9) out.push(curve(T0, "muted"));
      out.push(curve(v.T, "path"));
      PTS.forEach(function (p) {
        out.push('<circle class="dot" cx="' + f(px(p[0])) + '" cy="' + f(py(p[1])) + '" r="2"/>');
      });
      out.push(tx("lab", px(330), py(300) + 4, "FIRAS", "start"));
      out.push(tx("lab a", W - 20, TOP - 10, "Rayleigh-Jeans, " + it("T") + " = " + t.num(v.T, 3) + " K", "end"));
      return out.join("");
    },
  };
})());
