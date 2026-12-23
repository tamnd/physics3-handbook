/* B1, chapter 3, fig:bnc-stack-ratio. Two stacked balls in the model of der:bnc-stack: the large ball bounces from
   the floor first and then meets the small one, and both collisions have the same e. The reader sets the mass ratio
   r = m/M and e. The top ball leaves at v_top = v (e(2 + e) - r)/(1 + r) (eq:bnc-stack) and rises, with no air,
   to H = (v_top/v)^2 h (eq:bnc-stack-height). The large ball moves on at V' = (e - r) v - r v_top, from the momentum
   of the collision. Left: the stack just after the collision, with arrows in proportion to the speeds (the radii
   go as the cube root of the mass, as for two balls of one density), and the rise of the top ball against the drop
   height h. Right: H/h against r for this e, with e = 1 dashed. At r = 0.0045 and e = 1 it is the ping-pong ball on
   the basketball of ex:bnc-pingpong. */
phbFigure("bnc-stack", (function () {
  var W = 480, H = 240, GY = 222, SH = 20, BX = 64, RB = 24, VS = 13, LX = 150;   // SH px per h, VS px per v
  var X0 = 250, X1 = 466, YT = 30, YB = 204, HM = 9.5;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function varrow(x, y0, y1, c) {      // a vertical arrow from y0 to y1
    var d = y1 > y0 ? 1 : -1, hc = c === "force" ? "fill-a" : "fill-ink";
    return ln(c, x, y0, x, y1 - 5 * d) +
      '<path class="' + hc + '" d="M ' + f(x) + " " + f(y1) + " l -3.5 " + f(-8 * d) + " h 7 z\"/>";
  }
  function top(r, e) { return (e * (2 + e) - r) / (1 + r); }
  function PX(r) { return X0 + (X1 - X0) * r; }
  function PY(h) { return YB - (YB - YT) * h / HM; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vt = top(v.r, v.e), vb = (v.e - v.r) - v.r * vt;
      return { vt: vt, hh: vt * vt, vb: vb, vbd: Math.abs(vb),
        say: Math.abs(vb) < 0.0005 ? "stop" : vb > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      // the drop height h, the elastic limit 9h, the stack just after the collision and the rise of the top ball
      out.push('<rect class="ground" x="10" y="' + GY + '" width="196" height="8"/>');
      out.push(ln("ref", 28, GY - SH, 206, GY - SH), tx("num", 24, GY - SH + 3.5, it("h"), "end"));
      out.push(ln("grid", 28, GY - 9 * SH, 206, GY - 9 * SH), tx("num", 24, GY - 9 * SH + 3.5, "9" + it("h"), "end"));
      var rs = Math.max(3, RB * Math.pow(v.r, 1 / 3)), cb = GY - RB, cs = GY - 2 * RB - rs - 3;
      out.push('<circle class="body" cx="' + BX + '" cy="' + f(cb) + '" r="' + RB + '"/>');
      out.push('<circle class="body" cx="' + BX + '" cy="' + f(cs) + '" r="' + f(rs) + '"/>');
      out.push(tx("lab", BX, cb + 4, it("M")));
      var Lb = VS * m.vb, Lt = VS * m.vt;
      if (Math.abs(Lb) > 5) out.push(varrow(BX + RB + 10, cb, cb - Lb, "vel"));
      if (Lb > 5) out.push(tx("lab", BX + RB + 16, cb - Lb / 2 + 4, it("V") + "′", "start"));
      if (Lb < -5) out.push(tx("lab", BX + RB + 16, cb - 2, it("V") + "′", "start"));   // above the line of h
      out.push(varrow(BX - rs - 10, cs, cs - Lt, "force"));
      out.push(tx("lab a", BX - rs - 16, cs - Lt / 2 + 4, it("v") + sub("top"), "end"));
      var hy = GY - SH * m.hh;
      out.push(ln("alt", LX, cs, LX, hy), ln("muted", BX + rs + 4, cs, LX, cs));
      out.push('<circle class="dot-a" cx="' + LX + '" cy="' + f(hy) + '" r="3.5"/>');
      out.push(tx("lab a", LX + 7, hy - 5, it("H") + " = " + t.num(m.hh, 2) + it("h"), "start"));

      // H/h against r
      for (k = 0; k <= 3; k++) out.push(ln("grid", X0, PY(3 * k), X1, PY(3 * k)));
      for (k = 0; k <= 3; k++) out.push(tx("num", X0 - 4, PY(3 * k) + 3.5, String(3 * k), "end"));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", PX(0.2 * k), YB, PX(0.2 * k), YB + 3));
        if (k > 0) out.push(tx("num", PX(0.2 * k), YB + 13, t.num(0.2 * k, 1)));   // the 0 of the other axis serves both
      }
      var a = [], b = [];
      for (k = 0; k <= 200; k++) {
        a.push(f(PX(k / 200)) + "," + f(PY(Math.pow(top(k / 200, 1), 2))));
        b.push(f(PX(k / 200)) + "," + f(PY(Math.pow(top(k / 200, v.e), 2))));
      }
      if (v.e < 1) out.push('<polyline class="alt" points="' + a.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + b.join(" ") + '"/>');
      out.push('<circle class="dot" cx="' + f(PX(v.r)) + '" cy="' + f(PY(m.hh)) + '" r="3.5"/>');
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 4, YT - 10, it("H") + "/" + it("h"), "start"));
      out.push(tx("lab", X1, YB + 28, it("r") + " = " + it("m") + "/" + it("M"), "end"));
      out.push(tx("lab", X1, YT - 10, it("e") + " = " + t.num(v.e, 2), "end"));
      return out.join("");
    },
  };
})());
