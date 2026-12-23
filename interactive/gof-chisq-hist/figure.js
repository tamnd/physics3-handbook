/* F2, chapter 10, fig:gof-histograms. Simulated line fits, not measured ones. Each fit takes n points at x = k/(n - 1),
   k = 0 to n - 1, with y = 2 + 3x plus a normal scatter of standard deviation r (the ratio of the true scatter to the
   stated u), fits the line y = A + Bx with the stated u = 1 for every point, and keeps its chi-square (eq:gof-chi2).
   The numbers come from the generator of Python, MT19937 seeded with 10002 as random.Random(10002), with its gauss(),
   written out here; the stream starts again for each setting, as _cs_run of figs/F2/_f2_10.py run with a fresh
   random.Random(10002). The start, n = 5 and r = 1, is panel (a) of the still picture figs/F2/f2-10-histograms.py, the
   4000 values CS_VALS[3]: mean 2.964 and standard deviation 2.384. (Panels (b) and (c) of the still picture continue
   one stream, so the moving figure at n = 12 and 32 draws other values.) The bars are the histogram of the 4000 values
   as a density, the curve is the chi-square density of nu = n - 2 degrees of freedom, and the dashed line marks nu.
   The readout gives nu, the mean and the standard deviation of the 4000 values, the 95th percentile of the chi-square
   distribution of nu degrees of freedom, and the share of the fits above it. */
