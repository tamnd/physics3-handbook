/* F2, chapter 3, fig:rep-root-n. The 1/sqrt(n) law in simulated timings: each timing is T + e with T = 1.7952 s and
   a normal error of sigma = 0.05 sqrt(2) s = 0.0707 s (two clicks of 0.05 s), not rounded. 1000 rows of timings come
   from one seeded generator (mulberry32, seed 20261222, Box-Muller using both the cosine and the sine), filled one
   column at a time for every row, so they are the same on every page whatever the order of the steps. The mean of n
   timings of a row is its running sum after n columns, divided by n. The sums are computed once, column by column,
   when n first reaches them, so a step of the slider costs only the 1000 means and the histogram.
   (a) The histogram of the 1000 means in bins of 0.01 s, with the normal curve of standard deviation sigma/sqrt(n)
   that it approaches; the counts are scaled to the panel. (b) The standard deviation of the means against n on
   logarithmic axes: grey dots for n = 1, 4, 16, 64 and 256, a red dot for the present n, and the line sigma/sqrt(n)
   of slope -1/2. The still picture is figs/F2/f2-03-root-n.py, which uses 10 000 means. */
phbFigure("mean-of-n", (function () {
  var W = 360, H = 306, T = 1.7952, SIG = 0.05 * Math.SQRT2, M = 1000;
  var XL = 44, XR = 340, LO = 1.55, HI = 2.05, BIN = 0.01, NB = 50;   // panel (a)
  var YA = 128, TA = 34;
  var YB = 276, TB = 176;                                            // panel (b): log axes
  function f(x) { return Number(x).toFixed(2); }
  function X(q) { return XL + (q - LO) / (HI - LO) * (XR - XL); }
  function XN(n) { return XL + Math.log(n) / Math.LN10 / 3 * (XR - XL); }      // n from 1 to 1000
  function YS(s) { return YB - (Math.log(s) / Math.LN10 + 3) / 2 * (YB - TB); }  // s from 0.001 to 0.1 s
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the running sums of the errors in standard units: SUMS[k][i] is the sum of the first k + 1 of row i
  var seed = 20261222 >>> 0, spare = null, SUMS = [];
  function rnd() {
    seed = (seed + 0x6D2B79F5) >>> 0;
    var r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
    return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
  }
  function normal() {
    if (spare !== null) { var z = spare; spare = null; return z; }
    var rad = Math.sqrt(-2 * Math.log(1 - rnd())), ang = 2 * Math.PI * rnd();
    spare = rad * Math.sin(ang);
    return rad * Math.cos(ang);
  }
  function extend(n) {
    while (SUMS.length < n) {
      var last = SUMS.length ? SUMS[SUMS.length - 1] : null, col = new Float64Array(M), i;
      for (i = 0; i < M; i += 1) col[i] = (last ? last[i] : 0) + normal();
      SUMS.push(col);
    }
  }
  // the 1000 means of n timings, their standard deviation and their histogram
  function means(n) {
    extend(n);
    var col = SUMS[n - 1], sum = 0, ss = 0, hist = [], i, k, q;
    for (k = 0; k < NB; k += 1) hist.push(0);
    for (i = 0; i < M; i += 1) {
      q = T + SIG * col[i] / n;
      sum += q;
      k = Math.floor((q - LO) / BIN);
      hist[Math.max(0, Math.min(NB - 1, k))] += 1;
    }
    var mean = sum / M;
    for (i = 0; i < M; i += 1) {
      q = T + SIG * col[i] / n;
      ss += (q - mean) * (q - mean);
    }
    return { sd: Math.sqrt(ss / (M - 1)), hist: hist };
  }
  // the grey dots: model(n).sd at these n, written out so that the page need not draw 256 columns at the start;
  // the checks of figure.yaml at n = 1, 4, 16, 64 and 256 hold the model to them
  var MARKS = [1, 4, 16, 64, 256];
  var MSD = [0.06922050533842072, 0.036225861836131835, 0.017770574198963454, 0.008945225538906212,
    0.00448436720402732];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.max(1, Math.min(1000, Math.round(v.n))), r = means(n), law = SIG / Math.sqrt(n);
      return { n: n, sd: r.sd, law: law, ratio: r.sd / law, hist: r.hist, say: "law" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, sg = m.law;
      // panel (a): the histogram of the means and the normal curve, on one scale of counts
      var peak = M * BIN / (sg * Math.sqrt(2 * Math.PI)), top = peak;
      for (k = 0; k < NB; k += 1) top = Math.max(top, m.hist[k]);
      function YC(c) { return YA - Math.min(c, top) / top * (YA - TA); }
      for (k = 0; k < NB; k += 1) {
        if (m.hist[k] > 0) {
          out.push('<rect class="soft" x="' + f(X(LO + k * BIN)) + '" y="' + f(YC(m.hist[k])) + '" width="' +
            f(X(LO + BIN) - X(LO)) + '" height="' + f(YA - YC(m.hist[k])) + '"/>');
        }
      }
      var pts = [];
      for (k = 0; k <= 400; k += 1) {
        var q = LO + k * (HI - LO) / 400, z = (q - T) / sg;
        pts.push(f(X(q)) + "," + f(YC(peak * Math.exp(-z * z / 2))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(ln("axis", XL - 4, YA, XR + 4, YA));
      for (k = 0; k <= 4; k += 1) {
        out.push(ln("tick", X(1.6 + k * 0.1), YA, X(1.6 + k * 0.1), YA + 4));
        out.push(tx("num", X(1.6 + k * 0.1), YA + 15, t.num(1.6 + k * 0.1, 1)));
      }
      out.push(tx("lab", 8, 16, "(a) " + (vi ? "1000 trung bình của " + it("n") + " lần bấm giờ (s)" :
        "1000 means of " + it("n") + " timings (s)"), "start"));
      out.push(tx("num", W - 8, 16, it("n") + " = " + m.n, "end"));
      // panel (b): the standard deviation of the means against n, on logarithmic axes
      out.push(ln("ref", XN(1), YS(SIG), XN(1000), YS(SIG / Math.sqrt(1000))));
      for (k = 0; k < MARKS.length; k += 1) {
        out.push('<circle class="fill-ink" cx="' + f(XN(MARKS[k])) + '" cy="' + f(YS(MSD[k])) + '" r="2.6"/>');
      }
      out.push('<circle class="dot-a" cx="' + f(XN(m.n)) + '" cy="' + f(YS(m.sd)) + '" r="3.6"/>');
      out.push(ln("axis", XL, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 6));
      var NT = [1, 10, 100, 1000], ST = [0.001, 0.01, 0.1];
      for (k = 0; k < NT.length; k += 1) {
        out.push(ln("tick", XN(NT[k]), YB, XN(NT[k]), YB + 4), tx("num", XN(NT[k]), YB + 15, String(NT[k])));
      }
      for (k = 0; k < ST.length; k += 1) {
        out.push(ln("tick", XL - 4, YS(ST[k]), XL, YS(ST[k])));
        out.push(tx("num", XL - 6, YS(ST[k]) + 3.5, t.num(ST[k], 3 - k), "end"));
      }
      out.push(tx("num", XR + 4, YB + 28, it("n"), "end"));
      out.push(tx("lab", 8, TB - 16, "(b) " + (vi ? "độ lệch chuẩn của các trung bình (s)" :
        "standard deviation of the means (s)"), "start"));
      out.push(tx("num", XN(300), YS(SIG / Math.sqrt(300)) - 10, it("σ") + "/√" + it("n"), "middle"));
      return out.join("");
    },
  };
})());
