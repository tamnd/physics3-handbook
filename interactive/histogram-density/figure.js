/* F2, chapter 4, fig:dis-bin-widths. From a histogram to a probability density, with simulated readings, not
   measured ones: the z axis of a phone accelerometer lying at rest. Each reading is mu + sigma z with mu = 9.806 m/s^2
   and sigma = 1.3 mg = 1.3e-3 x 9.80665 m/s^2 = 0.012749 m/s^2, the RMS noise of the BMI160 at 100 Hz (Table 13 of its
   data sheet, data/F2/accelerometer-specs), and z standard normal from one seeded generator (mulberry32, seed
   20261222, Box-Muller using both the cosine and the sine). The 10 000 readings are made once, the same on every page,
   and are not rounded to the step of the sensor; N readings are the first N of them, so more readings add to the same
   ones. The reader sets N = 10^k (k from 1 to 4 in steps of 1/2: 10, 32, 100, 316, 1000, 3162 and 10 000) and the bin
   width w, called Delta in the text and in the drawing. The bins are [mu + (j - 1/2) w, mu + (j + 1/2) w), so one
   bin is centred on mu. Each bar has the height count/(N w), in 1/(m/s^2), so its area is the fraction of the readings
   in the bin and the bars add up to 1 whatever N and w. Over the bars is the normal density with the same mu and
   sigma, whose peak is 1/(sigma sqrt(2 pi)) = 31.29 per m/s^2. The vertical scale grows when a bar is taller than 1.1
   times that peak. The readout gives N, the mean and the standard deviation s (divisor N - 1) of the N readings, and
   the height of the tallest bar. The words say when the bins are as wide as sigma or wider (w >= 0.013 m/s^2), which
   flattens the peak, and when the central bin expects fewer than 25 readings (N w 31.29 < 25), so that the heights
   scatter. The still picture is figs/F2/f2-04-bin-widths.py. */
phbFigure("histogram-density", (function () {
  var W = 360, H = 262, MU = 9.806, SIG = 1.3e-3 * 9.80665, NMAX = 10000;
  var LO = MU - 0.06, HI = MU + 0.06;
  var XL = 44, XR = 344, YB = 220, TB = 44;
  var PEAK = 1 / (SIG * Math.sqrt(2 * Math.PI));
  function f(x) { return Number(x).toFixed(2); }
  function X(q) { return XL + (q - LO) / (HI - LO) * (XR - XL); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the 10 000 simulated readings, made once
  var Q = new Float64Array(NMAX);
  (function () {
    var seed = 20261222 >>> 0, i;
    function rnd() {
      seed = (seed + 0x6D2B79F5) >>> 0;
      var r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    }
    for (i = 0; i < NMAX; i += 2) {
      var rad = Math.sqrt(-2 * Math.log(1 - rnd())), ang = 2 * Math.PI * rnd();
      Q[i] = MU + SIG * rad * Math.cos(ang);
      Q[i + 1] = MU + SIG * rad * Math.sin(ang);
    }
  })();
  // a step of the vertical scale with at most five steps up to top
  function step(top) {
    var S = [5, 10, 20, 50, 100, 200, 500, 1000], k;
    for (k = 0; k < S.length; k += 1) if (top / S[k] <= 5) return S[k];
    return 2000;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.max(1, Math.min(4, Math.round(v.k * 2) / 2)), N = Math.round(Math.pow(10, k));
      var w = Math.max(0.001, Math.min(0.025, Math.round(v.w * 1000) / 1000));
      var J = Math.ceil((HI - MU) / w + 0.5), counts = {}, sum = 0, ss = 0, i, j, top = 0;
      for (i = 0; i < N; i += 1) {
        j = Math.floor((Q[i] - MU) / w + 0.5);
        counts[j] = (counts[j] || 0) + 1;
        sum += Q[i];
      }
      var mean = sum / N;
      for (i = 0; i < N; i += 1) ss += (Q[i] - mean) * (Q[i] - mean);
      var bars = [];
      for (j = -J; j <= J; j += 1) {
        if (counts[j]) {
          bars.push([MU + (j - 0.5) * w, counts[j] / (N * w)]);
          top = Math.max(top, counts[j] / (N * w));
        }
      }
      // the words: bins as wide as sigma or wider; else few readings in the central bin (under 25 expected)
      var say = w >= 0.013 ? "wide" : N * w * PEAK < 25 ? "ragged" : "hist";
      return { k: k, N: N, w: w, mean: mean, s: Math.sqrt(ss / (N - 1)), top: top, peak: PEAK, bars: bars,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, ymax = Math.max(1.1 * PEAK, m.top), dy = step(ymax);
      ymax = Math.ceil(ymax / dy) * dy;
      function Y(p) { return YB - p / ymax * (YB - TB); }
      // the bars, cut at the ends of the axis
      out.push('<defs><clipPath id="histogram-density-clip"><rect x="' + XL + '" y="0" width="' + (XR - XL) +
        '" height="' + H + '"/></clipPath></defs>');
      out.push('<g clip-path="url(#histogram-density-clip)">');
      for (k = 0; k < m.bars.length; k += 1) {
        var b = m.bars[k];
        out.push('<rect class="soft" x="' + f(X(b[0])) + '" y="' + f(Y(b[1])) + '" width="' +
          f(X(b[0] + m.w) - X(b[0])) + '" height="' + f(YB - Y(b[1])) + '"/>');
      }
      // the normal density of the simulation
      var pts = [];
      for (k = 0; k <= 300; k += 1) {
        var q = LO + k * (HI - LO) / 300, z = (q - MU) / SIG;
        pts.push(f(X(q)) + "," + f(Y(PEAK * Math.exp(-z * z / 2))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push("</g>");
      // the axes
      out.push(ln("axis", XL - 4, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 8));
      for (k = 0; k <= 5; k += 1) {
        var qt = 9.76 + 0.02 * k;
        out.push(ln("tick", X(qt), YB, X(qt), YB + 4), tx("num", X(qt), YB + 15, t.num(qt, 2)));
      }
      for (k = 0; k * dy <= ymax + 1e-9; k += 1) {
        out.push(ln("tick", XL - 4, Y(k * dy), XL, Y(k * dy)));
        out.push(tx("num", XL - 6, Y(k * dy) + 3.5, String(k * dy), "end"));
      }
      out.push(tx("num", XR + 4, YB + 30, vi ? "số đọc (m/s²)" : "reading (m/s²)", "end"));
      out.push(tx("lab", 8, 16, (vi ? "Mật độ xác suất, 1/(m/s²): " : "Probability density, 1/(m/s²): ") +
        it("N") + " = " + (m.N === 10000 ? "10 000" : m.N) + (vi ? " số đọc mô phỏng" : " simulated readings"), "start"));
      out.push(tx("num", 8, 32, (vi ? "chiều cao cột = số đếm/(" : "bar height = count/(") + it("N") + "Δ), Δ = " +
        t.num(m.w, 3) + " m/s²", "start"));
      // the name of the curve, on its right flank
      var zl = 1.5, ql = MU + zl * SIG;
      out.push(tx("lab", X(ql) + 6, Y(PEAK * Math.exp(-zl * zl / 2)) - 4,
        vi ? "phân bố chuẩn" : "normal density", "start"));
      return out.join("");
    },
  };
})());
