/* T1, chapter 14, fig:stt-macrostates. The chance of each share of heads for N fair coins, eq:stt-binomial and
   eq:stt-chance. The bars are scaled to the highest one, as in the still figure, which shows 4, 20 and 100 coins. The
   dark bars are the shares from 0.4 to 0.6, and the readout adds them up. The dashed curve is the bell curve of
   eq:stt-bell with the width of eq:stt-width. */
phbFigure("stt-coins", (function () {
  var W = 380, H = 240, X0 = 46, X1 = 350, Y0 = 200, Y1 = 28;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function bar(c, x, y, w) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(Y0 - y) + '"/>';
  }
  // the chances of 0 to N heads, by the ratio (N - n)/(n + 1) from one to the next, started at the peak
  function chances(N) {
    var top = Math.floor(N / 2), p = [], sum = 0, n;
    p[top] = 1;
    for (n = top; n < N; n++) p[n + 1] = p[n] * (N - n) / (n + 1);
    for (n = top; n > 0; n--) p[n - 1] = p[n] * n / (N - n + 1);
    for (n = 0; n <= N; n++) sum += p[n];
    return p.map(function (x) { return x / sum; });
  }
  function near(n, N) { return 5 * n >= 2 * N && 5 * n <= 3 * N; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = chances(v.n), mid = 0;
      p.forEach(function (x, n) { if (near(n, v.n)) mid += x; });
      return { top: p[Math.floor(v.n / 2)], w: 50 / Math.sqrt(v.n), mid: 100 * mid,
        say: v.n < 10 ? "few" : v.n < 60 ? "some" : v.n < 400 ? "many" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", N = v.n, p = chances(N), k, x, y, pts = [];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(s) { return X0 + (X1 - X0) * (s + 0.13) / 1.26; }
      function sy(q) { return Y0 - (Y0 - Y1) * q / m.top; }
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (s) {
        out.push(ln("grid", sx(s), Y0, sx(s), Y1), tx("num", sx(s), Y0 + 15, t.num(s, 1)));
      });
      [0, 0.5, 1].forEach(function (q) {
        out.push(ln("tick", X0 - 4, Y0 - (Y0 - Y1) * q, X0, Y0 - (Y0 - Y1) * q),
          tx("num", X0 - 6, Y0 - (Y0 - Y1) * q + 3.5, t.num(q * m.top, m.top < 0.1 ? 3 : 2), "end"));
      });
      var w = Math.max(0.8 * (sx(1 / N) - sx(0)), 0.6);
      p.forEach(function (q, n) {
        if (q > 0.002 * m.top) out.push(bar(near(n, N) ? "fill-a" : "soft", sx(n / N) - w / 2, sy(q), w));
      });
      for (k = 0; k <= 200; k++) {
        x = k / 200; y = m.top * Math.exp(-2 * N * (x - 0.5) * (x - 0.5));
        pts.push((k ? "L" : "M") + f(sx(x)) + " " + f(sy(y)));
      }
      out.push('<path class="alt" d="' + pts.join("") + '"/>');
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      out.push(tx("lab", X0 - 20, 13, vi ? "xác suất" : "chance", "start"),
        tx("lab", X1 + 8, Y0 + 30, vi ? "tỉ lệ mặt ngửa" : "share of heads", "end"));
      return out.join("");
    },
  };
})());
