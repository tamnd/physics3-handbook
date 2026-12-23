/* F1, chapter 10, fig:ssm-profiles. The concentration of sugar above a layer at the bottom of still water, as
   figs/F1/f1-10-profiles.py: c/c_s = erfc(eta/2) with eta = x/sqrt(D t) and D = 1e-9 m^2/s. On the left against the
   height x in millimetres, on the right against eta, with the four curves of 1, 4, 16 and 64 hours of the still in
   grey with their dashes and a legend. The reader sets the time t and a height x. The profile at t is the curve in the
   accent on both sides, and a ring marks the height x on it: at x on the left and at eta = x/sqrt(D t) on the right,
   where all profiles lie on one curve. erfc is the rational form 7.1.26 of Abramowitz and Stegun, to 1.5e-7. At the
   start values, 16 h and 10 mm, the graph is the still with the profile of 16 h in the accent. */
phbFigure("ssm-collapse", (function () {
  var W = 400, H = 214, L0 = 40, L1 = 190, R0 = 242, R1 = 392, YT = 20, YB = 168, D = 1e-9, TS = [1, 4, 16, 64];
  var DASH = ["", "stroke-dasharray:4 3", "stroke-dasharray:1.2 2;stroke-linecap:round", "stroke-dasharray:5 2 1.2 2"];
    function erfc(z) {
    var s = 1 / (1 + 0.3275911 * Math.abs(z));
    var y = s * (0.254829592 + s * (-0.284496736 + s * (1.421413741 + s * (-1.453152027 + s * 1.061405429))));
    var r = y * Math.exp(-z * z);
    return z >= 0 ? r : 2 - r;
  }
  function c(eta) { return erfc(eta / 2); }
  function scale(th) { return Math.sqrt(D * th * 3600) * 1e3; }            // sqrt(D t) in mm
  function f(x) { return Number(x).toFixed(2); }
  function XL(x) { return L0 + (L1 - L0) * x / 30; }
  function XR(e) { return R0 + (R1 - R0) * e / 5; }
  function Y(y) { return YB - (YB - YT) * y; }
  function ln(k, x1, y1, x2, y2, style) {
    return '<line class="' + k + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(k, x, y, s, anchor, style) {
    return '<text class="' + k + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function poly(k, pts, style) {
    var d = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + k + '" points="' + d + '"' + (style ? ' style="' + style + '"' : "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function left(th) {
    var s = scale(th), pts = [];
    for (var i = 0; i <= 150; i++) pts.push([XL(i / 5), Y(c(i / 5 / s))]);
    return pts;
  }
  function right() {
    var pts = [];
    for (var i = 0; i <= 100; i++) pts.push([XR(i / 20), Y(c(i / 20))]);
    return pts;
  }
  // the legend of the four grey profiles at the upper right of the left graph, as the still
  function legend(out, en) {
    TS.forEach(function (th, j) {
      var y = Y(0.9 - 0.12 * j);
      out.push(ln("muted", XL(17), y, XL(20.5), y, "stroke-width:1;" + DASH[j]));
      out.push(tx("lab", XL(20.5) + 4, y + 3.5, th + (en ? " h" : " giờ"), "start", "fill:var(--ink-3,#6b6b6b)"));
    });
  }
  function frame(out, X0, X1, X, xt, xl, t) {
    xt.forEach(function (x) {
      out.push(ln("grid", X(x), YB, X(x), YT), ln("tick", X(x), YB, X(x), YB + 4));
      out.push(tx("num", X(x), YB + 15, t.num(x, 0)));
    });
    [0, 0.5, 1].forEach(function (y) {
      out.push(ln("grid", X0, Y(y), X1, Y(y)), ln("tick", X0 - 4, Y(y), X0, Y(y)));
      out.push(tx("num", X0 - 7, Y(y) + 3.5, t.num(y, y === 0.5 ? 1 : 0), "end"));
    });
    out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
    out.push(tx("lab", X1, YB + 31, xl, "end"), tx("lab", X0 + 4, YT - 8, it("c") + "/" + it("c") + sub("s"), "start"));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = scale(v.t), eta = v.x / s;
      return { t: v.t, s: s, xh: 0.9538725524 * s, eta: eta, c: c(eta), say: eta > 4 ? "far" : "law" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      frame(out, L0, L1, XL, [0, 10, 20, 30], it("x") + " (mm)", t);
      frame(out, R0, R1, XR, [0, 1, 2, 3, 4, 5], it("η"), t);
      TS.forEach(function (th, j) {
        out.push(poly("muted", left(th), "stroke-width:1;" + DASH[j]));
        out.push(poly("muted", right(), "stroke-width:1;" + DASH[j]));
      });
      legend(out, en);
      out.push(tx("lab", XR(1.6) + 5, Y(c(1.6)) - 7, en ? "1, 4, 16 and 64 h" : "1, 4, 16 và 64 giờ", "start",
        "fill:var(--ink-3,#6b6b6b)"));
      // the profile of the reader and the ring at the height x
      out.push(poly("path", left(v.t), "stroke-width:1.6"), poly("path", right(), "stroke-width:1.6"));
      out.push('<circle class="body" cx="' + f(XL(v.x)) + '" cy="' + f(Y(m.c)) + '" r="3.5"/>');
      if (m.eta <= 5) out.push('<circle class="body" cx="' + f(XR(m.eta)) + '" cy="' + f(Y(m.c)) + '" r="3.5"/>');
      out.push(tx("lab a", L1, YT + 4, it("t") + " = " + v.t + (en ? " h" : " giờ"), "end"));
      out.push(tx("lab a", R1, YT + 4, it("η") + " = " + t.num(Math.min(m.eta, 99), 2), "end"));
      return out.join("");
    },
  };
})());
