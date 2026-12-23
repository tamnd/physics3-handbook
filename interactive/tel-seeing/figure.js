/* A1, chapter 4, fig:tel-seeing. A computed model of the image of one star through the air, as
   figs/A1/a1-04-seeing.py: (a) with no air, (b) one short exposure, (c) the mean of 100 short exposures, (d) one short
   exposure with adaptive optics. The reader sets the Fried parameter r0 at 500 nm, the wavelength lambda, the
   aperture D, the frame k of the short exposure (1 to 100) and the number n of actuators of the adaptive optics
   across one r0 (0: no correction). The Fried parameter at lambda is r0 (lambda/500 nm)^(6/5) (exr:tel-seeing-ao).
   The model gives the diffraction limit 1.22 lambda/D (eq:tel-rayleigh), the seeing lambda/r0 (eq:tel-seeing), their
   ratio, D/r0 (about the number of speckles across) and (D/r0)^2, the patches of size r0 on the mirror
   (exr:tel-seeing-ao); and from the picture, the width at half the peak of the long exposure in units of lambda/r0
   and the peaks of the long exposure and of the corrected short exposure against the peak with no air.
   The picture is the model of the still on a smaller grid. Each phase screen has the Kolmogorov spectrum, power as
   f^(-11/3): random numbers of a fixed seed times f^(-11/6) on a grid of 128 by 128 points, turned into two screens
   (the real and the imaginary part) by the fast Fourier transform written below. The opening is 48 points across,
   half the 96 of the still, so one point of the image is 3 lambda/(8D), the image repeats every 48 lambda/D and each panel
   shows +-16 lambda/D, the window of the still. The screens are scaled so that the mean square difference of the
   phase between points r0 apart is 6.88 rad^2, the definition of r0: the mean square difference over the first 20
   screens at the lag nearest r0 (1 to 16 points), with the r^(5/3) law from that lag to r0. The image is |FT|^2 of
   the light over the opening. The adaptive optics removes from the screen of frame k the Fourier components with
   periods longer than two actuator spacings, r0/n each, as the still does with n = 1. The grid resolves r0 down to
   4 points, D/r0 = 12: beyond, the panels show D/r0 = 12 and say so, while the readouts of the text keep the true
   D/r0. Each panel is scaled to its own brightest point and filled at 0.01, 0.05, 0.15, 0.3, 0.5 and 0.8 of it,
   darker for more light, with the ink of the still. The random numbers differ from those of numpy, so the screens
   are not the screens of the still, and the speckles of (b) and (d) are other dots. At the start values (r0 = 10 cm,
   lambda = 500 nm, D = 1 m, so D = 10 r0; frame 1; n = 1) panel (a) is the one of the still, and (b), (c) and (d)
   are the same kind of picture with the same parameters: the width of (c) at half its peak is 0.95 lambda/r0, its
   peak 1.0 percent of the peak with no air, and the peak of (d) 0.70 of it, inside the bounds that the still
   asserts (0.7 to 1.2 lambda/r0, below 3 percent, 0.5 to 0.9). */
