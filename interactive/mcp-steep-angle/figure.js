/* Chapter 11, fig:mcp-tower-angles. Simulated heights of a tower, not measured ones: h = d tan(theta) with d
   normal about 10.00 m with u = 0.02 m and theta normal about the angle of the slider with u = 1.0 degree
   (sec:mcp-nonlinear). The 10^5 trials come from the generator of Python, MT19937 seeded with 1101, written out here,
   paired as normals() of figs/F2/_f2_11.py, the first of each pair for the distance and the second for the angle, as
   tower(theta, 10^5); the same draws serve every angle. The bars are the histogram as a density, the curve is the
   normal density of the law of propagation, and the bars under the plot are the 95 percent interval of the law and the
   probabilistically symmetric interval of the trials. The still picture figs/F2/f2-11-tower-angles.py shows 30, 60
   and 80 degrees with 10^6 trials. */
phbFigure("mcp-steep-angle", (function () {
  var W = 400, H = 300, XL = 72, XR = 384, YT = 36, YB = 196, DEG = Math.PI / 180;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // a whole number with thin spaces between groups of three digits from 10 000 on
  function grp(n) { var s = String(n); return n >= 10000 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, "\u2009") : s; }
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
  // the mean, the standard deviation and the two 95 percent intervals of the values, as summary() of _f2_11.py
  function summary(y) {
    var s = Float64Array.from(y).sort(), m = s.length, sum = 0, ss = 0, k, j = 0, best = Infinity;
    for (k = 0; k < m; k++) sum += s[k];
    var mean = sum / m;
    for (k = 0; k < m; k++) ss += (s[k] - mean) * (s[k] - mean);
    var q = Math.floor(0.95 * m + 0.5), r = (m - q) % 2 === 0 ? (m - q) / 2 : (m - q + 1) / 2;
    for (k = 0; k < m - q; k++) if (s[k + q] - s[k] < best) { best = s[k + q] - s[k]; j = k; }
    return { M: m, mean: mean, sd: Math.sqrt(ss / (m - 1)), lo: s[r - 1], hi: s[r + q - 1], slo: s[j], shi: s[j + q] };
  }
  function gpdf(x, mu, s) { return Math.exp(-0.5 * ((x - mu) / s) * ((x - mu) / s)) / (s * Math.sqrt(2 * Math.PI)); }
  // a step of 1, 2 or 5 times a power of ten that gives four to eight ticks over the span
  function nice(span) {
    var p = Math.pow(10, Math.floor(Math.log(span) / Math.LN10) - 1), c = [1, 2, 5, 10, 20, 50, 100], k;
    for (k = 0; k < c.length; k++) if (span / (c[k] * p) <= 8) return c[k] * p;
    return 100 * p;
  }
  function decimals(step) { return Math.max(0, -Math.floor(Math.log(step) / Math.LN10 + 1e-9)); }
  // the frame: the histogram of the values as a density from x0 to x1 in nb cells, cut at the top, the normal density
  // of the law as a curve, the axes with their ticks, and the name of the variable
  function frame(t, y, x0, x1, nb, mu, sg, name) {
    var out = [], w = (x1 - x0) / nb, c = new Float64Array(nb), k, i, hmax = 0, n = y.length;
    for (i = 0; i < n; i++) {
      k = Math.floor((y[i] - x0) / w);
      if (y[i] === x1) k = nb - 1;
      if (k >= 0 && k < nb) c[k]++;
    }
    for (k = 0; k < nb; k++) { c[k] /= n * w; hmax = Math.max(hmax, c[k]); }
    var top = Math.max(hmax, 1 / (sg * Math.sqrt(2 * Math.PI))) * 1.1;
    var sy = nice(top), dy = decimals(sy);
    if (top / sy < 3) { sy /= 2; dy = decimals(sy); }
    function X(x) { return XL + (x - x0) / (x1 - x0) * (XR - XL); }
    function Y(v) { return YB - Math.min(v, top) / top * (YB - YT); }
    var pts = [f(X(x0)) + "," + f(YB)];
    for (k = 0; k < nb; k++) pts.push(f(X(x0 + k * w)) + "," + f(Y(c[k])), f(X(x0 + (k + 1) * w)) + "," + f(Y(c[k])));
    pts.push(f(X(x1)) + "," + f(YB));
    out.push('<polygon class="soft" points="' + pts.join(" ") + '"/>');
    var cv = [];
    for (k = 0; k <= 300; k++) { var xx = x0 + (x1 - x0) * k / 300; cv.push(f(X(xx)) + "," + f(Y(gpdf(xx, mu, sg)))); }
    out.push('<polyline class="line" points="' + cv.join(" ") + '"/>');
    out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
    var sx = nice(x1 - x0), d = decimals(sx);
    for (k = Math.ceil(x0 / sx - 1e-9); k * sx <= x1 + 1e-9 * sx; k++) {
      out.push(ln("tick", X(k * sx), YB, X(k * sx), YB + 4), tx("num", X(k * sx), YB + 15, t.num(k * sx, d)));
    }
    for (k = 0; k * sy <= top + 1e-12; k++) {
      out.push(ln("tick", XL - 4, Y(k * sy), XL, Y(k * sy)), tx("num", XL - 6, Y(k * sy) + 3.5,
        t.num(k * sy, k === 0 ? 0 : dy), "end"));
    }
    out.push(tx("num", XL - 6, YT - 8, t.lang === "vi" ? "mật độ" : "density", "end"));
    out.push(tx("lab", XR - 34, YT + 4, name, "start"));
    return { svg: out.join(""), X: X };
  }
  // a coverage interval as a bar with end marks in row k under the frame, its name at the left
  function bar(X, lo, hi, k, cls, name) {
    var y = YB + 32 + 14 * k, a = Math.max(XL, Math.min(XR, X(lo))), b = Math.max(XL, Math.min(XR, X(hi))), out = [];
    out.push(tx("num", 8, y + 3.5, name, "start"), ln(cls, a, y, b, y));
    if (X(lo) >= XL) out.push(ln(cls, a, y - 4, a, y + 4));
    if (X(hi) <= XR) out.push(ln(cls, b, y - 4, b, y + 4));
    return out.join("");
  }
  var M = 100000, Z = null, CACHE = {};
  function run(th) {
    if (CACHE[th]) return CACHE[th];
    if (!Z) Z = normals(1101, 2 * M);
    var y = new Float64Array(M), k;
    for (k = 0; k < M; k++) y[k] = (10 + 0.02 * Z[2 * k]) * Math.tan((th + 1 * Z[2 * k + 1]) * DEG);
    CACHE[th] = { y: y, s: summary(y) };
    return CACHE[th];
  }
  function law(th) {
    var tn = Math.tan(th * DEG), h = 10 * tn;
    var u = Math.sqrt(Math.pow(tn * 0.02, 2) + Math.pow(10 / Math.pow(Math.cos(th * DEG), 2) * DEG, 2));
    return { h: h, u: u };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = Math.max(30, Math.min(85, Math.round(v.th))), s = run(th).s, l = law(th);
      var llo = l.h - 1.959964 * l.u, lhi = l.h + 1.959964 * l.u;
      var gap = Math.max(Math.abs(s.lo - llo), Math.abs(s.hi - lhi)) / l.u;
      return { th: th, h: l.h, u: l.u, llo: llo, lhi: lhi, mean: s.mean, sd: s.sd, lo: s.lo, hi: s.hi, gap: gap,
        say: gap < 0.05 ? "agree" : (gap < 0.2 ? "lean" : "apart") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], x0 = Math.max(0, m.h - 4.5 * m.u), x1 = m.h + 7 * m.u;
      var sx = nice(x1 - x0);
      x0 = Math.floor(x0 / sx) * sx;
      x1 = Math.ceil(x1 / sx) * sx;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 14, vi ? grp(M) + " chiều cao mô phỏng của tháp, " + it("θ") + " = " + m.th +
        "°" : grp(M) + " simulated heights of the tower, " + it("θ") + " = " + m.th + "°", "start"));
      var fr = frame(t, run(m.th).y, x0, x1, 64, m.h, m.u, it("h") + " (m)");
      out.push(fr.svg);
      out.push(bar(fr.X, m.llo, m.lhi, 0, "line", vi ? "luật" : "law"));
      out.push(bar(fr.X, m.lo, m.hi, 1, "path", vi ? "mô phỏng" : "simulation"));
      var d = m.h < 10 ? 3 : 2, to = vi ? " đến " : " to ";
      out.push(tx("num", 8, 276, (vi ? "luật: " : "law: ") + t.num(m.h, d) + " m, " + it("u") + " = " +
        t.num(m.u, d) + " m, 95 %: " + t.num(m.llo, d) + to + t.num(m.lhi, d) + " m", "start"));
      out.push(tx("num", 8, 292, (vi ? "mô phỏng: " : "simulation: ") + t.num(m.mean, d) + " m, " + it("u") + " = " +
        t.num(m.sd, d) + " m, 95 %: " + t.num(m.lo, d) + to + t.num(m.hi, d) + " m", "start"));
      return out.join("");
    },
  };
})());
