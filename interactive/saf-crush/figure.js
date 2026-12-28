/* B1, chapter 12, fig:saf-stiff-soft. The spring model of der:saf-spring-front: a car that hits a wall at v0 with a
   front that crushes by d has a half-sine pulse of peak v0^2/d and duration pi d/(2 v0) (eq:saf-spring-peak). The
   soft front crushes by d, and a front four times as stiff by d/2, as the still picture figs/B1/b1-12-stiff-soft.py.
   The thin grey curve is the measured pulse of the Camry of NHTSA test 10146, the mean of the four accelerometers
   under the rear seat (data/M1/nhtsa-crash-pulse), every 2 ms from 0 to 100 ms, in g. The scales grow when a pulse
   leaves the picture. */
phbFigure("saf-crush", (function () {
  var W = 480, H = 280, X0 = 58, X1 = 440, YT = 18, YB = 228, G = 9.80665;
  var CAMRY = [0, 0, 1.3, 4.9, 7.6, 10.0, 19.6, 25.4, 16.5, 12.6, 9.5, 10.1, 23.6, 27.1, 16.8, 8.3, 7.8, 13.3, 16.3,
    21.0, 26.8, 31.2, 29.1, 24.9, 24.9, 23.1, 23.7, 29.3, 36.7, 36.4, 37.2, 40.5, 41.7, 40.0, 35.2, 34.5, 34.0, 29.5,
    23.9, 20.7, 18.7, 15.7, 11.8, 7.8, 4.8, 2.3, 1.1, 0.9, 0.2, 0, 0];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function pulse(v0, d) { return { peak: v0 * v0 / d / G, time: Math.PI * d / (2 * v0) * 1000 }; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var v0 = v.v / 3.6, s = pulse(v0, v.d), k = pulse(v0, v.d / 2);
      return { ps: s.peak, ts: s.time, pk: k.peak, tk: k.time, say: "two" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, i;
      var XM = Math.max(100, Math.ceil(m.ts / 50) * 50), YM = 78, YS = 20;
      if (m.pk > 75) { YM = 156; YS = 40; }
      if (m.pk > 150) { YM = 312; YS = 80; }
      function PX(ms) { return X0 + (X1 - X0) * ms / XM; }
      function PY(g) { return YB - (YB - YT) * g / YM; }
      for (k = 0; k < YM; k += YS) {
        out.push(ln("tick", X0 - 4, PY(k), X0, PY(k)), tx("num", X0 - 7, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= XM; k += XM > 150 ? 50 : 20) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4), tx("num", PX(k), YB + 16, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, it("t") + " (ms)", "end"));
      out.push(tx("num", X0, YT - 6, it("a") + "/" + it("g"), "start"));
      var pts = [];
      for (i = 0; i < CAMRY.length; i++) pts.push(f(PX(2 * i)) + "," + f(PY(CAMRY[i])));
      out.push('<polyline class="muted" points="' + pts.join(" ") + '"/>');
      [[m.ps, m.ts, "path", vi ? "mềm" : "soft", "lab a"], [m.pk, m.tk, "line", vi ? "cứng" : "stiff", "lab"]]
        .forEach(function (p) {
          var q = [], j;
          for (j = 0; j <= 80; j++) q.push(f(PX(p[1] * j / 80)) + "," + f(PY(p[0] * Math.sin(Math.PI * j / 80))));
          out.push('<polyline class="' + p[2] + '" points="' + q.join(" ") + '"/>');
          out.push(tx(p[4], PX(p[1] / 2), PY(p[0]) - 7, p[3]));
        });
      return out.join("");
    },
  };
})());
