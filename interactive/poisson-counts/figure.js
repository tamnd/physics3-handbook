/* F2, chapter 4, fig:dis-poisson-means. Counts of independent events in equal intervals, simulated, not measured.
   One seeded generator (mulberry32, seed 20261222) makes, once, the times of a steady stream of independent events at
   50 events per interval over 2000 intervals: each gap is an exponential waiting time -ln(1 - u)/50, and each event
   gets a second uniform number r. For the mean count mu per interval that the reader sets (0.5 to 50), an event is
   kept when r < mu/50. Keeping each event of such a stream with a fixed probability, independently, gives again a
   steady stream of independent events, now at mu per interval, so the counts follow the Poisson distribution of mean
   mu; the Poisson law is not used to make them. A larger mu keeps the same events and adds others, and the values are
   the same on every page. The reader also sets the number n of intervals, the first n of the 2000.
   (a) The first ten intervals on a time line: each kept event is a short stroke, with the count of each interval
   above it. (b) The fraction of the n intervals with each count k, as bars, and the Poisson probabilities
   P(k) = mu^k exp(-mu)/k!, computed from the formula, as dots. The readout gives the mean of the n counts, their
   variance s^2 (divisor n - 1), the ratio s^2/mean, which is near 1 within about sqrt(2/n), and sqrt(mean), the
   standard deviation that the Poisson law predicts. The words call the shape skewed for mu < 5, still a little skewed
   for 5 <= mu < 20 (the skewness of the Poisson distribution is 1/sqrt(mu)), and close to a bell from mu = 20.
   The still picture is figs/F2/f2-04-poisson-means.py, which shows the Poisson probabilities for means of 1, 4 and 20. */
