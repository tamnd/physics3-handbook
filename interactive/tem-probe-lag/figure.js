/* T1, chapter 1, fig:tem-probe-lag. The reading of a probe that goes from its start temperature into stirred water at 80 °C:
   theta = 80 - (80 - start) exp(-t/tau) (eq:tem-lag). At the start values, 4 s, 20 °C and 26 s, the reading is 79.9 °C, as in
   the still program figs/T1/t1-01-probe-lag.py and in ex:tem-probe-lag. */
phbFigure("tem-probe-lag", (function () {
  var HOT = 80, TEND = 40, W = 380, H = 232, GX0 = 40, GX1 = 362, YB = 192, YT = 26;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the points of the curve y(x) from x = a to x = b, on the scales X and Y
  function curve(c, y, a, b, X, Y) {
    var pts = [], k, x;
    for (k = 0; k <= 100; k++) { x = a + (b - a) * k / 100; pts.push(f(X(x)) + "," + f(Y(y(x)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function X(a) { return GX0 + (GX1 - GX0) * a / TEND; }
  function Y(a) { return YB - (YB - YT) * a / 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gap = (HOT - v.th0) * Math.exp(-v.t / v.tau);
      return { th: HOT - gap, gap: gap, wait: v.tau * Math.log((HOT - v.th0) / 0.1), tau: v.tau,
        say: v.t === 0 ? "start" : gap <= 0.1 ? "ready" : "early" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function th(a) { return HOT - (HOT - v.th0) * Math.exp(-a / v.tau); }
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= TEND; k += 10) out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      for (k = 0; k <= 80; k += 20) out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      out.push(tx("lab", GX0 - 6, YT - 14, it("θ") + " (°C)", "start"), tx("lab", GX1, YB + 29, it("t") + " (s)", "end"));
      out.push(ln("alt", GX0, Y(HOT), GX1, Y(HOT)), tx("lab", GX1, Y(HOT) - 7, vi ? "nước" : "water", "end"));
      out.push(ln("ref", X(v.tau), YB, X(v.tau), Y(th(v.tau))), tx("lab", X(v.tau) + 4, YB - 6, it("t") + " = " + it("τ"), "start"));
      k = Math.min(TEND, 5 * v.tau);
      out.push(curve("path", th, 0, k, X, Y), k < TEND ? curve("path", th, k, TEND, X, Y) : "");
      out.push(circ("dot-a", X(v.t), Y(m.th), 4));
      // the label stands on the right of the dashed line when the dot is just before that line
      k = X(v.t) + 8 < X(v.tau) + 4 && X(v.t) + 54 > X(v.tau) ? X(v.tau) + 6 : Math.min(X(v.t) + 8, GX1 - 46);
      out.push(tx("lab a", k, Math.min(Y(m.th) + 17, YB - 21), t.num(m.th, 1) + " °C", "start"));
      return out.join("");
    },
  };
})());
