/* E2, chapter 7, fig:nse-johnson. The Johnson noise of a resistor R at the temperature T, in a band from 0 to B,
   as figs/E2/e2-07-johnson.py. The spectral density is 4 k_B T R and the rms value sqrt(4 k_B T R B). The trace is
   made as figs/E2/_e2_07.band_noise: 16 384 numbers of unit spread, the sum of 12 uniform numbers less 6 from the
   generator s -> (1664525 s + 1013904223) mod 2^32 started at 12345 (in 32-bit integers with Math.imul, so the numbers
   are exact), scaled to the rms value sqrt(S_V FS/2) of the full band at 48 000 samples each second, with the Fourier
   bins above B set to zero. The spectrum is found from it by Welch's method, in 32 segments of 512 samples with no
   window, as figs/E2/_e2_07.welch. Both scale with sqrt(S_V), so the shape is worked out once for each band and
   kept. The trace shows the first 5 ms. The reader sets R (by its power of ten), T (in degrees Celsius) and B; the
   start, 100 kohm, 20 degrees and 20 kHz, is the still: 40.2 nV/sqrt Hz and 5.69 uV. */
phbFigure("nse-johnson", (function () {
  var W = 400, H = 262, X0 = 58, X1 = 372;
  var KB = 1.380649e-23, FS = 48000, NJ = 16384, SEG = 512, N5 = 240;
  var YA = 64, HA = 40;                        // the trace: its centre line and its half height
  var YB0 = 214, YB1 = 132;                    // the spectrum: zero at YB0, the top of the scale at YB1
  var G = (function () {
    var s = 12345, out = [], i, j, acc;
    for (i = 0; i < NJ; i++) {
      acc = 0.0;
      for (j = 0; j < 12; j++) {
        s = (Math.imul(1664525, s) + 1013904223) >>> 0;
        acc += (s + 0.5) / 4294967296;
      }
      out.push(acc - 6.0);
    }
    return out;
  })();
  var CACHE = {};

  // an FFT of the complex numbers (re, im) in place, n a power of 2; sign -1 forward, +1 back (not divided by n)
  function fft(re, im, sign) {
    var n = re.length, i, j, k, len, ang, wr, wi, ur, ui, vr, vi2, cr, ci, t;
    for (i = 1, j = 0; i < n; i++) {
      k = n >> 1;
      while (j & k) { j ^= k; k >>= 1; }
      j |= k;
      if (i < j) { t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; }
    }
    for (len = 2; len <= n; len <<= 1) {
      ang = sign * 2 * Math.PI / len;
      wr = Math.cos(ang); wi = Math.sin(ang);
      for (i = 0; i < n; i += len) {
        cr = 1; ci = 0;
        for (k = 0; k < len / 2; k++) {
          ur = re[i + k]; ui = im[i + k];
          vr = re[i + k + len / 2] * cr - im[i + k + len / 2] * ci;
          vi2 = re[i + k + len / 2] * ci + im[i + k + len / 2] * cr;
          re[i + k] = ur + vr; im[i + k] = ui + vi2;
          re[i + k + len / 2] = ur - vr; im[i + k + len / 2] = ui - vi2;
          t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t;
        }
      }
    }
  }
  // the noise for S_V = 1 V^2/Hz in the band 0..band (Hz): its first N5 + 1 samples and its Welch spectrum
  function shape(band) {
    if (CACHE[band]) { return CACHE[band]; }
    var re = [], im = [], k, f, sc = Math.sqrt(FS / 2), x = [], seg, acc = [], spec = [];
    for (k = 0; k < NJ; k++) { re.push(G[k] * sc); im.push(0); }
    fft(re, im, -1);
    for (k = 0; k < NJ; k++) {
      f = Math.min(k, NJ - k) * FS / NJ;
      if (f > band) { re[k] = 0; im[k] = 0; }
    }
    fft(re, im, 1);
    for (k = 0; k < NJ; k++) { x.push(re[k] / NJ); }
    for (k = 0; k <= SEG / 2; k++) { acc.push(0); }
    for (seg = 0; seg < NJ / SEG; seg++) {
      var sr = x.slice(seg * SEG, (seg + 1) * SEG), si = sr.map(function () { return 0; });
      fft(sr, si, -1);
      for (k = 0; k <= SEG / 2; k++) { acc[k] += sr[k] * sr[k] + si[k] * si[k]; }
    }
    for (k = 1; k <= SEG / 2; k++) { spec.push([k * FS / SEG, acc[k] * 2 / (FS * SEG * (NJ / SEG))]); }
    CACHE[band] = { x: x.slice(0, N5 + 1), spec: spec };
    return CACHE[band];
  }
  // the first of 1, 2, 5 times a power of ten that is at least u, and the decimals it needs
  function nice(u) {
    var p = Math.pow(10, Math.floor(Math.log10(u))), m = [1, 2, 5, 10], i;
    for (i = 0; i < m.length; i++) { if (m[i] * p >= u * (1 - 1e-9)) { return m[i] * p; } }
    return 10 * p;
  }
  function dg(u) {
    var d = 0;
    while (d < 6 && Math.abs(u * Math.pow(10, d) - Math.round(u * Math.pow(10, d))) > 1e-6) { d++; }
    return d;
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // three figures that count, at least two decimals
  function sig(u) { return Math.max(2, 2 - Math.floor(Math.log10(u))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.pow(10, v.lg), tk = v.tc + 273.15, sv = 4 * KB * tk * r;
      var say = v.tc < -100 ? "cold" : (v.band <= 5 ? "narrow" : "base");
      return { R: r / 1000, e: Math.sqrt(sv) * 1e9, u: Math.sqrt(sv * v.band * 1000) * 1e6, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var sh = shape(v.band * 1000), k, pts = [], amp = m.e * 1e-3;   // amp: sqrt(S_V) in uV/sqrt Hz
      // (a) the trace in uV, on a scale of plus and minus a nice number above 3 times its rms value
      var fa = nice(3 * m.u), da = dg(fa);
      out.push(ln("axis", X0, YA, X1 + 8, YA), ln("axis", X0, YA + HA + 4, X0, YA - HA - 8));
      [-fa, 0, fa].forEach(function (u) {
        var y = YA - HA * u / fa;
        out.push(ln("tick", X0 - 4, y, X0, y), tx("num", X0 - 6, y + 3.5, t.num(u, da), "end"));
      });
      for (k = 0; k <= N5; k++) {
        var u = Math.max(-fa, Math.min(fa, sh.x[k] * amp));
        pts.push(f(X0 + (X1 - X0) * k / N5) + "," + f(YA - HA * u / fa));
      }
      out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", X0 + 4, YA - HA - 10, it("v") + " (µV), " + (vi ? "5 ms đầu" : "the first 5 ms"), "start"));
      out.push(tx("lab a", X1, YA - HA - 10, t.num(m.u, sig(m.u)) + (vi ? " µV hiệu dụng" : " µV rms"), "end"));
      // (b) the root of the spectral density in nV/sqrt Hz against f from 0 to 24 kHz
      var fb = nice(1.6 * m.e), db = dg(fb / 2);
      function XB(fr) { return X0 + (X1 - X0) * fr / 24000; }
      function YB(e) { return YB0 + (YB1 - YB0) * Math.min(e, 1.15 * fb) / fb; }
      out.push(ln("axis", X0, YB0, X1 + 8, YB0), ln("axis", X0, YB0, X0, YB1 - 14));
      [0, fb / 2, fb].forEach(function (e) {
        out.push(ln("tick", X0 - 4, YB(e), X0, YB(e)), tx("num", X0 - 6, YB(e) + 3.5, t.num(e, db), "end"));
      });
      for (k = 0; k <= 24; k += 4) {
        out.push(ln("tick", XB(1000 * k), YB0, XB(1000 * k), YB0 + 4), tx("num", XB(1000 * k), YB0 + 15, String(k)));
      }
      out.push(tx("lab", X1 + 8, YB0 + 32, it("f") + " (kHz)", "end"));
      out.push(tx("lab", X0 + 4, YB1 - 20, "√" + it("S") + '<tspan class="sub" dx="1" dy="3">V</tspan><tspan dx="3" dy="-3">(nV/√Hz)</tspan>', "start"));
      pts = [];
      sh.spec.forEach(function (p) { pts.push(f(XB(p[0])) + "," + f(YB(Math.sqrt(p[1]) * m.e))); });
      out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
      out.push(ln("alt", X0, YB(m.e), XB(Math.min(24000, 1000 * v.band)), YB(m.e)));
      out.push(tx("lab a", X1, YB1 - 4, t.num(m.e, sig(m.e)) + " nV/√Hz", "end"));
      return out.join("");
    },
  };
})());
