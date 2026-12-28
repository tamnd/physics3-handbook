/* Chapter 3, fig:rts-newton. Newton's method on f(x) = x^3 - 2x + 2 from a start x0 set by the slider, from -2.3 to
   2 (sec:rts-newton). The model repeats Newton of examples/F5/roots: the step x - f(x)/f'(x) until a step is no
   larger than 1e-12, at most 50 steps, and a stop at a zero slope. The upper panel draws the curve, the dashed
   tangents of the first eight steps from (x_n, f(x_n)) to the axis at x_{n+1}, and the dotted lines that run
   from there to the curve. A tangent whose step leaves the panel is drawn to the edge, and a line below
   gives that guess; the steps after it are not drawn. The band below the axis shades the starts,
   one for each column of the band, from which the method does not reach the root in 50 steps: an interval around 0
   and many thin bands on both sides of it, from -0.81 to 1.91, all of which lead into the cycle of 0 and 1. */
phbFigure("rts-newton", (function () {
  var W = 400, H = 330, XL = 40, XR = 380, YT = 30, YB = 214, X0 = -2.3, X1 = 2, Y0 = -6, Y1 = 6, TOL = 1e-12;
  var BT = 238, BH = 10, COLS = 340, band = null;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200a</tspan>'; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function fx(x) { return x * x * x - 2 * x + 2; }
  function dfx(x) { return 3 * x * x - 2; }
  function X(x) { return XL + (x - X0) / (X1 - X0) * (XR - XL); }
  function Y(y) { return YB - (y - Y0) / (Y1 - Y0) * (YB - YT); }
  // Newton as in roots.go: the guesses, the number of steps and whether the tolerance was met
  function newton(x) {
    var xs = [x], n, d, dx;
    for (n = 1; n <= 50; n++) {
      d = dfx(x);
      if (d === 0) return { xs: xs, n: n - 1, ok: false };
      dx = fx(x) / d;
      x -= dx;
      xs.push(x);
      if (Math.abs(dx) <= TOL) return { xs: xs, n: n, ok: true };
    }
    return { xs: xs, n: 50, ok: false };
  }
  // the runs of failing starts across the band, as pairs of columns, computed once
  function failing() {
    var runs = [], i, s = -1, bad;
    for (i = 0; i <= COLS; i++) {
      bad = i < COLS && !newton(X0 + (i + 0.5) / COLS * (X1 - X0)).ok;
      if (bad && s < 0) s = i;
      if (!bad && s >= 0) { runs.push([s, i]); s = -1; }
    }
    return runs;
  }
  function inside(x, y) { return x >= X0 && x <= X1 && y >= Y0 && y <= Y1; }
  // the point where the segment from (a, ya), inside the panel, to (b, yb) leaves it
  function edge(a, ya, b, yb) {
    var s = 1, dx = b - a, dy = yb - ya;
    if (b > X1) s = Math.min(s, (X1 - a) / dx);
    if (b < X0) s = Math.min(s, (X0 - a) / dx);
    if (yb > Y1) s = Math.min(s, (Y1 - ya) / dy);
    if (yb < Y0) s = Math.min(s, (Y0 - ya) / dy);
    return [a + s * dx, ya + s * dy];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x0 = clamp(Number(v.x0), X0, X1), r = newton(x0), x = r.xs[r.xs.length - 1];
      return { x0: x0, xs: r.xs, n: r.n, x: x, say: !r.ok ? "cycle" : r.n <= 8 ? "root" : "slow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, pts = [], x, y, a, b, k, e, off = -1;
      function sn(z, d) { return (z < 0 ? "\u2212" : "") + t.num(Math.abs(z), d); }
      if (band === null) band = failing();
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, (vi ? "Phương pháp Newton với " : "Newton's method on ") + it("f") + "(" + it("x") +
        ") = " + it("x") + sup("3") + " \u2212 2" + it("x") + " + 2", "start"));
      // the axes: the line f = 0 across the panel, and a scale of x below it
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT - 4), ln("ref", XL, Y(0), XR, Y(0)));
      [-2, -1, 0, 1, 2].forEach(function (u) {
        out.push(ln("tick", X(u), YB, X(u), YB + 4), tx("num", X(u), YB + 15, sn(u, 0)));
      });
      [-6, 0, 6].forEach(function (u) {
        out.push(ln("tick", XL - 4, Y(u), XL, Y(u)), tx("num", XL - 6, Y(u) + 4, sn(u, 0), "end"));
      });
      out.push(tx("lab", XR + 6, YB + 4, it("x"), "start"), tx("lab", XL + 6, YT + 2, it("f"), "start"));
      // the curve, where it lies in the panel
      for (i = 0; i <= 240; i++) {
        x = X0 + (X1 - X0) * i / 240; y = fx(x);
        if (y >= Y0 && y <= Y1) pts.push(f(X(x)) + "," + f(Y(y)));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the first eight steps
      for (k = 0; k < Math.min(8, m.xs.length - 1); k++) {
        a = m.xs[k]; b = m.xs[k + 1];
        if (!inside(a, fx(a))) break;
        if (!inside(b, 0)) {
          e = edge(a, fx(a), b, 0);
          out.push(ln("alt", X(a), Y(fx(a)), X(e[0]), Y(e[1])));
          off = k + 1;
          break;
        }
        out.push(ln("alt", X(a), Y(fx(a)), X(b), Y(0)));
        if (inside(b, fx(b))) out.push(ln("ref", X(b), Y(0), X(b), Y(fx(b))));
        out.push('<circle class="dot" cx="' + f(X(b)) + '" cy="' + f(Y(0)) + '" r="2.4"/>');
      }
      if (inside(m.x0, fx(m.x0))) {
        out.push(ln("ref", X(m.x0), Y(0), X(m.x0), Y(fx(m.x0))));
        out.push('<circle class="dot-a" cx="' + f(X(m.x0)) + '" cy="' + f(Y(fx(m.x0))) + '" r="3.6"/>');
      }
      out.push(tx("num", X(-1.769292) + 6, Y(0) + 14, vi ? "nghiệm" : "root", "start"));
      // the band of the starts that fail, with the start marked on it
      band.forEach(function (r) {
        out.push('<rect class="fill-soft" x="' + f(XL + r[0] / COLS * (XR - XL)) + '" y="' + BT + '" width="' +
          f(Math.max(1, (r[1] - r[0]) / COLS * (XR - XL))) + '" height="' + BH + '"/>');
      });
      out.push('<rect class="muted" x="' + XL + '" y="' + BT + '" width="' + (XR - XL) + '" height="' + BH + '"/>');
      out.push(ln("line", X(m.x0), BT - 4, X(m.x0), BT + BH + 4));
      out.push(tx("num", XL, BT + BH + 13, vi ? "Tô màu: các điểm xuất phát mà phương pháp không bao giờ tới nghiệm" :
        "Shaded: the starts from which the method never reaches the root", "start"));
      // the numbers
      out.push(tx("num", 8, 285, it("x") + sub("0") + " = " + sn(m.x0, 2) + (vi ? "; sau " : "; after ") +
        t.num(m.n, 0) + (vi ? " bước, " : " steps, ") + it("x") + " = " + sn(m.x, 6), "start"));
      out.push(tx("num", 8, 302, m.say === "cycle" ? (vi ? "Không hội tụ sau 50 bước." :
        "No convergence in 50 steps.") : (vi ? "Đã tới nghiệm " : "The root ") + sn(-1.769292, 6) +
        (vi ? "." : " is reached."),
        "start"));
      if (off > 0) {
        b = m.xs[off];
        out.push(tx("num", 8, 319, (vi ? "Giá trị đoán " : "The guess ") + it("x") + sub(t.num(off, 0)) + " = " +
          sn(b, Math.abs(b) < 10 ? 2 : 1) + (vi ? " nằm ngoài hình vẽ." : " is off the picture."), "start"));
      }
      return out.join("");
    },
  };
})());
