/* Q1, chapter 3, fig:bbr-planck-family. The spectral radiance per unit wavelength of a black body, b_lambda() of
   figs/Q1/_q1_03.py with the CODATA constants, in MW m^-2 sr^-1 um^-1, on the axes of
   figs/Q1/q1-03-planck-family.py: 0 to 2000 nm and 0 to 32. The four curves of the still picture (3000, 4000, 5000
   and 5772 K) and the dashed line of the peaks stay as thin lines; the curve in colour is for the reader's T, with a
   dot at its peak. The share of the radiance between 400 and 700 nm is Simpson's rule with 600 steps over the band,
   divided by sigma T^4 / pi. At the start value, 5772 K, the curve in colour lies on the top curve of the still
   picture. */
phbFigure("planck-temperature", (function () {
  var H = 6.62607015e-34, C = 299792458, KB = 1.380649e-23, BW = 2.897771955e-3;
  var SIGMA = 2 * Math.pow(Math.PI, 5) * Math.pow(KB, 4) / (15 * Math.pow(H, 3) * C * C), C2 = H * C / KB;
  var U = 1e12, STILL = [3000, 4000, 5000, 5772];
  var LM = 40, TOP = 24, SX = 0.15, SY = 6, W = LM + 300 + 16, H0 = TOP + 192, HT = H0 + 32;
  function f(x) { return Number(x).toFixed(2); }
  function px(l) { return LM + SX * l; }
  function py(b) { return H0 - SY * b; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function blam(l, t) {                     // W m^-2 sr^-1 m^-1 at the wavelength l (m)
    var x = C2 / (l * t);
    return x > 700 ? 0 : 2 * H * C * C / Math.pow(l, 5) / Math.expm1(x);
  }
  // a curve of the plot, cut where it leaves the top
  function curve(g, l0, cls) {
    var runs = [[]];
    for (var i = 0; i <= 400; i++) {
      var l = l0 + (2000 - l0) * i / 400, b = g(l);
      if (b <= 32) { runs[runs.length - 1].push(f(px(l)) + "," + f(py(b))); } else if (runs[runs.length - 1].length) {
        runs.push([]);
      }
    }
    return runs.filter(function (p) { return p.length > 1; }).map(function (p) {
      return '<polyline class="' + cls + '" points="' + p.join(" ") + '"/>';
    }).join("");
  }
  function ridge(l) { var t = BW / (l * 1e-9); return blam(l * 1e-9, t) / U; }

  return {
    view: "0 0 " + f(W) + " " + f(HT),
    model: function (v) {
      var t = v.T, lm = BW / t, n = 600, a = 400e-9, h = 300e-9 / n, s = blam(a, t) + blam(700e-9, t);
      for (var i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * blam(a + i * h, t);
      var vis = s * h / 3 / (SIGMA * Math.pow(t, 4) / Math.PI) * 100;
      return { lmax: lm * 1e9, bmax: blam(lm, t) / U, vis: vis, say: lm > 700e-9 ? "infrared" : "visible" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(HT) + '"/>'];
      var k;
      out.push('<rect class="fill-soft" x="' + f(px(400)) + '" y="' + f(py(32)) + '" width="' + f(SX * 300) +
        '" height="' + f(SY * 32) + '"/>');
      out.push(tx("num", px(715), py(32) + 12, vi ? "nhìn thấy" : "visible", "start"));
      for (k = 0; k <= 2000; k += 500) out.push(tx("num", px(k), H0 + 13, String(k)));
      for (k = 0; k <= 30; k += 10) out.push(tx("num", px(0) - 4, py(k) + 3.5, String(k), "end"));
      out.push(ln("axis", px(0), H0, px(2000), H0), ln("axis", px(0), H0, px(0), py(32)));
      out.push(tx("lab", px(2000), H0 + 28, it("λ") + " (nm)", "end"));
      out.push(tx("lab", px(0) - 30, TOP - 10, it("B") + '<tspan class="sub it" dy="3">λ</tspan>' +
        '<tspan dy="-3"> (MW m</tspan><tspan class="sup" dy="-4">−2</tspan><tspan dy="4"> sr</tspan>' +
        '<tspan class="sup" dy="-4">−1</tspan><tspan dy="4"> µm</tspan><tspan class="sup" dy="-4">−1</tspan>' +
        '<tspan dy="4">)</tspan>', "start"));
      out.push(curve(ridge, 470, "ref"));
      STILL.forEach(function (T) { out.push(curve(function (l) { return blam(l * 1e-9, T) / U; }, 50, "muted")); });
      out.push(curve(function (l) { return blam(l * 1e-9, v.T) / U; }, 50, "path"));
      if (m.lmax <= 2000 && m.bmax <= 32) {
        out.push('<circle class="dot-a" cx="' + f(px(m.lmax)) + '" cy="' + f(py(m.bmax)) + '" r="3.2"/>');
      }
      out.push(tx("lab a", W - 16, TOP - 10, it("T") + " = " + t.num(v.T, 0) + " K", "end"));
      return out.join("");
    },
  };
})());
