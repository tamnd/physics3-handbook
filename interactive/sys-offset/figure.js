/* Chapter 12, fig:sys-offset. Simulated readings of a length with a steel tape, not measured ones (sec:sys-what).
   The tape was calibrated at 20 degrees C and reads short when warm: each reading is offset by
   b = -L alpha (t - 20 degrees C), with L = 28.45 m and alpha = 11.5e-6 per K, and scatters with sigma = 1.5 mm.
   The random parts are the 1000 normal draws of the still picture figs/F2/f2-12-offset.py: MT19937 seeded with 1203,
   written out here, and the normals pair the uniform numbers as normals() of figs/F2/_f2_11.py. At the start,
   35 degrees C, the red curve is the curve of the still picture. The figure draws the running mean of the readings
   against n on a logarithmic axis, the band b +- 2 sigma/sqrt(n) shaded, and the mean of the first n readings with
   +- 2 standard uncertainties of the mean as a bar, the interval a careful observer would quote without the
   correction. */
phbFigure("sys-offset", (function () {
  var W = 400, H = 300, XL = 60, XR = 360, YT = 34, YB = 226, Y0 = -10, Y1 = 4;
  var L = 28450, ALPHA = 11.5e-6, SIGMA = 1.5, N = 1000;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // MT19937 seeded as Python's random.Random(key) (init_by_array), random() with 53 bits, as numpy's RandomState([key])
  var MT = new Uint32Array(624), MI = 625;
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
  // n standard normal draws of the stream key, two from each pair of uniform numbers, as normals() of _f2_11.py
  function normals(key, n) {
    var z = new Float64Array(n), k, a, g;
    seed([key]);
    for (k = 0; k < n; k += 2) {
      a = 2 * Math.PI * random();
      g = Math.sqrt(-2 * Math.log(1 - random()));
      z[k] = Math.cos(a) * g;
      z[k + 1] = Math.sin(a) * g;
    }
    return z;
  }
  var Z = null;
  // the running mean of the random parts, sigma times the mean of the first k draws, for k = 1 to N
  function runz() {
    if (Z) return Z;
    var z = normals(1203, N), s = 0, k;
    Z = new Float64Array(N);
    for (k = 0; k < N; k++) { s += SIGMA * z[k]; Z[k] = s / (k + 1); }
    return Z;
  }
  function X(n) { return XL + Math.log(n) / Math.LN10 / 3 * (XR - XL); }
  function Y(v) { return YB - (Math.max(Y0, Math.min(Y1, v)) - Y0) / (Y1 - Y0) * (YB - YT); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = Math.max(15, Math.min(40, v.t)), lg = Math.max(0, Math.min(3, Math.round(4 * v.lg) / 4));
      var n = Math.round(Math.pow(10, lg)), b = -L * ALPHA * (t - 20), m = b + runz()[n - 1];
      var u = SIGMA / Math.sqrt(n);
      return { t: t, lg: lg, n: n, b: b, mean: m, u: u, lo: m - 2 * u, hi: m + 2 * u, z: Math.abs(m) / u,
        say: Math.abs(m) <= 2 * u ? "covered" : "missed" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], k, top = [], bot = [], cv = [], zz = runz();
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 14, vi ? "Số đọc mô phỏng của thước thép ở " + t.num(m.t, 0) + " °C" :
        "Simulated readings of the steel tape at " + t.num(m.t, 0) + " °C", "start"));
      for (k = 1; k <= N; k++) {
        var w = 2 * SIGMA / Math.sqrt(k);
        top.push(f(X(k)) + "," + f(Y(m.b + w)));
        bot.unshift(f(X(k)) + "," + f(Y(m.b - w)));
        cv.push(f(X(k)) + "," + f(Y(m.b + zz[k - 1])));
      }
      out.push('<polygon class="fill-soft" points="' + top.concat(bot).join(" ") + '"/>');
      out.push('<polyline class="path" points="' + cv.join(" ") + '"/>');
      out.push('<line class="ref" x1="' + f(XL) + '" y1="' + f(Y(0)) + '" x2="' + f(XR) + '" y2="' + f(Y(0)) +
        '"/>');
      out.push(tx("num", XL + 6, Y(0) - 5, vi ? "chiều dài thật" : "true length", "start"));
      out.push(tx("lab", XR + 4, Y(m.b) + 4, it("b"), "start"));
      // the mean of the first n readings with +- 2 u
      var xn = X(m.n);
      out.push(ln("line", xn, Y(m.lo), xn, Y(m.hi)), ln("line", xn - 4, Y(m.lo), xn + 4, Y(m.lo)),
        ln("line", xn - 4, Y(m.hi), xn + 4, Y(m.hi)));
      out.push('<circle class="dot" cx="' + f(xn) + '" cy="' + f(Y(m.mean)) + '" r="3"/>');
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", X(Math.pow(10, k)), YB, X(Math.pow(10, k)), YB + 4),
          tx("num", X(Math.pow(10, k)), YB + 15, String(Math.pow(10, k))));
      }
      for (k = -10; k <= 4; k += 2) {
        out.push(ln("tick", XL - 4, Y(k), XL, Y(k)), tx("num", XL - 6, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", XR + 8, YB + 4, it("n"), "start"));
      out.push(tx("num", XL - 6, YT - 10, it("x̄") + " − " + it("L") + " (mm)", "start"));
      out.push(tx("num", 8, 262, it("b") + " = " + t.num(m.b, 2) + " mm, " + it("σ") + " = " + t.num(1.5, 1) + " mm", "start"));
      out.push(tx("num", 8, 278, (vi ? "trung bình của " : "mean of ") + m.n + (vi ? " số đọc: " : " readings: ") +
        t.num(m.mean, 2) + " mm, ± 2" + it("u") + " = ± " + t.num(2 * m.u, 2) + " mm", "start"));
      out.push(tx("num", 8, 294, (vi ? "cách chiều dài thật " : "distance from the true length: ") +
        t.num(m.z, 1) + " " + it("u"), "start"));
      return out.join("");
    },
  };
})());
