/* F2, chapter 3, fig:rep-opening. Hand timings of one swing of a pendulum, simulated readings. The first twenty are
   the twenty timings of the text (1.76 s to 1.91 s, mean 1.7965 s); the rest come from a seeded generator
   (mulberry32, seed 20261222, Box-Muller), as a timing T + e_stop - e_start with T = 1.7952 s, the period from the
   phone, and two independent click errors of standard deviation 0.05 s, rounded to 0.01 s. The same timings on every
   page. The reader sets how many timings have been taken, n. (a) The n timings as a dot plot, stacked in steps of
   0.01 s, with their mean. (b) The running mean of the first k timings against k, with the band of +-s/sqrt(k):
   the mean settles and its band narrows, while the spread of panel (a) does not. The still picture is
   figs/F2/f2-03-opening.py. */
phbFigure("more-readings", (function () {
  var W = 360, H = 306, N = 500, T = 1.7952, SC = 0.05;
  var FIRST = [1.76, 1.74, 1.75, 1.81, 1.59, 1.88, 1.78, 1.86, 1.77, 1.80,
    1.77, 1.91, 1.84, 1.91, 1.83, 1.80, 1.80, 1.73, 1.85, 1.75];
  var XL = 44, XR = 340, LO = 1.5, HI = 2.1;          // panel (a): the axis of the timings
  var YA = 128, TA = 34;                              // panel (a): the base line and the top of the stacks
  var YB = 270, TB = 170, BLO = 1.7, BHI = 1.9;        // panel (b): the axis of the running mean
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
  // the timings, and the running sums of the timings and of their squares about T
  var q = FIRST.slice(), s1 = [0], s2 = [0];
  (function () {
    var s = 20261222 >>> 0;
    function rnd() {
      s = (s + 0x6D2B79F5) >>> 0;
      var r = Math.imul(s ^ (s >>> 15), 1 | s);
      r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    }
    function gauss() {
      return Math.sqrt(-2 * Math.log(1 - rnd())) * Math.cos(2 * Math.PI * rnd());
    }
    while (q.length < N) q.push(Math.round((T + SC * (gauss() - gauss())) * 100) / 100);
    for (var i = 0; i < N; i += 1) {
      s1.push(s1[i] + (q[i] - T));
      s2.push(s2[i] + (q[i] - T) * (q[i] - T));
    }
  })();
  function stats(k) {
    var d = s1[k] / k, v = k > 1 ? Math.max(0, (s2[k] - k * d * d) / (k - 1)) : 0;
    return { mean: T + d, s: Math.sqrt(v) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.max(2, Math.min(N, Math.round(v.n))), st = stats(n);
      return { n: n, mean: st.mean, s: st.s, sem: st.s / Math.sqrt(n), say: "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, k, n = m.n;
      // panel (a): the dot plot of the n timings
      var count = {}, top = 1;
      for (i = 0; i < n; i += 1) {
        k = Math.round(q[i] * 100);
        count[k] = (count[k] || 0) + 1;
        top = Math.max(top, count[k]);
      }
      var dy = Math.min(7, (YA - TA) / top), r = Math.max(1.2, Math.min(2.4, dy * 0.45));
      var seen = {};
      for (i = 0; i < n; i += 1) {
        k = Math.round(q[i] * 100);
        seen[k] = (seen[k] || 0) + 1;
        out.push('<circle class="dot" cx="' + f(X(k / 100)) + '" cy="' + f(YA - (seen[k] - 0.5) * dy) + '" r="' +
          f(r) + '"/>');
      }
      out.push(ln("axis", XL - 4, YA, XR + 4, YA));
      for (k = 0; k <= 6; k += 1) {
        out.push(ln("tick", X(LO + k * 0.1), YA, X(LO + k * 0.1), YA + 4));
        out.push(tx("num", X(LO + k * 0.1), YA + 15, t.num(LO + k * 0.1, 1)));
      }
      out.push(ln("ref", X(T), TA - 6, X(T), YA));
      out.push('<line class="path" x1="' + f(X(m.mean)) + '" y1="' + f(TA - 6) + '" x2="' + f(X(m.mean)) + '" y2="' +
        YA + '"/>');
      out.push(tx("lab", 8, 16, "(a) " + (vi ? "các lần bấm giờ (s)" : "the timings (s)"), "start"));
      out.push(tx("lab a", X(m.mean) + 4, TA + 2, (vi ? "trung bình" : "mean"), "start"));
      out.push(tx("num", W - 8, 16, it("n") + " = " + n, "end"));
      // panel (b): the running mean of the first k timings, with its band of +-s/sqrt(k)
      var KM = n <= 20 ? 20 : n <= 50 ? 50 : n <= 100 ? 100 : n <= 200 ? 200 : 500;
      function XK(j) { return XL + j / KM * (XR - XL); }
      function YM(x) { return YB - (Math.max(BLO, Math.min(BHI, x)) - BLO) / (BHI - BLO) * (YB - TB); }
      var up = [], dn = [], mid = [];
      for (k = 1; k <= n; k += 1) {
        var st = stats(k);
        mid.push(f(XK(k)) + "," + f(YM(st.mean)));
        if (k >= 2) {
          up.push(f(XK(k)) + "," + f(YM(st.mean + st.s / Math.sqrt(k))));
          dn.unshift(f(XK(k)) + "," + f(YM(st.mean - st.s / Math.sqrt(k))));
        }
      }
      out.push('<polygon class="fill-soft" points="' + up.concat(dn).join(" ") + '"/>');
      out.push(ln("ref", XL, YM(T), XR, YM(T)));
      out.push('<polyline class="path" points="' + mid.join(" ") + '"/>');
      out.push(ln("axis", XL, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 4));
      for (k = 0; k <= 4; k += 1) {
        var y = BLO + k * 0.05;
        out.push(ln("tick", XL - 4, YM(y), XL, YM(y)), tx("num", XL - 6, YM(y) + 3.5, t.num(y, 2), "end"));
      }
      for (k = 0; k <= 5; k += 1) {
        out.push(ln("tick", XK(k * KM / 5), YB, XK(k * KM / 5), YB + 4));
        out.push(tx("num", XK(k * KM / 5), YB + 15, String(k * KM / 5)));
      }
      var band = ", ± " + it("s") + "/√" + it("k");
      out.push(tx("lab", 8, TB - 16, "(b) " + (vi ? "trung bình của " + it("k") + " lần đầu" :
        "mean of the first " + it("k")) + band, "start"));
      out.push(tx("num", XR, YB + 28, it("k"), "end"));
      out.push(tx("num", XR - 2, YM(T) - 4, vi ? "chu kì từ điện thoại" : "period from the phone", "end"));
      return out.join("");
    },
  };
})());
