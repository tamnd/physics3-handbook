/* M2, chapter 7, fig:trw-energy-harmonic. The harmonic wave y = A cos(omega t - kx), which moves to the right, and
   its energy per length u = mu omega^2 A^2 sin^2(omega t - kx) (eq:trw-energy-equal). The kinetic and the potential
   parts are equal at each point, u_K = u_U = u/2, so each bar of the lower graph is half accent (u_K) and half grey
   (u_U), and the two rise and fall together. The bars stand at every sixteenth of a wavelength; the picked piece is
   one of them, with a dot on the string and a dashed line in each graph. The grey string and the grey curve
   are the state of the still picture, figs/M2/m2-07-energy-harmonic.py (t = 0), drawn when the time is another.
   The names of the bars and of the mean sit in the right margin, at fixed heights 14 px apart. */
phbFigure("trw-energy-flow", (function () {
  var W = 360, H = 238, X0 = 34, XS = 128, YT = 58, AT = 34, YB = 212, US = 84, N = 16;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x1, y1, x2, y2) {
    return '<rect class="' + c + '" x="' + f(Math.min(x1, x2)) + '" y="' + f(Math.min(y1, y2)) + '" width="' +
      f(Math.abs(x2 - x1)) + '" height="' + f(Math.abs(y2 - y1)) + '"/>';
  }
  function clean(x) { return Math.round(x * 1e12) / 1e12; }
  function X(x) { return X0 + XS * x; }
  function Yt(y) { return YT - AT * y; }
  function Yb(u) { return YB - US * u; }
  function poly(c, fn, Y) {
    var pts = [];
    for (var k = 0; k <= 240; k++) { var x = 2 * k / 240; pts.push(f(X(x)) + "," + f(Y(fn(x)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ph = 2 * Math.PI * (v.t - v.xp), s = Math.sin(ph), u = clean(s * s);
      return { y: clean(Math.cos(ph)), u: u, uK: u / 2, mean: 0.5,
               say: u < 0.005 ? "rest" : u > 0.995 ? "most" : "between" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function wave(tt) { return function (x) { return Math.cos(2 * Math.PI * (tt - x)); }; }
      function energy(tt) { return function (x) { var s = Math.sin(2 * Math.PI * (tt - x)); return s * s; }; }
      // the grid and the axes of the two graphs, with the ticks of x/lambda under the lower one
      for (k = 1; k <= 4; k++) {
        out.push(ln("grid", X(k / 2), Yt(1.15), X(k / 2), Yt(-1.15)), ln("grid", X(k / 2), Yb(0), X(k / 2), Yb(1.12)));
      }
      for (k = 0; k <= 4; k++) out.push(tx("num", X(k / 2), YB + 13, t.num(k / 2, k % 2 ? 1 : 0)));
      out.push(ln("axis", X(0), Yt(0), X(2.04), Yt(0)), ln("axis", X(0), Yt(-1.15), X(0), Yt(1.15)));
      out.push(tx("num", X0 - 4, Yt(1) + 3.5, "1", "end"), tx("num", X0 - 4, Yt(0) + 3.5, "0", "end"),
        tx("num", X0 - 4, Yt(-1) + 3.5, "−1", "end"));
      out.push(ln("axis", X(0), Yb(0), X(2.04), Yb(0)), ln("axis", X(0), Yb(0), X(0), Yb(1.12)));
      out.push(tx("num", X0 - 4, Yb(1) + 3.5, "1", "end"), tx("num", X0 - 4, Yb(0.5) + 3.5, t.num(0.5, 1), "end"),
        tx("num", X0 - 4, Yb(0) + 3.5, "0", "end"));
      out.push(tx("lab", X0 + 5, 12, '<tspan class="it">y</tspan>/<tspan class="it">A</tspan>', "start"));
      out.push(tx("lab", X0 + 5, Yb(1.12) - 4, '<tspan class="it">u</tspan>/(<tspan class="it">μω</tspan>' +
        '<tspan class="sup" dy="-4">2</tspan><tspan class="it" dy="4">A</tspan><tspan class="sup" dy="-4">2</tspan>' +
        '<tspan dy="4">)</tspan>', "start"));
      out.push(tx("lab", X(2.04) + 4, YB + 13, '<tspan class="it">x</tspan>/<tspan class="it">λ</tspan>', "start"));
      // the bars: u_K below in the accent, u_U on top in grey; the grey curve of the still when t is not 0
      var e = energy(v.t), bw = 2.6;
      for (k = 0; k <= 2 * N; k++) {
        var x = k / N, u = e(x);
        out.push(rect("fill-a", X(x) - bw, Yb(0), X(x) + bw, Yb(u / 2)), rect("fill-ink", X(x) - bw, Yb(u / 2), X(x) + bw, Yb(u)));
      }
      if (v.t !== 0) { out.push(poly("muted", energy(0), Yb), poly("muted", wave(0), Yt)); }
      out.push(ln("ref", X(0), Yb(0.5), X(2.04), Yb(0.5)));
      out.push(poly("path", wave(v.t), Yt));
      // the piece: a dashed line in each graph, its dot on the string and a ring round the top of its bar
      out.push(ln("ref", X(v.xp), Yt(1.15), X(v.xp), Yt(-1.15)), ln("ref", X(v.xp), Yb(1.12), X(v.xp), Yb(0)));
      out.push('<circle class="dot-a" cx="' + f(X(v.xp)) + '" cy="' + f(Yt(m.y)) + '" r="3.4"/>');
      out.push('<circle class="dot" cx="' + f(X(v.xp)) + '" cy="' + f(Yb(m.u)) + '" r="2.6"/>');
      // the names in the right margin
      var xr = X(2.04) + 6;
      out.push(rect("fill-ink", xr, Yb(1) - 8, xr + 6, Yb(1) - 2),
        tx("lab", xr + 9, Yb(1) - 1, '<tspan class="it">u</tspan><tspan class="sub it" dy="3">U</tspan>', "start"));
      out.push(rect("fill-a", xr, Yb(1) + 7, xr + 6, Yb(1) + 13),
        tx("lab", xr + 9, Yb(1) + 14, '<tspan class="it">u</tspan><tspan class="sub it" dy="3">K</tspan>', "start"));
      out.push(tx("num", xr, Yb(0.5) + 3.5, t.lang === "vi" ? "trung bình" : "mean", "start"));
      return out.join("");
    },
  };
})());
