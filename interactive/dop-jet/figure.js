/* R1, chapter 10, fig:dop-jet. A blob of a jet moves at beta c at the angle theta to the line toward the observer,
   who is far to the right, as figs/R1/r1-10-jet.py. On the left, its motion from A to B over a fixed time, split by
   dashed arrows into the part toward the observer and the part across. On the right, the apparent speed
   beta_app = beta sin(theta) / (1 - beta cos(theta)) of eq:dop-apparent against theta from 0 to 180 degrees, with a
   dot at the angle of the slider and a dotted line at beta_app = 1. The curve peaks at cos(theta) = beta at the
   height gamma beta, eq:dop-apparent-max. Below, the Doppler factor D = 1/(gamma (1 - beta cos(theta))) of its light,
   and the apparent speed and factor of a blob of the counter-jet, which moves the opposite way, at 180 - theta. The
   reader sets beta from 0 to 0.99 and theta from 0 to 180 degrees. The start is ex:dop-jet: 0.95c at 18 degrees,
   beta_app = 3.04 and D = 3.24; the counter-jet has 0.154 and 0.164. */
phbFigure("dop-jet", (function () {
  var W = 460, H = 300;
  var AX = 105, AY = 150, LEN = 80, GX0 = 250, GX1 = 430, GY0 = 190, GY1 = 40, YMAX = 8;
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
  function arrow(c, h, x1, y1, x2, y2, extra) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 8) return "";
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function gx(th) { return GX0 + (GX1 - GX0) * th / 180; }
  function gy(a) { return GY0 - (GY0 - GY1) * a / YMAX; }
  function apparent(b, th) { var t = th * Math.PI / 180; return b * Math.sin(t) / (1 - b * Math.cos(t)); }
  var DOTTED = ' stroke-dasharray="1.5 2.5"', DASHED = ' stroke-dasharray="4 3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, t = v.theta * Math.PI / 180, g = 1 / Math.sqrt(1 - b * b);
      var app = apparent(b, v.theta), appc = b * Math.sin(t) / (1 + b * Math.cos(t));
      var say = b < 1e-12 ? "none" : (v.theta === 0 || v.theta === 180 ? "line" : (app > 1 ? "fast" : "slow"));
      return { gamma: g, app: app, D: 1 / (g * (1 - b * Math.cos(t))), appc: appc, Dc: 1 / (g * (1 + b * Math.cos(t))),
               thmax: Math.acos(b) * 180 / Math.PI, appmax: g * b, say: say };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k;
      var n = function (x, d) { return t.num(x, d); };
      var bapp = it("β") + sub("app");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the geometry: A, B and the two parts of the motion
      var th = v.theta * Math.PI / 180, L = LEN * v.beta / 0.99;
      var bx = AX + L * Math.cos(th), by = AY - L * Math.sin(th);
      out.push(arrow("line", "fill-ink", AX, AY, bx, AY, DASHED), arrow("line", "fill-ink", bx, AY, bx, by, DASHED));
      out.push(arrow("path", "fill-a", AX, AY, bx, by), dot("dot", AX, AY, 2.4));
      out.push(tx("lab", AX, AY + 18, it("A")));
      if (L > 1) out.push(tx("lab", bx, by - 8, it("B")));
      out.push(arrow("line", "fill-ink", 95, 205, 175, 205), tx("lab", 175, 225, vi ? "tới người quan sát" : "to the observer", "end"));
      // the graph of the apparent speed
      out.push(ln("axis", GX0, GY0, GX1 + 8, GY0), ln("axis", GX0, GY0, GX0, GY1 - 8));
      [0, 60, 120, 180].forEach(function (a) {
        out.push(ln("tick", gx(a), GY0, gx(a), GY0 + 4), tx("num", gx(a), GY0 + 15, String(a)));
      });
      [0, 2, 4, 6, 8].forEach(function (a) {
        out.push(ln("tick", GX0 - 4, gy(a), GX0, gy(a)), tx("num", GX0 - 7, gy(a) + 3.5, String(a), "end"));
      });
      out.push(tx("lab", GX1 + 8, GY0 + 30, it("θ") + " (°)", "end"), tx("lab", GX0 - 4, GY1 - 16, bapp, "start"));
      out.push(ln("muted", GX0, gy(1), GX1, gy(1), DOTTED));
      var pts = [];
      for (k = 0; k <= 360; k++) pts.push([gx(k / 2), gy(apparent(v.beta, k / 2))]);
      out.push(poly("path a", pts), dot("dot-a", gx(v.theta), gy(m.app), 4));
      // the numbers
      var c1 = 20, c2 = 225, sep = vi ? "; " : ", ";
      out.push(tx("lab", c1, 262, it("β") + " = " + n(v.beta, 2) + sep + it("θ") + " = " + v.theta + "°", "start"));
      out.push(tx("lab a", c2, 262, bapp + " = " + n(m.app, 3) + sep + it("D") + " = " + n(m.D, 3), "start"));
      if (v.beta > 0) {
        out.push(tx("lab", c1, 284, (vi ? "cực đại " : "largest ") + n(m.appmax, 3) + (vi ? " ở " : " at ") + n(m.thmax, 1) + "°",
          "start"));
      }
      out.push(tx("lab", c2, 284, (vi ? "tia đối diện: " : "counter-jet: ") + bapp + " = " + n(m.appc, 3) + sep + it("D") +
        " = " + n(m.Dc, 3), "start"));
      return out.join("");
    },
  };
})());
