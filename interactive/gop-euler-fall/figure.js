/* Chapter 1, fig:gop-euler-steps. The Euler steps of a drop from rest against the exact fall. The sliders set the
   time step dt and the height h. The model repeats Land of examples/F5/fall/fall.go: from t = 0, y = h, v = 0 the
   step is y <- y + v dt, v <- v - g dt with g = 9.80665 m/s^2, the old velocity moving the ball (eq:gop-euler), and
   the landing t_L is where the last straight piece crosses y = 0. The exact time is T = sqrt(2h/g) (eq:gop-fall).
   The figure draws y against t: the parabola h - g t^2/2 (accent), the broken line of the Euler states (ink), and
   the two landings on the time axis. The axes follow h and t_L, so every line stays inside the panel. */
phbFigure("gop-euler-fall", (function () {
  var W = 400, H = 300, XL = 50, XR = 370, YT = 40, YB = 206, G = 9.80665;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function step(span, n, choices) {
    for (var i = 0; i < choices.length; i++) { if (span / choices[i] <= n) return choices[i]; }
    return choices[choices.length - 1];
  }
  // the Euler states above the ground and the landing, as Land and Path in fall.go
  function euler(h, dt) {
    var t = 0, y = h, v = 0, s = [[0, h]], nxt;
    for (;;) {
      nxt = y + v * dt;
      if (nxt <= 0) return { s: s, tl: t - y / v };
      t = t + dt; y = nxt; v = v - G * dt;
      s.push([t, y]);
    }
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dt = clamp(v.dt, 0.01, 0.5), h = clamp(v.h, 1, 50), T = Math.sqrt(2 * h / G), r = euler(h, dt);
      return { dt: dt, h: h, T: T, tl: r.tl, e: r.tl - T, r: (r.tl - T) / dt, n: r.s.length, s: r.s,
        say: r.s.length < 10 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, p, cv = [], ev = [];
      var ts = step(m.tl * 1.1, 6, [0.1, 0.2, 0.25, 0.5, 1]), t1 = Math.ceil(m.tl * 1.1 / ts) * ts;
      var ys = step(m.h, 5, [0.2, 0.5, 1, 2, 5, 10, 20]), y1 = m.h * 1.08;
      function X(x) { return XL + x / t1 * (XR - XL); }
      function Y(y) { return YB - y / y1 * (YB - YT); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, (vi ? "Các bước Euler của vật rơi từ độ cao " : "Euler steps of a drop from the height ") +
        it("h") + (vi ? ", và chuyển động rơi chính xác" : ", and the exact fall"), "start"));
      for (i = 0; i <= 120; i++) {
        p = m.T * i / 120;
        cv.push(f(X(p)) + "," + f(Y(Math.max(m.h - G * p * p / 2, 0))));
      }
      for (i = 0; i < m.s.length; i++) ev.push(f(X(m.s[i][0])) + "," + f(Y(m.s[i][1])));
      ev.push(f(X(m.tl)) + "," + f(Y(0)));
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT));
      for (p = 0; p <= t1 + 1e-9; p += ts) {
        out.push(ln("tick", X(p), YB, X(p), YB + 4), tx("num", X(p), YB + 15, t.num(p, ts < 0.5 ? 2 : 1)));
      }
      for (p = 0; p <= m.h + 1e-9; p += ys) {
        out.push(ln("tick", XL - 4, Y(p), XL, Y(p)), tx("num", XL - 6, Y(p) + 4, t.num(p, ys < 1 ? 1 : 0), "end"));
      }
      out.push(tx("lab", XR + 4, YB + 4, it("t") + " (s)", "start"));
      out.push(tx("lab", XL, YT - 9, it("y") + " (m)", "middle"));
      out.push('<polyline class="path" points="' + cv.join(" ") + '"/>');
      out.push('<polyline class="line" points="' + ev.join(" ") + '"/>');
      if (m.s.length <= 60) {
        for (i = 0; i < m.s.length; i++) {
          out.push('<circle class="dot" cx="' + f(X(m.s[i][0])) + '" cy="' + f(Y(m.s[i][1])) + '" r="2.2"/>');
        }
      }
      out.push('<circle class="dot-a" cx="' + f(X(m.T)) + '" cy="' + f(Y(0)) + '" r="3"/>');
      out.push('<circle class="dot" cx="' + f(X(m.tl)) + '" cy="' + f(Y(0)) + '" r="3"/>');
      out.push(tx("lab", X(m.T) - 16, YB - 7, it("T"), "end"));
      out.push(tx("lab", X(m.tl) + 4, YB - 7, it("t") + sub("L"), "start"));
      out.push(ln("path", XR - 96, YT + 6, XR - 76, YT + 6), tx("lab", XR - 70, YT + 10, vi ? "chính xác" : "exact", "start"));
      out.push(ln("line", XR - 96, YT + 24, XR - 76, YT + 24),
        tx("lab", XR - 70, YT + 28, vi ? "các bước Euler" : "Euler steps", "start"));
      out.push(tx("num", 8, 240, it("h") + " = " + t.num(m.h, 0) + " m,  Δ" + it("t") + " = " + t.num(m.dt, 2) +
        " s,  " + t.num(m.n, 0) + (vi ? " đoạn thẳng" : " straight pieces"), "start"));
      out.push(tx("num", 8, 258, it("T") + " = " + t.num(m.T, 6) + " s,  " + it("t") + sub("L") + " = " +
        t.num(m.tl, 6) + " s", "start"));
      out.push(tx("num", 8, 276, it("e") + " = " + it("t") + sub("L") + " − " + it("T") + " = " + t.num(m.e, 6) +
        " s,  " + it("e") + "/Δ" + it("t") + " = " + t.num(m.r, 4), "start"));
      return out.join("");
    },
  };
})());
