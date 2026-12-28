/* R1, chapter 3, fig:tdl-two-frames. The fall of a muon through H = 15 km of air in two frames on one scale, as
   figs/R1/r1-03-two-frames.py, eq:tdl-dilation and eq:tdl-contraction. (a) The frame of the ground: the air is 15 km
   thick, the fall takes t = H/(beta c) on the clocks of the ground, and the muon clock advances t/gamma. (b) The
   frame of the muon: the air is H/gamma thick and moves up at beta c, and the muon clock again advances t/gamma.
   The scale is 180 px for 15 km in both panels. The survival e^{-t/(gamma tau)} is the same in both. The reader
   sets gamma; the start value 9 is the still picture. */
phbFigure("tdl-two-frames", (function () {
  var W = 470, H = 270, C = 299.792458, TAU = 2.197, HA = 15000;   // m/us, us, m
  var GY = 226, P = 180 / HA, XA = 120, XB = 350, CW = 50;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  // the air from the ground up to the height h px, with the ground and a dimension line on its left
  function column(x, h, label) {
    var x0 = x - CW / 2, xd = x0 - 16;
    return rect("fill-soft", x0, GY - h, CW, h) + rect("ground", x - 50, GY, 100, 8) +
      ln("line", xd, GY, xd, GY - h) + ln("line", xd - 4, GY, xd + 4, GY) + ln("line", xd - 4, GY - h, xd + 4, GY - h) +
      tx("lab", xd - 6, GY - h / 2 + 4, label, "end");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.gamma, b = Math.sqrt(1 - 1 / (g * g)), tg = HA / (b * C), tm = tg / g;
      return { beta: b, L: HA / g / 1000, tg: tg, tm: tm, surv: Math.exp(-tm / TAU), say: "two" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = t.num, us = " µs", km = " km", out = [];
      var ha = P * HA, hb = P * HA / v.gamma, speed = n(m.beta, 3) + it("c");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // (a) the frame of the ground
      out.push(tx("lab", XA, 18, vi ? "hệ quy chiếu của mặt đất" : "frame of the ground"));
      out.push(column(XA, ha, n(HA / 1000, 0) + km));
      out.push(tx("lab", XA, GY - ha / 2 + 30, vi ? "không khí" : "air"));
      out.push(circ("dot-a", XA, GY - ha, 4), tx("lab a", XA + 9, GY - ha + 4, n(0, 0) + us, "start"));
      out.push(arrow("force", XA, GY - ha + 10, XA, GY - ha + 50));
      out.push(tx("lab", XA + 9, GY - ha + 36, speed, "start"));
      out.push(circ("dot-a", XA, GY - 4, 4), tx("lab a", XA + 9, GY - 1, n(m.tm, 2) + us, "start"));
      out.push(tx("lab", XA, GY + 24, it("t") + " = " + n(m.tg, 1) + us));
      // (b) the frame of the muon
      out.push(tx("lab", XB, 18, vi ? "hệ quy chiếu của muon" : "frame of the muon"));
      out.push(column(XB, hb, n(m.L, 2) + km));
      out.push(circ("dot-a", XB, GY - hb, 4));
      out.push(tx("lab a", XB, GY - hb - 10, n(0, 0) + " → " + n(m.tm, 2) + us));
      out.push(arrow("vel", XB + CW / 2 + 20, GY - 2, XB + CW / 2 + 20, GY - 52));
      out.push(tx("lab", XB + CW / 2 + 28, GY - 24, speed, "start"));
      return out.join("");
    },
  };
})());
