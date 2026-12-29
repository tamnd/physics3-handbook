/* E2, chapter 7, fig:nse-welch. The spectral density of a white noise of 4 k_B T R for 10 kohm at 20 degrees,
   1.62e-16 V^2/Hz, found by Welch's method as figs/E2/_e2_07.welch: the record is cut into M segments of n samples
   at 48 000 samples each second, each segment gives the squared sizes of its fast Fourier transform, with no window,
   and the bins are the mean over the segments, 2 |X_k|^2 / (48 000 n M). The noise is the same on every run: each
   sample is the sum of 12 uniform numbers less 6, from the generator s -> (1664525 s + 1013904223) mod 2^32 started at
   12345, as figs/E2/_e2_07.lcg_gauss (in 32-bit integers with Math.imul, so the numbers are exact), times the rms value
   sqrt(S_V 24 000) of the full band. The reader sets M and n (as a power of two). The readout gives the width of the
   bins, the length of the record and the scatter 1/sqrt(M) that the mean should have; the drawing writes the scatter
   that the bins of this record have. The start, 20 segments of 512 samples, scatters by about 22 %. */
phbFigure("nse-averaging", (function () {
  var W = 400, H = 262, X0 = 52, X1 = 372, YB0 = 212, YB1 = 58;
  var KB = 1.380649e-23, FS = 48000, S0 = 4 * KB * 293.15 * 1e4;
  var G = [], SEED = 12345, CACHE = {};

  // the first `count` samples of the noise, made as far as they are needed and kept
  function noise(count) {
    var j, acc, sc = Math.sqrt(S0 * FS / 2);
    while (G.length < count) {
      acc = 0.0;
      for (j = 0; j < 12; j++) {
        SEED = (Math.imul(1664525, SEED) + 1013904223) >>> 0;
        acc += (SEED + 0.5) / 4294967296;
      }
      G.push((acc - 6.0) * sc);
    }
    return G;
  }
  // an FFT of the complex numbers (re, im) in place, n a power of 2, forward
  function fft(re, im) {
    var n = re.length, i, j, k, len, ang, wr, wi, ur, ui, vr, vi2, cr, ci, t, h;
    for (i = 1, j = 0; i < n; i++) {
      k = n >> 1;
      while (j & k) { j ^= k; k >>= 1; }
      j |= k;
      if (i < j) { t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; }
    }
    for (len = 2; len <= n; len <<= 1) {
      ang = -2 * Math.PI / len; wr = Math.cos(ang); wi = Math.sin(ang); h = len / 2;
      for (i = 0; i < n; i += len) {
        cr = 1; ci = 0;
        for (k = 0; k < h; k++) {
          ur = re[i + k]; ui = im[i + k];
          vr = re[i + k + h] * cr - im[i + k + h] * ci;
          vi2 = re[i + k + h] * ci + im[i + k + h] * cr;
          re[i + k] = ur + vr; im[i + k] = ui + vi2;
          re[i + k + h] = ur - vr; im[i + k + h] = ui - vi2;
          t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t;
        }
      }
    }
  }
  // the squared sizes of each segment of n samples, kept per n: CACHE[n][m][k] for k = 1 .. n/2
  function powers(n, m) {
    var x = noise(m * n), list = CACHE[n] || (CACHE[n] = []), re, im, k, p;
    while (list.length < m) {
      re = x.slice(list.length * n, (list.length + 1) * n);
      im = re.map(function () { return 0; });
      fft(re, im);
      p = [];
      for (k = 1; k <= n / 2; k++) { p.push(re[k] * re[k] + im[k] * im[k]); }
      list.push(p);
    }
    return list;
  }
  function estimate(n, m) {
    var list = powers(n, m), out = [], k, j, acc;
    for (k = 0; k < n / 2; k++) {
      acc = 0;
      for (j = 0; j < m; j++) { acc += list[j][k]; }
      out.push(2 * acc / (FS * n * m));
    }
    return out;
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.pow(2, v.p), m = v.m;
      var say = m === 1 ? "one" : (m < 50 ? "some" : "many");
      return { bin: FS / n, rec: m * n / FS, sc: 100 / Math.sqrt(m), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var n = Math.pow(2, v.p), est = estimate(n, v.m), k, pts = [], s1 = 0, s2 = 0, u, top;
      for (k = 0; k < est.length; k++) { u = est[k] / S0; s1 += u; s2 += u * u; }
      var mean = s1 / est.length, scat = 100 * Math.sqrt(Math.max(0, s2 / est.length - mean * mean));
      top = v.m < 5 ? 8 : (v.m < 50 ? 4 : 3);
      function XB(fr) { return X0 + (X1 - X0) * fr / 24000; }
      function YB(s) { return YB0 + (YB1 - YB0) * Math.min(s, 1.04 * top) / top; }
      out.push(ln("axis", X0, YB0, X1 + 8, YB0), ln("axis", X0, YB0, X0, YB1 - 12));
      for (k = 0; k <= top; k++) {
        if (top === 8 && k % 2) { continue; }
        out.push(ln("tick", X0 - 4, YB(k), X0, YB(k)), tx("num", X0 - 6, YB(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 24; k += 4) {
        out.push(ln("tick", XB(1000 * k), YB0, XB(1000 * k), YB0 + 4), tx("num", XB(1000 * k), YB0 + 15, String(k)));
      }
      out.push(tx("lab", X1 + 8, YB0 + 32, it("f") + " (kHz)", "end"));
      out.push(tx("lab", X0 + 4, YB1 - 16, it("S") + '<tspan class="sub" dx="1" dy="3">V</tspan>' +
        '<tspan dx="3" dy="-3">(10</tspan><tspan class="sub" dy="-5">−16</tspan><tspan dx="2" dy="5">V²/Hz)</tspan>', "start"));
      for (k = 0; k < est.length; k++) { pts.push(f(XB((k + 1) * FS / n)) + "," + f(YB(est[k] / 1e-16))); }
      out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
      out.push(ln("alt", X0, YB(S0 / 1e-16), X1, YB(S0 / 1e-16)));
      var seg = v.m === 1 ? (vi ? "1 đoạn" : "1 segment") : t.num(v.m, 0) + (vi ? " đoạn" : " segments");
      out.push(tx("lab", X1, YB1 - 36, seg + (vi ? " × " : " of ") + t.num(n, 0) + (vi ? " mẫu" : " samples"), "end"));
      out.push(tx("lab a", X1, YB1 - 20, (vi ? "độ tản mát " : "scatter ") + t.num(scat, 0) + " %", "end"));
      return out.join("");
    },
  };
})());
