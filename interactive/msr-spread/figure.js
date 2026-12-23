/* S14, chapter 1, fig:msr-dot-plot (sec:msr-how-sure). A dot plot of simulated hand times of one 100 m run, as in the
   still figs/S14/s14-01-dot-plot.py. The reader sets how many times are shown, from 1 to 40. The first 20 are
   RUN_TIMES of figs/S14/_s14_01.py, the times of the still and the text. The next 20 are more simulated times, made
   with python3 random.seed(14) and random.gauss(14.375, 0.07), kept between 14.22 s and 14.58 s and rounded to 0.01 s.
   Dots with the same value stack; the last time added has a ring. The dashed accent line is the mean and the bracket
   above the dots is the range. Under the axis, the accent bar is the result, the mean plus or minus half the range, and the text
   under it gives the result with the uncertainty rounded to one significant figure and the mean to the same place. */
phbFigure("msr-spread", (function () {
  var TIMES = [14.37, 14.29, 14.41, 14.33, 14.46, 14.35, 14.30, 14.52, 14.38, 14.27,
    14.42, 14.36, 14.31, 14.44, 14.39, 14.34, 14.48, 14.32, 14.40, 14.36,
    14.46, 14.44, 14.28, 14.24, 14.37, 14.43, 14.36, 14.27, 14.34, 14.48,
    14.28, 14.45, 14.41, 14.41, 14.43, 14.34, 14.37, 14.50, 14.35, 14.35];
  var W = 600, H = 178, LO = 14.20, HI = 14.60, X0 = 40, U = 1300, AY = 112, STEP = 9, R = 3.5;
  function X(t) { return X0 + (t - LO) * U; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function poly(c, p) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  function dec(x, d, vi) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
  // the uncertainty u rounded to one significant figure, and its number of decimals
  function one(u) {
    var d = -Math.floor(Math.log10(u)), r = Math.round(u * Math.pow(10, d)) / Math.pow(10, d);
    if (r >= Math.pow(10, 1 - d) - 1e-12) d -= 1;
    return { u: Math.round(u * Math.pow(10, d)) / Math.pow(10, d), d: Math.max(0, d) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.N), a = TIMES.slice(0, n), s = 0, i, lo = a[0], hi = a[0];
      for (i = 0; i < n; i++) { s += a[i]; lo = Math.min(lo, a[i]); hi = Math.max(hi, a[i]); }
      var mean = s / n, range = hi - lo, u = range / 2, say;
      if (n === 1) say = "one";
      else if (n < 5) say = "few";
      else if (n === 20) say = "example";
      else if (n < 20) say = "set";
      else say = "many";
      return { N: n, mean: mean, range: range, u: u, lo: lo, hi: hi, last: a[n - 1], say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, k;
      // the axis, a tick every 0.01 s and a value every 0.05 s
      out.push(ln("axis", X0 - 10, AY, X(HI) + 12, AY), poly("fill-ink", [[X(HI) + 18, AY], [X(HI) + 10, AY - 3.5], [X(HI) + 10, AY + 3.5]]));
      out.push(tx("lab", X(HI) + 20, AY + 4, '<tspan class="it">t</tspan> (s)'));
      for (k = 0; k <= 40; k++) {
        var tk = LO + k * 0.01, major = k % 5 === 0;
        out.push(ln(major ? "axis" : "tick", X(tk), AY, X(tk), AY + (major ? 5 : 3)));
        if (major) out.push(tx("num", X(tk), AY + 17, dec(tk, 2, vi), "middle"));
      }
      // the dots, stacked by value; the last one added has a ring
      var count = {}, top = AY, lastY = AY;
      for (i = 0; i < m.N; i++) {
        var key = Math.round(TIMES[i] * 100), h = count[key] || 0, y = AY - 7 - h * STEP;
        count[key] = h + 1;
        top = Math.min(top, y);
        out.push(circ("dot-a", X(TIMES[i]), y, R));
        if (i === m.N - 1) lastY = y;
      }
      out.push(circ("line", X(m.last), lastY, R + 3, ' style="fill:none"'));
      // the mean, and the range as a bracket above the dots
      var ym = top - 14;
      out.push(ln("ref", X(m.mean), AY, X(m.mean), ym), tx("lab a", X(m.mean) + 4, ym + 2, vi ? "trung bình" : "mean"));
      if (m.N > 1) {
        var yb = top - 24;
        out.push(ln("line", X(m.lo), yb, X(m.hi), yb), ln("line", X(m.lo), yb, X(m.lo), yb + 5), ln("line", X(m.hi), yb, X(m.hi), yb + 5));
        out.push(tx("lab", (X(m.lo) + X(m.hi)) / 2, yb - 5, vi ? "khoảng biến thiên" : "range", "middle"));
        // the mean plus or minus half the range, under the axis
        var o = one(m.u), mr = Number(m.mean.toFixed(o.d)), b0 = X(mr - o.u), b1 = X(mr + o.u);
        out.push(ln("path", b0, AY + 32, b1, AY + 32), ln("path", b0, AY + 27, b0, AY + 37), ln("path", b1, AY + 27, b1, AY + 37));
        out.push(tx("lab a", W / 2, AY + 58, '<tspan class="it">t</tspan> = ' + dec(m.mean, o.d, vi) + " s \u00b1 " + dec(o.u, o.d, vi) + " s",
          "middle", ' style="font-size:14px"'));
      } else {
        out.push(tx("lab a", W / 2, AY + 58, '<tspan class="it">t</tspan> = ' + dec(m.mean, 2, vi) + " s, " +
          (vi ? "chưa có khoảng biến thiên" : "no range yet"), "middle", ' style="font-size:14px"'));
      }
      return out.join("");
    }
  };
})());
