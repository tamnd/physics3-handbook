/* B1, chapter 12, fig:saf-head-drop. The spring model of a head of 4.7 kg that hits a flat surface at the speed v: a
   half sine of peak v w and duration pi/w, w = sqrt(k/m) (eq:saf-spring-peak), with the crush v/w. With a helmet the
   reader sets the stiffness k of the liner; without one the headform with its scalp has k = 2800 N/mm. The dashed
   line is the limit of EN 1078, 250 g. The liner is 30 mm thick, and the model fails past 27 mm, nine tenths of it,
   where real foam bottoms out. As the still picture figs/B1/b1-12-head-drop.py; the scales grow when a pulse leaves
   the picture. */
phbFigure("saf-helmet", (function () {
  var W = 480, H = 280, X0 = 58, X1 = 440, YT = 18, YB = 228, G = 9.80665, M = 4.7, KBARE = 2800, XFULL = 27;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function pulse(v, kNmm) {
    var w = Math.sqrt(kNmm * 1000 / M);
    return { peak: v * w / G, time: Math.PI / w * 1000, crush: v / w * 1000 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = pulse(v.v, v.k), b = pulse(v.v, KBARE);
      return { pk: h.peak, tp: h.time, x: h.crush, pb: b.peak,
        say: h.crush > XFULL ? "bottom" : h.peak > 250 ? "over" : "under" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var XM = m.tp > 15 ? 25 : 15, XS = m.tp > 15 ? 5 : 3, YM = m.pb > 450 ? 920 : 460, YS = m.pb > 450 ? 200 : 100;
      function PX(ms) { return X0 + (X1 - X0) * ms / XM; }
      function PY(g) { return YB - (YB - YT) * g / YM; }
      for (k = 0; k < YM; k += YS) {
        out.push(ln("tick", X0 - 4, PY(k), X0, PY(k)), tx("num", X0 - 7, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= XM; k += XS) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4), tx("num", PX(k), YB + 16, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, it("t") + " (ms)", "end"));
      out.push(tx("num", X0, YT - 6, it("a") + "/" + it("g"), "start"));
      out.push(ln("ref", X0, PY(250), X1, PY(250)));
      out.push(tx("lab", X1 - 2, PY(250) - 6, vi ? "giới hạn EN 1078" : "EN 1078 limit", "end"));
      var b = pulse(v.v, KBARE);
      [[b.peak, b.time, "line", vi ? "không có mũ" : "no helmet", "lab", 1],
        [m.pk, m.tp, "path", vi ? "có mũ" : "helmet", "lab a", 0]].forEach(function (p) {
        var q = [], j;
        for (j = 0; j <= 80; j++) q.push(f(PX(p[1] * j / 80)) + "," + f(PY(p[0] * Math.sin(Math.PI * j / 80))));
        out.push('<polyline class="' + p[2] + '" points="' + q.join(" ") + '"/>');
        out.push(p[5] ? tx(p[4], PX(p[1] / 2 + 0.6) + 4, PY(0.85 * p[0]), p[3], "start")
          : tx(p[4], PX(p[1] / 2), PY(p[0]) - 7, p[3]));
      });
      return out.join("");
    },
  };
})());
