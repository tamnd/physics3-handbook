/* R1, chapter 4, fig:lrt-two-frames. One event in two frames, as figs/R1/r1-04-two-frames.py and eq:lrt-boost. The
   frame S' moves along the x axis of S at beta c, and the origins met at the time zero. A lamp flashes at x and t in
   S; the Lorentz transformation gives x' = gamma (x - v t) and t' = gamma (t - v x/c^2) in S'. The drawing is the
   moment of the flash in S, to scale: 0.06 px per metre. The ticks of S' are its metre marks every 1000 m, which S
   sees closer together by gamma. Both frames give c^2 t^2 - x^2, in units of 10^6 m^2; d is the distance of the flash from O' in S'. The reader sets the speed,
   the place and the time; the start values are those of ex:lrt-flash: 0.6c, 1200 m and 10.0 us, so that
   x' = -748 m and t' = 9.50 us. */
phbFigure("lrt-boost", (function () {
  var W = 470, H = 240, C = 299.792458;                       // m/us
  var X0 = 170, P = 0.06, YS = 180, YP = 90, XMIN = -2700, XMAX = 4500;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + (c === "line" ? "fill-ink" : c) + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function px(x) { return X0 + P * x; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), x = v.x, t = v.t;
      var xp = g * (x - b * C * t), tp = g * (t - b * x / C);
      return { gamma: g, xp: xp, tp: tp, d: Math.abs(xp), s2: ((C * t) * (C * t) - x * x) / 1e6, say: xp < 0 ? "behind" : "ahead" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = t.num, m_ = " m", us = " µs", out = [], k;
      var xo = px(v.beta * C * v.t), xl = px(v.x);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the axis of S with its marks every 1000 m
      out.push(arrow("line", px(XMIN), YS, px(XMAX) + 14, YS));
      out.push(tx("lab", px(XMAX) + 20, YS + 4, it("x"), "start"));
      out.push(tx("lab", 14, YS + 4, it("S"), "start"));
      for (k = -2; k <= 4; k++) {
        out.push(ln("line", px(1000 * k), YS - 4, px(1000 * k), YS + 4));
        out.push(tx("lab", px(1000 * k), YS + 18, n(k, 0)));
      }
      out.push(tx("lab", px(4500), YS + 34, vi ? "nghìn mét" : "thousand metres", "end"));
      out.push(circ("dot-a", px(0), YS, 3));
      // the axis of S' with its own marks every 1000 m, closer together by gamma
      out.push(arrow("line", px(XMIN), YP, px(XMAX) + 14, YP));
      out.push(tx("lab a", px(XMAX) + 20, YP + 4, it("x") + "′", "start"));
      out.push(tx("lab a", 14, YP + 4, it("S") + "′", "start"));
      for (k = -12; k <= 12; k++) {
        var xm = xo + P * 1000 * k / m.gamma;
        if (xm >= px(XMIN) && xm <= px(XMAX)) { out.push(ln("line", xm, YP - 4, xm, YP + 4)); }
      }
      out.push(circ("dot-a", xo, YP, 3));
      out.push(arrow("vel", xo, YP - 22, xo + 20 + 50 * v.beta, YP - 22));
      out.push(tx("lab", xo + 26 + 50 * v.beta, YP - 18, n(v.beta, 2) + it("c"), "start"));
      // the lamp and its flash, with the dashed drop to both axes
      out.push('<line class="line" stroke-dasharray="4 3" x1="' + f(xl) + '" y1="' + f(YP) + '" x2="' + f(xl) +
        '" y2="' + f(YS) + '"/>');
      out.push(circ("dot-a", xl, (YS + YP) / 2, 5));
      var xt = Math.min(Math.max(xl, 90), W - 90);
      out.push(tx("lab", xt, YS + 50, it("x") + " = " + n(v.x, 0) + m_ + ",  " + it("t") + " = " + n(v.t, 2) + us));
      out.push(tx("lab a", xt, YP - 44, it("x") + "′ = " + n(m.xp, 0) + m_ + ",  " + it("t") + "′ = " +
        n(m.tp, 2) + us));
      return out.join("");
    },
  };
})());
