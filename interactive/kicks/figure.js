/* F4, chapter 4, fig:dlt-kicks. An oscillator with Q = 10 gets three equal kicks, at t = 0 and at the times t2 and t3
   that the reader sets, in periods T0 = 2 pi/omega_0. Each kick starts the ring exp(-gamma u) sin(omega_d u),
   u = t - t_k, in units of J/(m omega_d) (eq:dlt-impulse-response); the response is their sum. After the last kick
   the ring has the amplitude |sum_k exp((gamma - i omega_d) t_k)| exp(-gamma t_last). The muted curves are the three
   rings, the accent curve their sum, and the arrows the kicks. At the start, kicks at 0, 1 and 2.5 periods, the
   figure is the still picture figs/F4/f4-04-kicks.py: the sum reaches 1.601 between the second and the third kick,
   and the ring left after the third has the amplitude 0.082. */
phbFigure("kicks", (function () {
  var W = 400, H = 200, Q = 10, G = 1 / (2 * Q), WD = Math.sqrt(1 - G * G), T0 = 2 * Math.PI, N = 1041;
  var X0 = 36, X1 = 392, Y0 = 170, Y1 = 18, XT0 = -0.2, XT1 = 5, YM = 2.5;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function X(t) { return X0 + (X1 - X0) * (t - XT0) / (XT1 - XT0); }
  function Y(x) { return (Y0 + Y1) / 2 - (Y0 - Y1) / 2 * x / YM; }
  function ring(t, k) {
    var u = (t - k) * T0;
    return t > k ? Math.exp(-G * u) * Math.sin(WD * u) : 0;
  }
  function kicks(v) {
    return [0, Math.max(0, Math.min(4, v.t2)), Math.max(0, Math.min(4, v.t3))].sort(function (a, b) { return a - b; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ks = kicks(v), last = ks[2], re = 0, im = 0, peak = 0, i, t, s;
      ks.forEach(function (k) {
        re += Math.exp(G * k * T0) * Math.cos(WD * k * T0);
        im -= Math.exp(G * k * T0) * Math.sin(WD * k * T0);
      });
      var after = Math.hypot(re, im) * Math.exp(-G * last * T0);
      for (i = 0; i < N; i++) {
        t = XT1 * i / (N - 1);
        s = ring(t, ks[0]) + ring(t, ks[1]) + ring(t, ks[2]);
        peak = Math.max(peak, Math.abs(s));
      }
      return { t2: v.t2, t3: v.t3, after: after, peak: peak,
               say: after < 0.3 ? "cancel" : after > 1.2 ? "build" : "mix" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var ks = kicks(v), rs = [[], [], []], sum = [], i, j, tt, s;
      for (i = 0; i < N; i++) {
        tt = XT0 + (XT1 - XT0) * i / (N - 1);
        s = 0;
        for (j = 0; j < 3; j++) { var r = ring(tt, ks[j]); s += r; rs[j].push([X(tt), Y(r)]); }
        sum.push([X(tt), Y(s)]);
      }
      out.push(ln("axis", X0, Y(0), X1, Y(0)), ln("axis", X(0), Y0, X(0), Y1 - 4));
      [1, 2, 3, 4, 5].forEach(function (k) {
        out.push(ln("tick", X(k), Y(0), X(k), Y(0) + 4), tx("num", X(k), Y(0) + 14, t.num(k, 0)));
      });
      [-2, -1, 1, 2].forEach(function (k) {
        out.push(ln("tick", X(0) - 4, Y(k), X(0), Y(k)), tx("num", X(0) - 6, Y(k) + 3, t.num(k, 0), "end"));
      });
      for (j = 0; j < 3; j++) out.push(poly("muted", rs[j]));
      out.push(poly("path", sum));
      ks.forEach(function (k) {
        out.push(ln("force", X(k), Y(0), X(k), Y(1.15)));
        out.push('<path class="force" d="M' + f(X(k) - 3.5) + "," + f(Y(1.15) + 6) + " L" + f(X(k)) + "," +
          f(Y(1.15)) + " L" + f(X(k) + 3.5) + "," + f(Y(1.15) + 6) + ' Z"/>');
      });
      out.push(tx("lab", X(0) + 6, Y1 + 2, it("x"), "start"));
      out.push(tx("num", X1, Y(0) + 28, it("t") + "/" + it("T") + sb("0"), "end"));
      out.push(tx("lab a", X1, Y1 + 2, (vi ? "sau cú hích cuối: " : "after the last kick: ") + t.num(m.after, 3),
        "end"));
      return out.join("");
    },
  };
})());