phbFigure("tel-seeing", (function () {
  var W = 600, H = 196, N = 128, P = 48, RP = 24, B = 2 * RP + 1, C0 = N / 2, NF = 100, QMAX = 12, QL = 6, LMAX = 16;
  var AS = 180 / Math.PI * 3600, SEED = 20261222, PX = P / N;   // arcseconds in a radian; one point in lambda/D
  var WIN = 16, HW = Math.floor(WIN / PX);                      // the half width of a panel: lambda/D, points
  var X0 = 10, PS = 136, GAP = 12, PT = 10, CS = PS * PX / (2 * WIN);   // the panels: left, size, gap, top; px a point
  var LEV = [0.01, 0.05, 0.15, 0.3, 0.5, 0.8], OP = [0.12, 0.27, 0.42, 0.57, 0.72, 0.87];

  // the fast Fourier transform of length n (N or N/2) in place, and over the rows y0 to y1 - 1 or all the columns of an
  // n by n array: both give the transform in two dimensions, with fewer rows where the others are zero or not needed
  function tables(n) {
    var bits = Math.round(Math.log(n) / Math.LN2), rev = new Int32Array(n), cr = new Float64Array(n / 2),
      ci = new Float64Array(n / 2), i, k;
    for (i = 0; i < n; i++) {
      var r = 0;
      for (var b = 0; b < bits; b++) r |= ((i >> b) & 1) << (bits - 1 - b);
      rev[i] = r;
    }
    for (k = 0; k < n / 2; k++) { cr[k] = Math.cos(2 * Math.PI * k / n); ci[k] = -Math.sin(2 * Math.PI * k / n); }
    return { n: n, rev: rev, cr: cr, ci: ci, tr: new Float64Array(n), ti: new Float64Array(n),
      re: new Float64Array(n * n), im: new Float64Array(n * n) };
  }
  var T1 = tables(N), T2 = tables(N / 2);
  function fft(T, re, im) {
    var n = T.n, rev = T.rev, cr = T.cr, ci = T.ci, i, j, t;
    for (i = 0; i < n; i++) {
      j = rev[i];
      if (j > i) { t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; }
    }
    for (var size = 2; size <= n; size *= 2) {
      var half = size / 2, step = n / size;
      for (i = 0; i < n; i += size) {
        for (var k = 0; k < half; k++) {
          var a = i + k, b = a + half, wr = cr[k * step], wi = ci[k * step];
          var tr = re[b] * wr - im[b] * wi, ti = re[b] * wi + im[b] * wr;
          re[b] = re[a] - tr; im[b] = im[a] - ti; re[a] += tr; im[a] += ti;
        }
      }
    }
  }
  function rows(T, y0, y1) {
    var n = T.n, re = T.re, im = T.im, tr = T.tr, ti = T.ti, x, y;
    for (y = y0; y < y1; y++) {
      for (x = 0; x < n; x++) { tr[x] = re[y * n + x]; ti[x] = im[y * n + x]; }
      fft(T, tr, ti);
      for (x = 0; x < n; x++) { re[y * n + x] = tr[x]; im[y * n + x] = ti[x]; }
    }
  }
  function cols(T, x0, x1) {
    var n = T.n, re = T.re, im = T.im, tr = T.tr, ti = T.ti, x, y;
    for (x = x0 || 0; x < (x1 || n); x++) {
      for (y = 0; y < n; y++) { tr[y] = re[y * n + x]; ti[y] = im[y * n + x]; }
      fft(T, tr, ti);
      for (y = 0; y < n; y++) { re[y * n + x] = tr[y]; im[y * n + x] = ti[y]; }
    }
  }

  // random numbers of mean 0 and variance 1 from a fixed seed: mulberry32, spread evenly over +-sqrt(3). Each point of
  // a screen is a sum of the 16384 random terms, so its phase is normal, and the spectrum is the one of the amplitudes
  function randoms(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = Math.imul(a ^ (a >>> 15), a | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return (((t ^ (t >>> 14)) >>> 0) / 4294967296 - 0.5) * 3.4641016151377544;
    };
  }

  // the spatial frequency f of each point of the grid (cycles a point) and the Kolmogorov amplitude f^(-11/6)
  var FR = new Float64Array(N * N), AMP = new Float64Array(N * N), PB = [];
  (function () {
    for (var y = 0; y < N; y++) {
      for (var x = 0; x < N; x++) {
        var f = Math.hypot((x < C0 ? x : x - N) / N, (y < C0 ? y : y - N) / N);
        FR[y * N + x] = f;
        AMP[y * N + x] = f > 0 ? Math.pow(f, -11 / 6) : 0;
      }
    }
    // the opening: the points within RP of the centre, in the block of B by B points about it
    for (var by = 0; by < B; by++) for (var bx = 0; bx < B; bx++) {
      if ((bx - RP) * (bx - RP) + (by - RP) * (by - RP) <= RP * RP) PB.push(by * B + bx);
    }
  })();
  // the places of the points of the opening in a grid of n by n points, centred
  function places(n) { return PB.map(function (i) { return (n / 2 - RP + Math.floor(i / B)) * n + n / 2 - RP + i % B; }); }
  T1.pg = places(N); T2.pg = places(N / 2); T1.hw = HW; T2.hw = Math.ceil(HW / 2) + 1;
  var P0 = PB.length * PB.length;              // the peak of the image with no air

  // the random coefficients of the pair of screens j, into the work arrays of T1
  function coeffs(j) {
    var g = randoms(SEED + 7919 * j), re = T1.re, im = T1.im;
    for (var i = 0; i < N * N; i++) { re[i] = g() * AMP[i]; im[i] = g() * AMP[i]; }
  }
  function block(a) {
    var out = new Float64Array(B * B);
    for (var by = 0; by < B; by++) for (var bx = 0; bx < B; bx++) out[by * B + bx] = a[(C0 - RP + by) * N + C0 - RP + bx];
    return out;
  }

  // the 100 screens over the opening (the real and the imaginary part of each pair) and the first 20 whole screens
  var ST = null;
  function init() {
    if (ST) return ST;
    var scr = [], whole = [];
    for (var j = 0; j < NF / 2; j++) {
      coeffs(j);
      cols(T1);
      if (j < 10) rows(T1, 0, N); else rows(T1, C0 - RP, C0 + RP + 1);
      [T1.re, T1.im].forEach(function (a) {
        scr.push(block(a));
        if (whole.length < 20) whole.push(Float64Array.from(a));
      });
    }
    ST = { scr: scr, whole: whole, sf: {}, perfect: image(T1, null, 0, null) };
    return ST;
  }
  // the mean square difference of the unscaled phase at the lag L points, along x and y, over the 20 whole screens
  function sf(L) {
    if (ST.sf[L] !== undefined) return ST.sf[L];
    var s = 0;
    ST.whole.forEach(function (a) {
      for (var y = 0; y < N; y++) {
        var o = y * N, o2 = ((y + L) % N) * N;
        for (var x = 0; x < N; x++) {
          var d1 = a[o + x] - a[o + (x + L) % N], d2 = a[o + x] - a[o2 + x];
          s += d1 * d1 + d2 * d2;
        }
      }
    });
    ST.sf[L] = s / (2 * N * N * ST.whole.length);
    return ST.sf[L];
  }

  // the factor of the screens for D/r0 = q: r0 is P/q points, and D(r0) = 6.88 rad^2
  function scale(q) {
    var r0 = P / q, L = Math.min(LMAX, Math.max(1, Math.round(r0)));
    return Math.sqrt(6.88 / sf(L) * Math.pow(L / r0, 5 / 3));
  }

  // |FT|^2 of the light over the opening on the grid of T, with the phase s times the screen blk (none: no air),
  // centred, added to acc: only the rows within T.hw of the centre, which hold the panel (the others stay 0)
  function image(T, blk, s, acc) {
    var n = T.n, h = n / 2, hw = T.hw, re = T.re, im = T.im, pg = T.pg;
    re.fill(0); im.fill(0);
    for (var i = 0; i < PB.length; i++) {
      var p = blk ? s * blk[PB[i]] : 0;
      re[pg[i]] = Math.cos(p); im[pg[i]] = Math.sin(p);
    }
    cols(T, h - RP, h + RP + 1);
    rows(T, 0, hw + 1); rows(T, n - hw, n);
    var out = acc || new Float64Array(n * n);
    for (var y = 0; y < n; y++) {
      if (y > hw && y < n - hw) continue;
      var o = ((y + h) % n) * n;
      for (var x = 0; x < h; x++) {
        var k = y * n + x, k2 = k + h;
        out[o + x + h] += re[k] * re[k] + im[k] * im[k];
        out[o + x] += re[k2] * re[k2] + im[k2] * im[k2];
      }
    }
    return out;
  }

  // the screen of frame f (0 to 99) without the Fourier components of frequency below fc (cycles a point)
  function corrected(f, fc) {
    coeffs(Math.floor(f / 2));
    for (var i = 0; i < N * N; i++) if (FR[i] < fc) { T1.re[i] = 0; T1.im[i] = 0; }
    cols(T1);
    rows(T1, C0 - RP, C0 + RP + 1);
    return block(f % 2 ? T1.im : T1.re);
  }

  // an image of n/2 by n/2 points on the grid of n by n points, by linear interpolation, the centres kept
  function finer(img) {
    var m = N / 2, out = new Float64Array(N * N);
    for (var y = 0; y < N; y++) {
      var cy = (y - C0) / 2 + m / 2, y0 = Math.floor(cy), ay = cy - y0, y1 = Math.min(m - 1, y0 + 1);
      for (var x = 0; x < N; x++) {
        var cx = (x - C0) / 2 + m / 2, x0 = Math.floor(cx), ax = cx - x0, x1 = Math.min(m - 1, x0 + 1);
        out[y * N + x] = (img[y0 * m + x0] * (1 - ax) + img[y0 * m + x1] * ax) * (1 - ay) +
          (img[y1 * m + x0] * (1 - ax) + img[y1 * m + x1] * ax) * ay;
      }
    }
    return out;
  }

  function peak(img) { var t = 0; for (var i = 0; i < img.length; i++) if (img[i] > t) t = img[i]; return t; }
  // the radius at half the peak of the mean profile about the centre of an n by n image, in points, from rings of
  // the width of a point
  function halfRadius(img, n) {
    var h = n / 2, sum = new Float64Array(h + 1), cnt = new Float64Array(h + 1), b;
    for (var y = 0; y < n; y++) {
      for (var x = 0; x < n; x++) {
        b = Math.round(Math.hypot(x - h, y - h));
        if (b <= h) { sum[b] += img[y * n + x]; cnt[b] += 1; }
      }
    }
    var half = sum[0] / cnt[0] / 2, prev = sum[0] / cnt[0];
    for (b = 1; b <= h; b++) {
      var p = sum[b] / cnt[b];
      if (p < half) return b - 1 + (prev - half) / (prev - p);
      prev = p;
    }
    return h;
  }

  // the pictures for D/r0 = q (at most QMAX), frame k and n actuators across r0, each kept until its inputs change.
  // The long exposure is the mean of the 100 frames. For D/r0 of QL or more it is found on the grid of 64 by 64
  // points, twice as fast. Its points are 3 lambda/(4D) apart, so the parts of the mean image of spacing beyond 2/3 D
  // in the pupil fold back; with 2/3 D at least 4 r0 they carry a share exp(-3.44 4^(5/3)) of 1e-15, nothing. The
  // result is drawn on the finer grid. Below QL those parts are not small, so it uses the grid of 128 points.
  var LONG = { q: null }, SHORT = { key: null }, AO = { key: null };
  function pictures(q, k, n) {
    var S = init(), s = scale(q), fc = n * q / (2 * P);
    if (LONG.q !== q) {
      var G = q < QL ? T1 : T2, m = G.n, acc = new Float64Array(m * m);
      for (var f = 0; f < NF; f++) image(G, S.scr[f], s, acc);
      for (var i = 0; i < acc.length; i++) acc[i] /= NF;
      LONG = { q: q, img: m < N ? finer(acc) : acc, pk: peak(acc) / P0, fw: 2 * halfRadius(acc, m) * (N / m) * PX / q };
    }
    if (SHORT.key !== q + "/" + k) SHORT = { key: q + "/" + k, img: image(T1, S.scr[k - 1], s, null) };
    if (AO.key !== q + "/" + k + "/" + n) {
      var img = image(T1, corrected(k - 1, fc), s, null);
      AO = { key: q + "/" + k + "/" + n, img: img, pk: peak(img) / P0 };
    }
    return { perfect: S.perfect, long: LONG, short: SHORT, ao: AO };
  }

  function f2(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function r0() { return it("r") + '<tspan class="sub" dy="3">0</tspan><tspan dy="-3">\u200b</tspan>'; }

  // one panel, +-WIN lambda/D about the centre: runs of the points of each row at the same level, then the frame
  function panel(img, x0) {
    var top = peak(img), cx = x0 + PS / 2, cy = PT + PS / 2, out = ['<g shape-rendering="crispEdges">'];
    for (var r = C0 - HW; r <= C0 + HW; r++) {
      var yt = cy - (r - C0 + 0.5) * CS, run = -1, from = 0;
      for (var c = C0 - HW; c <= C0 + HW + 1; c++) {
        var lev = -1;
        if (c <= C0 + HW) {
          var u = img[r * N + c] / top;
          for (var j = LEV.length - 1; j >= 0; j--) if (u >= LEV[j]) { lev = j; break; }
        }
        if (lev !== run) {
          if (run >= 0) {
            out.push('<rect class="fill-ink" fill-opacity="' + OP[run] + '" x="' + f2(cx + (from - C0 - 0.5) * CS) +
              '" y="' + f2(yt) + '" width="' + f2((c - from) * CS) + '" height="' + f2(CS) + '"/>');
          }
          run = lev; from = c;
        }
      }
    }
    out.push("</g>", '<rect class="muted" x="' + x0 + '" y="' + PT + '" width="' + PS + '" height="' + PS + '"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lam = v.lam * 1e-6, r0l = v.r0 / 100 * Math.pow(v.lam / 0.5, 1.2), q = v.D / r0l;
      var thR = 1.22 * lam / v.D * AS, thS = lam / r0l * AS, qp = Math.min(q, QMAX);
      var pic = pictures(qp, v.k, v.n);
      var say = q <= 1 ? "small" : q > QMAX ? "wide" : v.n > 0 ? "seeing" : "seeing-off";
      return { r0l: r0l * 100, thR: thR, thS: thS, ratio: thS / thR, q: q, np: q * q, qp: qp, n: v.n,
        fw: pic.long.fw, pk: pic.long.pk, sao: pic.ao.pk, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", pic = pictures(m.qp, v.k, v.n);
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var imgs = [pic.perfect, pic.short.img, pic.long.img, pic.ao.img];
      var caps = vi ? ["(a) không có không khí", "(b) phơi sáng ngắn", "(c) 100 lần phơi sáng",
        v.n > 0 ? "(d) quang học thích ứng" : "(d) không hiệu chỉnh"]
        : ["(a) no air", "(b) short exposure", "(c) 100 exposures", v.n > 0 ? "(d) adaptive optics" : "(d) no correction"];
      imgs.forEach(function (img, i) {
        var x0 = X0 + i * (PS + GAP);
        out.push(panel(img, x0), tx("lab", x0 + PS / 2, PT + PS + 15, caps[i]));
      });
      // the bar of 10 lambda/D in (a), as in the still, with its angle in arcseconds
      var cx = X0 + PS / 2, cy = PT + PS / 2, k = CS / PX, yb = cy + 13.5 * k;
      var a10 = 10 * v.lam * 1e-6 / v.D * AS, dg = Math.max(0, 2 - Math.floor(Math.log(a10) / Math.LN10));
      out.push('<line class="path" x1="' + f2(cx - 14 * k) + '" y1="' + f2(yb) + '" x2="' + f2(cx - 4 * k) + '" y2="' +
        f2(yb) + '" style="stroke-width:1.5"/>');
      out.push(tx("lab", cx - 14 * k, yb - 6, "10 " + it("λ") + "/" + it("D") + " = " + t.num(a10, dg) + "″", "start"));
      if (m.q > QMAX) {
        out.push(tx("lab a", W / 2, H - 8, vi
          ? "Các ô vẽ ở " + it("D") + "/" + r0() + " = " + QMAX + ", mức lớn nhất lưới mô hình phân giải được; số đọc dùng " +
            it("D") + "/" + r0() + " = " + t.num(m.q, 1) + "."
          : "Panels at " + it("D") + "/" + r0() + " = " + QMAX + ", the most the model grid resolves; readouts at " +
            it("D") + "/" + r0() + " = " + t.num(m.q, 1) + "."));
      }
      return out.join("");
    },
  };
})());