phbFigure("poisson-counts", (function () {
  var W = 360, H = 306, RATE = 50, NI = 2000;
  var XL = 44, XR = 344;
  var YA = 70, TA = 46;                  // panel (a): the time line and the top of the strokes
  var YB = 268, TB = 130;                // panel (b): the bars
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the stream of events at 50 per interval: the times and the numbers r that decide which are kept
  var CAP = 101500, TIME = new Float64Array(CAP), R = new Float64Array(CAP), NE = 0;
  (function () {
    var seed = 20261222 >>> 0, time = 0;
    function rnd() {
      seed = (seed + 0x6D2B79F5) >>> 0;
      var r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    }
    while (NE < CAP) {
      time += -Math.log(1 - rnd()) / RATE;
      if (time >= NI) break;
      TIME[NE] = time;
      R[NE] = rnd();
      NE += 1;
    }
  })();
  // a step of the axis of counts with at most about eight steps up to top
  function kstep(top) {
    var S = [1, 2, 5, 10, 20], k;
    for (k = 0; k < S.length; k += 1) if (top / S[k] <= 8.5) return S[k];
    return 50;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mu = Math.max(0.5, Math.min(50, Math.round(v.mu * 10) / 10));
      var n = Math.max(20, Math.min(NI, Math.round(v.n / 20) * 20));
      var p = mu / RATE, counts = new Int32Array(n), i, k;
      for (i = 0; i < NE && TIME[i] < n; i += 1) if (R[i] < p) counts[Math.floor(TIME[i])] += 1;
      var sum = 0, ss = 0, kmax = 0;
      for (i = 0; i < n; i += 1) {
        sum += counts[i];
        kmax = Math.max(kmax, counts[i]);
      }
      var mean = sum / n;
      for (i = 0; i < n; i += 1) ss += (counts[i] - mean) * (counts[i] - mean);
      var vr = ss / (n - 1), K = Math.max(8, kmax, Math.ceil(mu + 4.5 * Math.sqrt(mu) + 2));
      var frac = [], prob = [], pk = Math.exp(-mu);
      for (k = 0; k <= K; k += 1) {
        frac.push(0);
        prob.push(pk);
        pk *= mu / (k + 1);
      }
      for (i = 0; i < n; i += 1) frac[counts[i]] += 1 / n;
      return { mu: mu, n: n, mean: mean, variance: vr, ratio: vr / mean, root: Math.sqrt(mean), K: K, frac: frac,
        prob: prob, first: Array.prototype.slice.call(counts, 0, 10), spread: Math.sqrt(2 / (n - 1)),
        say: mu < 5 ? "skew" : mu < 20 ? "mid" : "bell" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, i, p = m.mu / RATE, dx = (XR - XL) / 10;
      // panel (a): the first ten intervals on a time line
      out.push(tx("lab", 8, 16, "(a) " + (vi ? "10 khoảng đầu tiên: các sự kiện mô phỏng và số đếm" :
        "the first 10 intervals: simulated events and counts"), "start"));
      for (i = 0; i < NE && TIME[i] < 10; i += 1) {
        if (R[i] < p) {
          var xe = XL + TIME[i] * dx;
          out.push(ln("muted", xe, YA, xe, TA));
        }
      }
      out.push(ln("axis", XL, YA, XR, YA));
      for (k = 0; k <= 10; k += 1) out.push(ln("tick", XL + k * dx, YA - 14, XL + k * dx, YA + 4));
      for (k = 0; k < 10; k += 1) out.push(tx("num", XL + (k + 0.5) * dx, TA - 6, String(m.first[k])));
      out.push(tx("num", XL - 6, YA + 3.5, vi ? "thời gian" : "time", "end"));
      // panel (b): the fractions of the intervals and the Poisson probabilities
      var top = 0;
      for (k = 0; k <= m.K; k += 1) top = Math.max(top, m.frac[k], m.prob[k]);
      var ys = top > 0.5 ? 0.2 : top > 0.2 ? 0.1 : top > 0.1 ? 0.05 : 0.02, ymax = Math.ceil(top * 1.08 / ys) * ys;
      function Y(q) { return YB - q / ymax * (YB - TB); }
      function X(kk) { return XL + (kk + 0.5) / (m.K + 1) * (XR - XL); }
      var bw = Math.min(24, 0.8 * (XR - XL) / (m.K + 1)), r = Math.max(1.6, Math.min(3.2, bw / 2.4));
      for (k = 0; k <= m.K; k += 1) {
        if (m.frac[k] > 0) {
          out.push('<rect class="soft" x="' + f(X(k) - bw / 2) + '" y="' + f(Y(m.frac[k])) + '" width="' + f(bw) +
            '" height="' + f(YB - Y(m.frac[k])) + '"/>');
        }
      }
      for (k = 0; k <= m.K; k += 1) {
        if (Y(m.prob[k]) < YB - 0.5) {
          out.push('<circle class="dot" cx="' + f(X(k)) + '" cy="' + f(Y(m.prob[k])) + '" r="' + f(r) + '"/>');
        }
      }
      out.push(ln("axis", XL - 4, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 8));
      var ks = kstep(m.K);
      for (k = 0; k <= m.K; k += ks) out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, String(k)));
      for (k = 0; k * ys <= ymax + 1e-9; k += 1) {
        out.push(ln("tick", XL - 4, Y(k * ys), XL, Y(k * ys)));
        out.push(tx("num", XL - 6, Y(k * ys) + 3.5, t.num(k * ys, ys < 0.1 ? 2 : 1), "end"));
      }
      out.push(tx("num", XR + 4, YB + 30, (vi ? "số đếm trong một khoảng, " : "count in one interval, ") + it("k"),
        "end"));
      out.push(tx("lab", 8, TB - 30, "(b) " + (vi ? "tỉ lệ số khoảng có số đếm " + it("k") + ", " + m.n + " khoảng" :
        "fraction of the " + m.n + " intervals with the count " + it("k")), "start"));
      // the key, on its own line under the title: a bar for the simulated fractions, a dot for the probabilities
      out.push('<rect class="soft" x="' + f(XL) + '" y="' + f(TB - 18) + '" width="8" height="8"/>');
      out.push(tx("num", XL + 12, TB - 10, vi ? "mô phỏng" : "simulated", "start"));
      out.push('<circle class="dot" cx="' + f(XL + 104) + '" cy="' + f(TB - 14) + '" r="3"/>');
      out.push(tx("num", XL + 112, TB - 10, (vi ? "phân bố Poisson, " : "Poisson probability, ") + it("μ") + " = " +
        t.num(m.mu, 1), "start"));
      return out.join("");
    },
  };
})());
