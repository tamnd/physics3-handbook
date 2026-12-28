/* B2, chapter 2, fig:ebl-step. The warming of a model planet after the absorbed sunlight rises by a step dF at
   t = 0, as in figs/B2/b2-02-step.py, by eq:ebl-relax: dT = dF/lambda_c (1 - exp(-t/tau)), tau = c_a/lambda_c.
   The reader sets the depth H of the mixed layer and the step dF. The climate heat capacity c_a = rho c H
   (eq:ebl-ca), with rho = 1000 kg/m^3 and c = 4180 J/(kg K), is rounded to three figures as in the text, and
   lambda_c = 3.78 W/(m^2 K) is the slope of the black body at 255 K (eq:ebl-lambda). The dashed line is the end, the
   dotted lines mark 63 percent of the way at t = tau. At the start, H = 70 m and dF = 1 W/m^2, it is the still
   picture: tau = 2.46 yr and an end of 0.265 K. */
phbFigure("ebl-relax", (function () {
  var LAM = 3.78, YEAR = 3.156e7, RHOC = 1000 * 4180;
  var XS = [[0.3, 0.1], [0.5, 0.1], [1, 0.2], [2, 0.5], [4, 1], [6, 1], [12, 2], [24, 4], [36, 6]];
  var YS = [0.15, 0.3, 0.6, 0.9, 1.2];
  var W = 360, H = 230, X0 = 50, X1 = 340, YB = 195, YT = 30;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function path(c, pts) {
    var s = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + c + '" points="' + s + '"/>';
  }
  function pick(list, x) {
    for (var i = 0; i < list.length; i++) if ((list[i][0] || list[i]) >= x) return list[i];
    return list[list.length - 1];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ca = Number((RHOC * v.h).toPrecision(3)), tau = ca / LAM / YEAR, end = v.df / LAM;
      var say = tau < 0.5 ? "fast" : tau > 5 ? "slow" : "years";
      return { ca: ca, tau: tau, end: end, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [];
      var xs = pick(XS, 4 * m.tau), xmax = xs[0], dx = xs[1], nx = Math.round(xmax / dx);
      var ymax = pick(YS, 1.05 * m.end), dy = ymax / 3;
      function PX(x) { return X0 + (X1 - X0) * x / xmax; }
      function PY(y) { return YB - (YB - YT) * y / (1.07 * ymax); }
      var xd = dx < 1 ? 1 : 0, yd = ymax < 0.3 ? 2 : 1;
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", X0 - 3, PY(k * dy), X0, PY(k * dy)));
        out.push(tx("num", X0 - 6, PY(k * dy) + 3.5, t.num(k * dy, k ? yd : 0), "end"));
      }
      for (k = 0; k <= nx; k++) {
        out.push(ln("tick", PX(k * dx), YB, PX(k * dx), YB + 3));
        out.push(tx("num", PX(k * dx), YB + 14, t.num(k * dx, k ? xd : 0)));
      }
      for (k = 0; k <= 240; k++) {
        var tt = xmax * k / 240;
        pts.push([PX(tt), PY(m.end * (1 - Math.exp(-tt / m.tau)))]);
      }
      var y63 = m.end * (1 - Math.exp(-1));
      out.push(ln("ref", X0, PY(m.end), X1, PY(m.end)));
      out.push(ln("grid", X0, PY(y63), PX(m.tau), PY(y63)), ln("grid", PX(m.tau), YB, PX(m.tau), PY(y63)));
      out.push(path("path", pts));
      out.push('<circle class="dot-a" cx="' + f(PX(m.tau)) + '" cy="' + f(PY(y63)) + '" r="3"/>');
      out.push(tx("lab", X1, PY(m.end) - 6, '<tspan class="it">ΔT</tspan><tspan class="sub" dy="3">∞</tspan>' +
        '<tspan dy="-3"> = ' + t.num(m.end, 3) + " K</tspan>", "end"));
      out.push(tx("lab", PX(m.tau) + 6, PY(y63) + 16, '<tspan class="it">τ</tspan> = ' + t.num(m.tau, 2) +
        (t.lang === "vi" ? " năm" : " yr"), "start"));
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("lab", X0 + 4, YT - 12, '<tspan class="it">ΔT</tspan> (K)', "start"));
      out.push(tx("lab", X1 + 8, YB - 6, '<tspan class="it">t</tspan> (' + (t.lang === "vi" ? "năm" : "yr") + ")",
        "end"));
      return out.join("");
    },
  };
})());
