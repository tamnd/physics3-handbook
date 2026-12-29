/* R1, chapter 10, fig:dop-angle. The Doppler factor f/f_0 = 1/(gamma (1 - beta cos theta)) of eq:dop-angle against
   the angle theta between the motion of the source and the path of the light, in the frame of the receiver, as
   figs/R1/r1-10-angle.py, but on a logarithmic scale from 0.2 to 5 so that every speed up to 0.9c fits. The
   horizontal line marks f = f_0, the dotted line 90 degrees, and the small dot the angle of no shift theta_0 of
   eq:dop-no-shift, cos theta_0 = (1 - 1/gamma)/beta (90 degrees at beta = 0, its limit). The reader sets beta and
   theta; the large dot marks the factor at theta. On the right, the colour received from a lamp of 532 nm in its
   own frame, lambda = 532 nm / (f/f_0), by the rule rgb(w) of interactive/bbg-stretch/figure.js, or the word for
   the band outside 380 to 750 nm. The start values are those of the Predict question and ex:dop-passing: 0.6c at
   90 degrees, f/f_0 = 0.8 and 665 nm. */
phbFigure("dop-factor", (function () {
  var W = 460, H = 300, L0 = 532;
  var X0 = 60, X1 = 300, YM = 120, YS = 90, LMAX = Math.log10(5);
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"' + (extra || "") + "/>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function gx(th) { return X0 + (X1 - X0) * th / 180; }
  function gy(d) { return YM - YS * Math.log10(d) / LMAX; }
  function factor(b, th) { return Math.sqrt(1 - b * b) / (1 - b * Math.cos(th * Math.PI / 180)); }
  function rgb(nm) {
    var r = 0, g = 0, b = 0;
    if (nm < 440) { r = (440 - nm) / 60; b = 1; }
    else if (nm < 490) { g = (nm - 440) / 50; b = 1; }
    else if (nm < 510) { g = 1; b = (510 - nm) / 20; }
    else if (nm < 580) { r = (nm - 510) / 70; g = 1; }
    else if (nm < 645) { r = 1; g = (645 - nm) / 65; }
    else r = 1;
    var k = function (c) { return Math.round(205 * Math.min(1, Math.max(0, c))); };
    return "rgb(" + k(r) + "," + k(g) + "," + k(b) + ")";
  }
  var DOTTED = ' stroke-dasharray="1.5 2.5"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), D = factor(b, v.theta);
      var th0 = b < 1e-9 ? 90 : Math.acos((1 - 1 / g) / b) * 180 / Math.PI;
      var say = Math.abs(D - 1) < 1e-12 ? "none" : (D > 1 ? "blue" : "red");
      return { gamma: g, D: D, lam: L0 / D, theta0: th0, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi";
      var n = function (x, d) { return t.num(x, d); };    // every number here is positive
      var ff0 = it("f") + "/" + it("f") + sub("0");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the axes, the ticks and the names
      out.push(ln("axis", X0, gy(0.2), X1 + 8, gy(0.2)), ln("axis", X0, gy(0.2), X0, gy(5) - 8));
      [0, 30, 60, 90, 120, 150, 180].forEach(function (a) {
        out.push(ln("tick", gx(a), gy(0.2), gx(a), gy(0.2) + 4), tx("num", gx(a), gy(0.2) + 15, String(a)));
      });
      [0.2, 0.5, 1, 2, 5].forEach(function (d) {
        out.push(ln("tick", X0 - 4, gy(d), X0, gy(d)), tx("num", X0 - 7, gy(d) + 3.5, d < 1 ? n(d, 1) : String(d), "end"));
      });
      out.push(tx("lab", X1 + 8, gy(0.2) + 30, it("θ") + " (°)", "end"), tx("lab", X0 - 4, gy(5) - 16, ff0, "start"));
      // f = f_0, 90 degrees, the curve, the angle of no shift and the angle of the slider
      out.push(ln("muted", X0, gy(1), X1, gy(1)), ln("muted", gx(90), gy(0.2), gx(90), gy(5), DOTTED));
      var pts = [];
      for (k = 0; k <= 180; k++) pts.push([gx(k), gy(factor(v.beta, k))]);
      out.push(poly("path a", pts), dot("dot", gx(m.theta0), gy(1), 2.4), dot("dot-a", gx(v.theta), gy(m.D), 4));
      out.push(tx("lab", gx(m.theta0) + 5, gy(1) - 6, it("θ") + sub("0"), "start"));
      // the colour received from a lamp of 532 nm
      var vis = m.lam >= 380 && m.lam <= 750, CX = 385;
      out.push(tx("lab", CX, 32, vi ? "đèn 532 nm" : "a lamp of 532 nm"));
      out.push('<rect class="line" x="' + (CX - 45) + '" y="44" width="90" height="56"' +
        (vis ? ' style="fill:' + rgb(m.lam) + '"' : ' fill="none"') + "/>");
      if (!vis) out.push(tx("lab", CX, 77, m.lam < 380 ? (vi ? "tử ngoại" : "ultraviolet") : (vi ? "hồng ngoại" : "infrared")));
      out.push(tx("lab", CX, 120, it("λ") + " = " + n(m.lam, 1) + " nm"));
      // the numbers
      var c1 = 20, c2 = 250;
      out.push(tx("lab", c1, 262, it("β") + " = " + n(v.beta, 2) + ", " + it("γ") + " = " + n(m.gamma, 4), "start"));
      out.push(tx("lab", c2, 262, it("θ") + " = " + v.theta + "°, " + it("θ") + sub("0") + " = " + n(m.theta0, 1) + "°", "start"));
      out.push(tx("lab a", c1, 284, ff0 + " = " + n(m.D, 4), "start"));
      out.push(tx("lab", c2, 284, (m.say === "blue" ? (vi ? "lệch về phía xanh" : "shifted to the blue") :
        m.say === "red" ? (vi ? "lệch về phía đỏ" : "shifted to the red") : (vi ? "không lệch" : "no shift")), "start"));
      return out.join("");
    },
  };
})());
