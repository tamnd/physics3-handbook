/* R1, chapter 10, fig:dop-headlight. Twelve rays that a source sends 30 degrees apart in its own frame, drawn in the
   frame in which the source moves to the right at beta c, as panel (b) of figs/R1/r1-10-headlight.py. Each ray turns
   by eq:dop-aberration, cos theta = (cos theta' + beta)/(1 + beta cos theta'), with sin theta of the sign of
   sin theta'. The two rays from 90 degrees, in the accent colour, lie at the half angle theta_h of eq:dop-headlight,
   sin theta_h = 1/gamma, and the shaded cone between them holds the front half of the light. The reader sets beta
   from 0 to 0.99. Below, gamma, theta_h and the factors of the energy of a photon sent straight ahead and straight
   back, gamma (1 + beta) and gamma (1 - beta), by eq:dop-angle-source. The start value is the figure: 0.8c,
   theta_h = 36.87 degrees, the factors 3 and 1/3. */
phbFigure("dop-headlight", (function () {
  var W = 460, H = 300, CX = 170, CY = 125, R = 105;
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
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function polygon(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  function turned(b, deg) {                          // the angle in the frame of motion, in radians from -pi to pi
    var t = deg * Math.PI / 180, g = 1 / Math.sqrt(1 - b * b), k = 1 + b * Math.cos(t);
    return Math.atan2(Math.sin(t) / (g * k), (Math.cos(t) + b) / k);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b);
      return { gamma: g, thetaH: Math.asin(1 / g) * 180 / Math.PI, ahead: g * (1 + b), back: g * (1 - b),
               say: b < 1e-9 ? "rest" : "moving" };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi";
      var n = function (x, d) { return t.num(x, d); };    // every number here is positive
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the cone of the front half of the light
      var th = m.thetaH * Math.PI / 180, cone = [[CX, CY]];
      for (k = 0; k <= 60; k++) {
        var a = -th + 2 * th * k / 60;
        cone.push([CX + R * Math.cos(a), CY - R * Math.sin(a)]);
      }
      out.push(polygon("fill-soft", cone));
      // the twelve rays
      for (k = 0; k < 12; k++) {
        var p = turned(v.beta, 30 * k), acc = k === 3 || k === 9;
        out.push(arrow(acc ? "path" : "line", acc ? "fill-a" : "fill-ink", CX, CY, CX + R * Math.cos(p), CY - R * Math.sin(p)));
      }
      out.push('<circle class="dot" cx="' + CX + '" cy="' + CY + '" r="3"/>');
      out.push(tx("lab a", CX + (R + 8) * Math.cos(th) + 6, CY - R * Math.sin(th) - 6, it("θ") + sub("h"), "start"));   // the number is in the column
      // the motion of the source
      if (v.beta > 0) {
        out.push(arrow("line", "fill-ink", CX - 25, CY + R + 22, CX + 25, CY + R + 22));
        out.push(tx("lab", CX + 32, CY + R + 26, n(v.beta, 2) + it("c"), "start"));
      } else out.push(tx("lab", CX, CY + R + 26, vi ? "nguồn đứng yên" : "the source at rest"));
      // the numbers
      var c1 = 335;
      out.push(tx("lab", c1, 60, it("β") + " = " + n(v.beta, 2), "start"));
      out.push(tx("lab", c1, 82, it("γ") + " = " + n(m.gamma, 4), "start"));
      out.push(tx("lab a", c1, 104, it("θ") + sub("h") + " = " + n(m.thetaH, 2) + "°", "start"));
      out.push(tx("lab", c1, 140, vi ? "năng lượng photon:" : "energy of a photon:", "start"));
      out.push(tx("lab", c1, 162, (vi ? "phía trước × " : "ahead × ") + n(m.ahead, 3), "start"));
      out.push(tx("lab", c1, 184, (vi ? "phía sau × " : "behind × ") + n(m.back, 3), "start"));
      return out.join("");
    },
  };
})());
