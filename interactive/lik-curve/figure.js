/* F6 Chapter 2, fig:lik-curve. The likelihood of a lifetime and its interval, for a sample of decay times. The
   sliders set the number n of times and the sample. Sample 1 starts with the 20 times of the worked example of
   sec:lik-maximum, as the table prints them; its later times, and all the times of the other samples, are drawn
   from the exponential density of mean 2.197 us by inversion, t = -tau ln(1 - u), with a mulberry32 generator
   seeded with the number of the sample. The model returns the mean time, tau_hat, and the interval where ln L has
   fallen by 1/2. In x = tau/tau_hat the fall is n (ln x + 1/x - 1), so the ends solve ln x + 1/x - 1 = 1/(2n), found
   by halving the range 60 times; for the 20 times of the table this gives the 1.814 and 2.839 us of Interval in
   examples/F6/likelihood, to the rounding of the table. */
phbFigure("lik-curve", (function () {
  var W = 400, H = 300, XL = 44, XR = 388, TRUE = 2.197;
  var TABLE = [3.11, 3.79, 0.79, 1.96, 7.49, 2.17, 0.61, 0.61, 2.53, 1.10,
    0.46, 3.73, 1.82, 0.14, 2.82, 1.07, 2.98, 4.91, 2.91, 0.00];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function mulberry(a) {
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function times(n, s) {
    var r = mulberry(s), out = [], i, u;
    for (i = 0; i < n; i++) {
      u = r();
      out.push(s === 1 && i < TABLE.length ? TABLE[i] : -TRUE * Math.log(1 - u));
    }
    return out;
  }
  // the root of ln x + 1/x - 1 = c between a and b, where the left side falls from a to b or rises
  function root(c, a, b) {
    var i, m, ga = Math.log(a) + 1 / a - 1 - c;
    for (i = 0; i < 60; i++) {
      m = (a + b) / 2;
      if ((Math.log(m) + 1 / m - 1 - c > 0) === (ga > 0)) { a = m; } else { b = m; }
    }
    return (a + b) / 2;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(clamp(v.n, 1, 200)), s = Math.round(clamp(v.s, 1, 50)), t = times(n, s), sum = 0, i;
      for (i = 0; i < n; i++) sum += t[i];
      var tau = sum / n, c = 1 / (2 * n), lo = tau * root(c, 1e-6, 1), hi = tau * root(c, 1, 1e6);
      return { n: n, t: t, tau: tau, lo: lo, hi: hi, width: hi - lo, say: lo <= TRUE && TRUE <= hi ? "in" : "out" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, x, y, pts = [];
      var T0 = 0, T1 = 12, RY = 74, X0 = 0, X1 = 8, YT = 112, YB = 232, Y0 = -3, Y1 = 0.4;
      function R(x) { return XL + (x - T0) / (T1 - T0) * (XR - XL); }
      function X(x) { return XL + (x - X0) / (X1 - X0) * (XR - XL); }
      function Y(y) { return YB - (y - Y0) / (Y1 - Y0) * (YB - YT); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Các thời gian phân rã và hàm hợp lí của thời gian sống" :
        "Decay times and the likelihood of the lifetime", "start"));
      // the times, one short line each
      out.push(ln("axis", XL, RY, XR, RY));
      for (i = 0; i < m.t.length; i++) {
        x = R(Math.min(m.t[i], T1));
        out.push(ln("line", x, RY - 14, x, RY));
      }
      for (x = 0; x <= 12; x += 2) out.push(ln("tick", R(x), RY, R(x), RY + 4), tx("num", R(x), RY + 15, t.num(x, 0)));
      out.push(tx("lab", XR, RY + 28, it("t") + " (µs)", "end"));
      out.push(tx("lab", 8, 40, t.num(m.n, 0) + (vi ? " thời gian phân rã" : (m.n === 1 ? " decay time" : " decay times")), "start"));
      // the fall of ln L, with the interval where it lies above -1/2
      out.push(rect("fill-soft", X(m.lo), YT, X(Math.min(m.hi, X1)) - X(m.lo), YB - YT));
      out.push(ln("ref", XL, Y(-0.5), XR, Y(-0.5)), ln("alt", X(TRUE), YT, X(TRUE), YB));
      for (i = 0; i <= 320; i++) {
        x = X0 + 0.02 + (X1 - X0 - 0.02) * i / 320;
        y = -m.n * (Math.log(x / m.tau) + m.tau / x - 1);
        if (y >= Y0) pts.push(f(X(x)) + "," + f(Y(y)));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(X(m.tau)) + '" cy="' + f(Y(0)) + '" r="2.5"/>');
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT));
      for (x = 0; x <= 8; x += 1) out.push(ln("tick", X(x), YB, X(x), YB + 4), tx("num", X(x), YB + 15, t.num(x, 0)));
      for (y = -3; y <= 0; y += 1) {
        out.push(ln("tick", XL - 4, Y(y), XL, Y(y)), tx("num", XL - 6, Y(y) + 4, t.num(y, 0).replace("-", "\u2212"), "end"));
      }
      out.push(tx("num", XL - 6, Y(-0.5) + 4, t.num(-0.5, 1).replace("-", "\u2212"), "end"));
      out.push(tx("lab", XR, YB + 28, it("τ") + " (µs)", "end"));
      out.push(tx("lab", XL + 6, YT - 6, "ln " + it("L") + "(" + it("τ") + ") − ln " + it("L") + "(" + it("τ̂") + ")",
        "start"));
      out.push(tx("num", 8, 280, it("τ̂") + " = " + t.num(m.tau, 2) + " µs" + (vi ? ",  khoảng từ " : ",  interval from ") +
        t.num(m.lo, 2) + (vi ? " đến " : " to ") + t.num(m.hi, 2) + " µs" +
        (vi ? ";  nét đứt: τ thật = " : ";  dashed: true τ = ") + t.num(TRUE, 3) + " µs", "start"));
      return out.join("");
    },
  };
})());
