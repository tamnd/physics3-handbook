/* M2, chapter 9, fig:fou-leakage. N = 1024 samples x_n = cos(2 pi f n dt + 0.3), dt = 1/1024 s, as the program of
   sim:fou-fourier makes them. The amplitude in the bin k is 2 |sum_n w_n x_n e^{-2 pi i k n/N}| / sum_n w_n, with
   w_n = 1 (no window) or w_n = sin^2(pi n/N) (Hann, @eq:fou-hann). The bins from 79 to 121 Hz in decibels,
   20 log10(max(a, 1e-5)), as in the still picture figs/M2/m2-09-leakage.py: no window (ink, hollow dots) and Hann
   (accent). The dashed line marks the tone. The names of the two spectra stand at their right ends in the margin, at
   least 12 px apart. */
phbFigure("fou-window", (function () {
  var N = 1024, K0 = 79, K1 = 121, W = 340, H = 214;
  var X0 = 36, XB = 5.2, Y0 = 18, YD = 1.5;           // px per bin; the top of the frame (5 dB) and px per dB
  var C = [], S = [], HW = [], SH = 0, n;
  for (n = 0; n < N; n++) {
    C.push(Math.cos(2 * Math.PI * n / N));
    S.push(Math.sin(2 * Math.PI * n / N));
    var s = Math.sin(Math.PI * n / N);
    HW.push(s * s);
    SH += s * s;
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function IT(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(k) { return X0 + XB * (k - K0); }
  function Y(db) { return Y0 + YD * (5 - db); }
  function dB(a) { return 20 * Math.log10(Math.max(a, 1e-5)); }
  // the amplitudes of the bins K0..K1 with no window and with the Hann window
  function spectra(fr) {
    var dt = 1 / N, x = [], r = [], h = [], k;
    for (n = 0; n < N; n++) x.push(Math.cos(2 * Math.PI * fr * n * dt + 0.3));
    for (k = K0; k <= K1; k++) {
      var rr = 0, ri = 0, hr = 0, hi = 0;
      for (n = 0; n < N; n++) {
        var j = (k * n) % N, c = x[n] * C[j], s = -x[n] * S[j];
        rr += c; ri += s; hr += HW[n] * c; hi += HW[n] * s;
      }
      r.push(2 * Math.hypot(rr, ri) / N);
      h.push(2 * Math.hypot(hr, hi) / SH);
    }
    return { r: r, h: h };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sp = spectra(v.f), on = Math.abs(v.f - Math.round(v.f)) < 1e-9;
      return { pr: Math.max.apply(null, sp.r), ph: Math.max.apply(null, sp.h), lr: sp.r[120 - K0], lh: sp.h[120 - K0],
               say: on ? "onbin" : "between" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = -100; k <= 0; k += 20) {
        out.push(ln("grid", X(K0), Y(k), X(K1), Y(k)), tx("num", X0 - 5, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 80; k <= 120; k += 10) out.push(tx("num", X(k), Y(-100) + 18, String(k)));
      out.push(ln("axis", X(K0), Y(-100) + 6, X(K1), Y(-100) + 6), ln("axis", X(K0), Y(-100) + 6, X(K0), Y(5)));
      out.push(tx("lab", X0 + 5, 12, (t.lang === "vi" ? "mức" : "level") + " (dB)", "start"));
      out.push(tx("lab", W - 4, Y(-100) + 32, IT("f") + " (Hz)", "end"));
      out.push(ln("ref", X(v.f), Y(5), X(v.f), Y(-100) + 6));
      // the two spectra: no window under, Hann over
      var sp = spectra(v.f), r = sp.r.map(dB), h = sp.h.map(dB);
      function poly(c, d) {
        return '<polyline class="' + c + '" points="' + d.map(function (db, i) {
          return f(X(K0 + i)) + "," + f(Y(db));
        }).join(" ") + '"/>';
      }
      out.push(poly("muted", r));
      r.forEach(function (db, i) {
        out.push('<circle class="body" cx="' + f(X(K0 + i)) + '" cy="' + f(Y(db)) + '" r="1.9"/>');
      });
      out.push(poly("path", h));
      h.forEach(function (db, i) {
        out.push('<circle class="dot-a" cx="' + f(X(K0 + i)) + '" cy="' + f(Y(db)) + '" r="2"/>');
      });
      // the names at the right ends, 12 px apart or more, Hann under the other where they would meet
      var yr = Y(r[K1 - K0]) + 3.5, yh = Y(h[K1 - K0]) + 3.5;
      if (yh - yr < 13) {
        var mid = (yr + yh) / 2;
        yr = mid - 6.5; yh = mid + 6.5;
        if (yh > Y(-100) + 3.5) { yh = Y(-100) + 3.5; yr = yh - 13; }
      }
      out.push(tx("num", X(K1) + 6, yr, t.lang === "vi" ? "không cửa sổ" : "no window", "start"));
      out.push(tx("num a", X(K1) + 6, yh, "Hann", "start"));
      return out.join("");
    },
  };
})());
