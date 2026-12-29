/* Q2, chapter 13, fig:tdp-band-decay. A state at the energy 0 beside a band of 200 levels with the distance e, each coupled with the
   strength w (both in micro-electronvolts). The levels of the whole lie one between each two neighbours: solve(w, e) finds them by
   halving, with the share of the start state in each. tau is the lifetime 1/Gamma of the golden rule and r the time of the return h/e,
   both in nanoseconds. */
phbFigure("tdp-band", (function () {
  var W = 440, HT = 250, HB = 0.6582119569, N = 200, L = 40, B = 200, A = 376, H = 160, END = 60, last = {};
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  /* the levels are even around 0, so half of them is enough */
  function solve(w, e) {
    var key = w + "/" + e, out = [], i, k, lo, hi, m, s, q, top = w * Math.sqrt(N) + 1 + N * e / 2;
    if (last.key === key) return last.out;
    for (i = 0; i < N / 2; i++) {
      lo = (i + 0.5) * e; hi = i === N / 2 - 1 ? top : lo + e;
      for (k = 0; k < 40; k++) {
        m = (lo + hi) / 2; s = m;
        for (q = 0; q < N / 2; q++) s -= 2 * w * w * m / (m * m - (q + 0.5) * (q + 0.5) * e * e);
        if (s < 0) lo = m; else hi = m;
      }
      m = (lo + hi) / 2; s = 1;
      for (q = 0.5; q < N / 2; q++) s += w * w * (1 / Math.pow(m - q * e, 2) + 1 / Math.pow(m + q * e, 2));
      out.push([m, 2 / s]);
    }
    s = 1;
    for (q = 0.5; q < N / 2; q++) s += 2 * w * w / Math.pow(q * e, 2);
    out.push([0, 1 / s]);
    last = { key: key, out: out };
    return out;
  }
  function stay(ms, t) {
    var i, s = 0;
    for (i = 0; i < ms.length; i++) s += ms[i][1] * Math.cos(ms[i][0] * t / HB);
    return s * s;
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var tau = HB * v.e / (2 * Math.PI * v.w * v.w), r = 2 * Math.PI * HB / v.e;
      return { tau: tau, r: r, say: r > 4 * tau ? "rate" : r > tau ? "early" : "none" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi", ms = solve(v.w, v.e);
      var i, x, a = [], b = [];
      function px(u) { return L + A * u / END; }
      for (i = 0; i <= 2; i++) {
        if (i) out.push(ln("grid", L, B - H * i / 2, L + A, B - H * i / 2));
        out.push(tx("num", L - 6, B - H * i / 2 + 4, t.num(i / 2, i === 1 ? 1 : 0), "end"));
      }
      out.push(ln("axis", L, B, L + A, B), ln("axis", L, B, L, B - H - 8));
      for (i = 0; i <= 6; i++) out.push(ln("tick", px(10 * i), B, px(10 * i), B + 4), tx("num", px(10 * i), B + 17, 10 * i));
      if (m.r <= END) {
        out.push('<line class="ref" stroke-dasharray="4 3" x1="' + f(px(m.r)) + '" y1="' + B + '" x2="' + f(px(m.r)) + '" y2="' + (B - H - 4) + '"/>');
        out.push(tx("lab", px(m.r) + (m.r > 40 ? -5 : 5), B - H - 8, vi ? "trở lại" : "return", m.r > 40 ? "end" : "start"));
      }
      for (i = 0; i <= 480; i++) {
        x = END * i / 480;
        a.push(f(px(x)) + "," + f(B - H * stay(ms, x)));
        b.push(f(px(x)) + "," + f(B - H * Math.exp(-x / m.tau)));
      }
      out.push('<polyline class="path" fill="none" points="' + b.join(" ") + '"/>');
      out.push('<polyline class="line" fill="none" stroke-width="2" points="' + a.join(" ") + '"/>');
      out.push(tx("lab", L, 13, vi ? "xác suất còn ở trạng thái đầu" : "probability of the start state", "start"));
      out.push(tx("lab", L + A / 2, B + 36, vi ? "thời gian, tính bằng nanô giây" : "time in nanoseconds"));
      return out.join("");
    },
  };
})());
