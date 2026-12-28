/* Q1, chapter 12, fig:wpk-sum-waves. You set the number n of plane waves, from 1 to 15, added at t = 0 with the wave
   numbers kbar + (j - (n - 1)/2) dk, j = 0 .. n - 1, and kbar = 10 dk, as in the still. Their sizes fall off from the
   middle as a triangle, w_j = min(j + 1, n - j): 1, 1 for two waves and 1, 2, 3, 2, 1 for five, as in the still. The
   weights are symmetric, so the sum is A(X) cos(20 pi X) with the real envelope A(X) = sum of w_j cos(2 pi (j - (n - 1)/2) X),
   where X = x dk/(2 pi) is the position in units of L = 2 pi/dk. The figure draws the real part and the envelope +-A,
   both divided by A(0), from X = -1.5 to 1.5, and the sizes as bars. The model gives w, the full width of the
   central burst at half the height of the envelope, in units of L: a scan from X = 0 in steps of 0.001 finds where
   A/A(0) first falls below 1/2, and bisection refines it. One wave has no burst, and w is null. */
phbFigure("wpk-sum", (function () {
  var W = 440, H = 240, X0 = 30, X1 = 310, YM = 105, AMP = 80, YA = 195;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sizes(n) {
    var w = [], j;
    for (j = 0; j < n; j += 1) w.push(Math.min(j + 1, n - j));
    return w;
  }
  function env(w, X) {
    var s = 0, c = (w.length - 1) / 2, j;
    for (j = 0; j < w.length; j += 1) s += w[j] * Math.cos(2 * Math.PI * (j - c) * X);
    return s;
  }
  function PX(X) { return X0 + (X + 1.5) / 3 * (X1 - X0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), w = sizes(n), a0 = env(w, 0), lo, hi, mid, i, X = 0;
      if (n < 2) return { n: n, w: null, say: "plane" };
      while (env(w, X) / a0 >= 0.5) X += 0.001;
      lo = X - 0.001; hi = X;
      for (i = 0; i < 60; i += 1) {
        mid = (lo + hi) / 2;
        if (env(w, mid) / a0 >= 0.5) lo = mid; else hi = mid;
      }
      return { n: n, w: lo + hi, say: n === 2 ? "beats" : "bursts" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var w = sizes(m.n), a0 = env(w, 0), wave = [], up = [], dn = [], i, X, e, top = 0, bw, bx;
      for (i = 0; i <= 2400; i += 1) {
        X = -1.5 + 3 * i / 2400;
        e = env(w, X) / a0;
        wave.push(f(PX(X)) + "," + f(YM - AMP * e * Math.cos(20 * Math.PI * X)));
        if (i % 4 === 0) { up.push(f(PX(X)) + "," + f(YM - AMP * Math.abs(e))); dn.push(f(PX(X)) + "," + f(YM + AMP * Math.abs(e))); }
      }
      // the axis of the position, in units of L = 2 pi/dk
      out.push(ln("axis", X0, YA, X1, YA));
      [-1.5, -1, -0.5, 0, 0.5, 1, 1.5].forEach(function (x) {
        out.push(ln("tick", PX(x), YA, PX(x), YA + 4), tx("num", PX(x), YA + 16, t.num(x, x % 1 === 0 ? 0 : 1).replace("-", "\u2212")));
      });
      out.push(tx("num", X1, YA + 34, it("x") + (vi ? " theo đơn vị " : " in units of ") + "2π/" + it("δk"), "end"));
      out.push(ln("muted", X0, YM, X1, YM));
      out.push('<polyline class="ref" points="' + up.join(" ") + '"/>', '<polyline class="ref" points="' + dn.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + wave.join(" ") + '"/>');
      // the sizes of the waves, against the wave number
      for (i = 0; i < w.length; i += 1) top = Math.max(top, w[i]);
      bw = Math.min(12, 88 / w.length - 2);
      out.push(ln("axis", 335, 185, 430, 185));
      for (i = 0; i < w.length; i += 1) {
        bx = 382.5 + (i - (w.length - 1) / 2) * (bw + 2);
        out.push('<rect class="fill-a" x="' + f(bx - bw / 2) + '" y="' + f(185 - 110 * w[i] / top) + '" width="' + f(bw) +
          '" height="' + f(110 * w[i] / top) + '"/>');
      }
      out.push(tx("lab", 382.5, 200, it("k")), tx("lab", 382.5, 60, vi ? "biên độ" : "sizes"));
      return out.join("");
    },
  };
})());