phbFigure("gof-chisq-hist", (function () {
  var W = 400, H = 300, XL = 56, XR = 380, YT = 42, YB = 226, NF = 4000, NB = 40;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // ln Gamma(a) for a = nu/2, a whole number or a half: (a - 1)! or the product down to Gamma(1/2) = sqrt(pi)
  function lgam(a) {
    var s = 0, b = a;
    while (b > 1.25) { b -= 1; s += Math.log(b); }
    return b < 0.75 ? s + 0.5 * Math.log(Math.PI) : s;
  }
  // the regularized incomplete gamma functions (P, Q), as _gamma_pq of figs/F2/_f2_10.py
  function gammaPQ(a, x) {
    if (x <= 0) return [0, 1];
    var lead = Math.exp(-x + a * Math.log(x) - lgam(a)), i;
    if (x < a + 1) {
      var term = 1 / a, total = 1 / a, k = a;
      while (Math.abs(term) > 1e-17 * Math.abs(total)) { k += 1; term *= x / k; total += term; }
      var p = total * lead;
      return [p, 1 - p];
    }
    var b = x + 1 - a, c = 1e300, d = 1 / (x + 1 - a), h = d;
    for (i = 1; i < 1000; i++) {
      var an = -i * (i - a);
      b += 2;
      d = an * d + b;
      d = Math.abs(d) > 1e-300 ? 1 / d : 1e300;
      c = Math.abs(c) > 1e-300 ? b + an / c : 1e-300;
      h *= d * c;
      if (Math.abs(d * c - 1) < 1e-16) break;
    }
    var q = lead * h;
    return [1 - q, q];
  }
  function cdf(x, nu) { return gammaPQ(nu / 2, x / 2)[0]; }
  function quantile(p, nu) {
    var lo = 0, hi = 10 * nu + 100, k, mid;
    for (k = 0; k < 200; k++) { mid = (lo + hi) / 2; if (cdf(mid, nu) < p) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }
  function pdf(x, nu) {
    if (x <= 0) return nu > 2 ? 0 : (nu === 2 ? 0.5 : Infinity);
    return Math.exp((nu / 2 - 1) * Math.log(x) - x / 2 - (nu / 2) * Math.log(2) - lgam(nu / 2));
  }
  // MT19937 seeded as Python's random.Random(10002) (init_by_array with the key [10002]), random() with 53 bits, gauss()
  var MT = new Uint32Array(624), MI = 625, NEXT = null;
  function seed(key) {
    var i, j, k, s;
    MT[0] = 19650218;
    for (i = 1; i < 624; i++) { s = MT[i - 1] ^ (MT[i - 1] >>> 30); MT[i] = (Math.imul(1812433253, s) + i) >>> 0; }
    i = 1; j = 0;
    for (k = Math.max(624, key.length); k > 0; k--) {
      s = MT[i - 1] ^ (MT[i - 1] >>> 30);
      MT[i] = (((MT[i] ^ Math.imul(s, 1664525)) >>> 0) + key[j] + j) >>> 0;
      i++; j++;
      if (i >= 624) { MT[0] = MT[623]; i = 1; }
      if (j >= key.length) j = 0;
    }
    for (k = 623; k > 0; k--) {
      s = MT[i - 1] ^ (MT[i - 1] >>> 30);
      MT[i] = (((MT[i] ^ Math.imul(s, 1566083941)) >>> 0) - i) >>> 0;
      i++;
      if (i >= 624) { MT[0] = MT[623]; i = 1; }
    }
    MT[0] = 0x80000000;
    MI = 624;
    NEXT = null;
  }
  function int32() {
    var y, k;
    if (MI >= 624) {
      for (k = 0; k < 624; k++) {
        y = (MT[k] & 0x80000000) | (MT[(k + 1) % 624] & 0x7fffffff);
        MT[k] = MT[(k + 397) % 624] ^ (y >>> 1) ^ (y & 1 ? 0x9908b0df : 0);
      }
      MI = 0;
    }
    y = MT[MI++];
    y ^= y >>> 11;
    y ^= (y << 7) & 0x9d2c5680;
    y ^= (y << 15) & 0xefc60000;
    y ^= y >>> 18;
    return y >>> 0;
  }
  function random() { var a = int32() >>> 5, b = int32() >>> 6; return (a * 67108864 + b) / 9007199254740992; }
  function gauss() {
    var z = NEXT;
    NEXT = null;
    if (z === null) {
      var x2pi = random() * 2 * Math.PI, g2rad = Math.sqrt(-2 * Math.log(1 - random()));
      z = Math.cos(x2pi) * g2rad;
      NEXT = Math.sin(x2pi) * g2rad;
    }
    return z;
  }
  // the 4000 fits of one setting, as _cs_run: the line of the class Line of figs/F2/_f2_10.py with u = 1
  var CACHE = {};
  function run(n, r) {
    var key = n + ":" + r;
    if (CACHE[key]) return CACHE[key];
    var x = [], y = [], out = new Float64Array(NF), i, k;
    for (i = 0; i < n; i++) x.push(i / (n - 1));
    seed([10002]);
    for (k = 0; k < NF; k++) {
      for (i = 0; i < n; i++) y[i] = 2 + 3 * x[i] + 0 * ((x[i] - 0.5) * (x[i] - 0.5)) + (0 + gauss() * r);
      var sx = 0, sy = 0, sxx = 0, sxy = 0, chi = 0;
      for (i = 0; i < n; i++) sx += x[i];
      for (i = 0; i < n; i++) sy += y[i];
      var xm = sx / n, ym = sy / n;
      for (i = 0; i < n; i++) sxx += (x[i] - xm) * (x[i] - xm);
      for (i = 0; i < n; i++) sxy += (x[i] - xm) * (y[i] - ym);
      var b = sxy / sxx, a = ym - b * xm;
      for (i = 0; i < n; i++) { var d = y[i] - a - b * x[i]; chi += d * d; }
      out[k] = chi;
    }
    CACHE[key] = out;
    return out;
  }
  // the right end of the scale: a round number above the 99.5th percentile of the values to expect
  var ENDS = [5, 10, 15, 20, 30, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300];
  function end(nu, r) {
    var q = r * r * quantile(0.995, nu);
    for (var i = 0; i < ENDS.length; i++) if (ENDS[i] >= q) return ENDS[i];
    return ENDS[ENDS.length - 1];
  }
  function step(e) { return e <= 5 ? 1 : e <= 20 ? 5 : e <= 50 ? 10 : e <= 100 ? 20 : e <= 150 ? 50 : 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.max(3, Math.min(32, Math.round(v.n))), r = Math.max(0.5, Math.min(2, Math.round(10 * v.r) / 10));
      var nu = n - 2, c = run(n, r), s = 0, ss = 0, k, above = 0;
      for (k = 0; k < NF; k++) s += c[k];
      var mean = s / NF;
      for (k = 0; k < NF; k++) ss += (c[k] - mean) * (c[k] - mean);
      var p95 = quantile(0.95, nu);
      for (k = 0; k < NF; k++) if (c[k] > p95) above++;
      return { n: n, r: r, nu: nu, mean: mean, sd: Math.sqrt(ss / (NF - 1)), p95: p95, above: 100 * above / NF,
        first: c[0], last: c[NF - 1], say: r > 1.05 ? "high" : (r < 0.95 ? "low" : "right") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], c = run(m.n, m.r), nu = m.nu, e = end(nu, m.r), bw = e / NB, k, i;
      var hist = [], hmax = 0;
      for (k = 0; k < NB; k++) hist.push(0);
      for (i = 0; i < NF; i++) { k = Math.floor(c[i] / bw); if (k >= 0 && k < NB) hist[k]++; }
      for (k = 0; k < NB; k++) { hist[k] /= NF * bw; hmax = Math.max(hmax, hist[k]); }
      var pmax = nu > 2 ? pdf(nu - 2, nu) : 0.5, top = Math.max(hmax, pmax) * 1.12;
      function X(x) { return XL + x / e * (XR - XL); }
      function Y(y) { return YB - Math.min(y, top) / top * (YB - YT); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 14, vi ? t.num(NF, 0) + " phép khớp đường thẳng mô phỏng, " + it("n") + " = " + m.n +
        " điểm" : t.num(NF, 0) + " simulated line fits, " + it("n") + " = " + m.n + " points", "start"));
      // the histogram, as a density
      for (k = 0; k < NB; k++) {
        if (hist[k] > 0) {
          out.push('<rect class="soft" x="' + f(X(k * bw)) + '" y="' + f(Y(hist[k])) + '" width="' + f(X(bw) - XL) +
            '" height="' + f(YB - Y(hist[k])) + '"/>');
        }
      }
      // the axes and their ticks
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      var sx = step(e);
      for (k = 0; k * sx <= e + 1e-9; k++) {
        out.push(ln("tick", X(k * sx), YB, X(k * sx), YB + 4), tx("num", X(k * sx), YB + 15, t.num(k * sx, 0)));
      }
      var ys = [0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5], sy = ys[ys.length - 1];
      for (k = 0; k < ys.length; k++) if (top / ys[k] <= 6) { sy = ys[k]; break; }
      var dy = sy < 0.01 ? 3 : sy < 0.1 ? 2 : 1;
      for (k = 0; k * sy <= top + 1e-12; k++) {
        out.push(ln("tick", XL - 4, Y(k * sy), XL, Y(k * sy)), tx("num", XL - 6, Y(k * sy) + 3.5,
          t.num(k * sy, k === 0 ? 0 : dy), "end"));
      }
      out.push(tx("num", XR + 4, YB + 4, it("χ") + "²", "start"));
      out.push(tx("num", XL - 6, YT - 8, vi ? "mật độ" : "density", "start"));
      // the chi-square density of nu degrees of freedom, cut at the top of the frame
      var pts = [];
      for (k = 1; k <= 300; k++) { var xx = e * k / 300; pts.push(f(X(xx)) + "," + f(Y(pdf(xx, nu)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the mean nu, dashed
      if (nu <= e) out.push(ln("ref", X(nu), YT, X(nu), YB));
      out.push(tx("lab", X(Math.min(nu, e)) + 4, YT + 10, it("ν") + " = " + nu, "start"));
      // the results in words
      out.push(tx("lab a", 8, 258, (vi ? "trung bình " : "mean ") + t.num(m.mean, 2) + " (" + it("ν") + " = " + nu + "), " +
        (vi ? "độ lệch chuẩn " : "standard deviation ") + t.num(m.sd, 2) + " (√(2" + it("ν") + ") = " +
        t.num(Math.sqrt(2 * nu), 2) + ")", "start"));
      out.push(tx("num", 8, 276, (vi ? "trên phân vị thứ 95, " : "above the 95th percentile, ") + t.num(m.p95, 2) + ": " +
        t.num(m.above, 1) + (vi ? " % số phép khớp (kì vọng 5 %)" : " % of the fits (5 % expected)"), "start"));
      out.push(tx("num", 8, 293, (vi ? "tỉ số của độ tản thật với " : "ratio of the true scatter to the stated ") + it("u") +
        (vi ? " đã nêu: " : ": ") + t.num(m.r, 1) + (vi ? "; đường cong: mật độ khi bình phương" :
        "; curve: chi-square density"), "start"));
      return out.join("");
    },
  };
})());
