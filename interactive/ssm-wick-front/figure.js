/* F1, chapter 10, fig:ssm-wick-stop. The height of the wet front in a strip of paper towel against the time, as
   figs/F1/f1-10-wick-stop.py: t/tau_J = -x - ln(1 - x) with x = h/h_J (eq:ssm-rise-full), the root law of Lucas and
   Washburn h = sqrt(2 h_J^2 t/tau_J) dashed, and h_J dotted. The reader sets the time and h_J. A paper with finer
   pores has a larger h_J, since h_J goes as 1/r_t, and a much longer tau_J, since tau_J goes as 1/r_t^3. So the
   figure takes tau_J = 1150 s (h_J/12 cm)^3, the made-up values of the still for h_J = 12 cm. A ring marks the front
   at the time of the reader, and a smaller ring the root law at that time. At the start values, 4 minutes and
   12 cm, the graph is the still picture with the rings near 6 cm. */
phbFigure("ssm-wick-front", (function () {
  var W = 400, H = 232, X0 = 46, X1 = 384, YT = 20, YB = 188, TMAX = 3600, HMAX = 16;
  function tau(hj) { return 1150 * Math.pow(hj / 12, 3); }
  function riseTime(x) { return -x - Math.log1p(-x); }
  function height(ts, hj) {                                   // the height in cm at the time ts, by bisection
    var lo = 0, hi = 1, T = tau(hj);
    for (var i = 0; i < 60; i++) {
      var mid = (lo + hi) / 2;
      if (riseTime(mid) * T < ts) lo = mid; else hi = mid;
    }
    return hj * lo;
  }
  function root(ts, hj) { return hj * Math.sqrt(2 * ts / tau(hj)); }
  function f(x) { return Number(x).toFixed(2); }
  function X(ts) { return X0 + (X1 - X0) * ts / TMAX; }
  function Y(h) { return YB - (YB - YT) * h / HMAX; }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function poly(c, pts, style) {
    var d = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + c + '" points="' + d + '"' + (style ? ' style="' + style + '"' : "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ts = 60 * v.t, h = height(ts, v.hj), hr = root(ts, v.hj), x = h / v.hj;
      return { t: v.t, h: h, hr: hr, ratio: hr / h, tauj: tau(v.hj), share: 100 * x,
        say: x > 0.95 ? "near" : hr / h < 1.1 ? "root" : "bend" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      [0, 15, 30, 45, 60].forEach(function (x) {
        out.push(ln("grid", X(60 * x), YB, X(60 * x), YT), ln("tick", X(60 * x), YB, X(60 * x), YB + 4));
        out.push(tx("num", X(60 * x), YB + 15, String(x)));
      });
      [0, 4, 8, 12, 16].forEach(function (y) {
        out.push(ln("grid", X0, Y(y), X1, Y(y)), ln("tick", X0 - 4, Y(y), X0, Y(y)));
        out.push(tx("num", X0 - 7, Y(y) + 3.5, String(y), "end"));
      });
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("lab", X1, YB + 31, it("t") + " (min)", "end"));
      out.push(tx("lab", X0 + 4, YT - 8, it("h") + " (cm)", "start"));
      var full = [], law = [];
      for (i = 0; i <= 300; i++) {
        var ts = TMAX * (i / 300) * (i / 300);
        full.push([X(ts), Y(height(ts, v.hj))]);
        if (root(ts, v.hj) <= HMAX) law.push([X(ts), Y(root(ts, v.hj))]);
      }
      // the end of the root law at the top of the graph
      var tend = HMAX * HMAX * tau(v.hj) / (2 * v.hj * v.hj);
      if (tend < TMAX) law.push([X(tend), YT]);
      out.push(poly("path", full, "stroke-width:1.4"));
      out.push(poly("line", law, "stroke-width:1;stroke-dasharray:4 3"));
      out.push(ln("muted", X0, Y(v.hj), X1, Y(v.hj), "stroke-dasharray:1.2 2;stroke-linecap:round"));
      out.push(tx("lab", X1 + 3, Y(v.hj) + 3.5, it("h") + sub("J"), "start", "fill:var(--ink-3,#6b6b6b)"));
      // the name of the root law above the frame, where the dashed line leaves it
      var name = en ? "root law" : "định luật căn bậc hai", right = X(tend) + 7 + 6.16 * name.length < W - 2;
      if (tend < TMAX) out.push(tx("lab", X(tend) + (right ? 7 : -7), YT - 4, name, right ? "start" : "end"));
      // the front and the root law at the time of the reader
      if (m.hr <= HMAX) {
        out.push('<circle class="body" cx="' + f(X(60 * v.t)) + '" cy="' + f(Y(m.hr)) + '" r="3"' +
          ' style="stroke-width:1"/>');
      }
      out.push('<circle class="path" cx="' + f(X(60 * v.t)) + '" cy="' + f(Y(m.h)) + '" r="5"' +
        ' style="stroke-width:1.5"/>');
      return out.join("");
    },
  };
})());
