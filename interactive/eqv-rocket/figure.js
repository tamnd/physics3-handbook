/* R1, chapter 12, fig:eqv-hyperbola. A rocket keeps the proper acceleration a from rest at the Earth, as
   figs/R1/r1-12-hyperbola.py. The frame of the Earth, with x across from 0 to 3 light years and ct up from 0 to 4.
   With h = c/a in years, the world line is x = h (cosh(tau/h) - 1), ct = h sinh(tau/h) (accent, eq:lrt-rocket),
   with dots at each half year of the rocket's clock and a larger dot at the time tau of the slider. The horizon
   x = ct - h is dashed. From the Earth, at the time t of the rocket's event in the frame of the Earth, a flash
   runs at 45 degrees: it meets the world line at ct = t (2h - t) / (2 (h - t)) if t < h, and runs on to the edge
   otherwise. The start is a = g, tau = 1 year. */
phbFigure("eqv-rocket", (function () {
  var W = 460, H = 330;
  var GX0 = 96, GY0 = 292, S = 62, XM = 3, TM = 4;
  var CG = 299792458 / 9.81 / 3.15576e7;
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
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"' + (extra || "") + "/>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, hd, x1, y1, x2, y2, extra) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 8) return "";
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + hd + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function px(x) { return GX0 + S * x; }
  function py(t) { return GY0 - S * t; }
  function model(a, tau) {
    var h = CG / a, p = tau / h, t = h * Math.sinh(p);
    return { horizon: h, beta: Math.tanh(p), gamma: Math.cosh(p), t: t, x: h * (Math.cosh(p) - 1) };
  }
  var DASHED = ' stroke-dasharray="5 3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = model(v.a, v.tau);
      m.say = m.t < m.horizon ? "reach" : "lost";
      return m;
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, s, q, h = m.horizon;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(ln("axis", px(0), py(0), px(XM) + 10, py(0)), ln("axis", px(0), py(0), px(0), py(TM) - 10));
      for (k = 0; k <= XM; k++) out.push(ln("tick", px(k), py(0), px(k), py(0) + 4), tx("num", px(k), py(0) + 15, String(k)));
      for (k = 0; k <= TM; k++) out.push(ln("tick", px(0) - 4, py(k), px(0), py(k)), tx("num", px(0) - 7, py(k) + 3.5, String(k), "end"));
      out.push(tx("lab", px(XM) + 12, py(0) + 4, it("x") + (vi ? " (năm ánh sáng)" : " (ly)"), "start"));
      out.push(tx("lab", px(0) + 6, py(TM) - 12, it("ct") + (vi ? " (năm ánh sáng)" : " (ly)"), "start"));
      // the horizon x = ct - h, clipped to the box
      if (h < TM) {
        var hx = Math.min(XM, TM - h);
        out.push(ln("muted", px(0), py(h), px(hx), py(hx + h), DASHED));
        // the name sits beside the end of the dashed line: on the right edge, or above the top edge
        out.push(tx("lab", px(hx) + (hx < XM ? 3 : 4), py(hx + h) + (hx < XM ? -6 : 4), vi ? "chân trời" : "horizon",
          "start"));
      }
      // the world line
      var pts = [];
      for (k = 0; k <= 400; k++) {
        s = 6 * h * k / 400;
        q = model(v.a, s);
        if (q.x > XM || q.t > TM) break;
        pts.push([px(q.x), py(q.t)]);
      }
      out.push(poly("path a", pts));
      for (s = 0.5; s < 20; s += 0.5) {
        q = model(v.a, s);
        if (q.x > XM || q.t > TM) break;
        out.push(dot("dot-a", px(q.x), py(q.t), 2.4));
      }
      // the flash from the Earth at the time t
      if (m.t < TM) {
        var te = m.t, end;
        if (te < h) {
          var T = te * (2 * h - te) / (2 * (h - te));
          end = T <= TM && T - te <= XM ? [T - te, T] : [Math.min(XM, TM - te), te + Math.min(XM, TM - te)];
        } else {
          end = [Math.min(XM, TM - te), te + Math.min(XM, TM - te)];
        }
        out.push(arrow("line", "fill", px(0), py(te), px(end[0]), py(end[1])));
        out.push(tx("lab", px(0) - 26, py(te) + 4, vi ? "chớp sáng" : "flash", "end"));
      }
      if (m.x <= XM && m.t <= TM) out.push(dot("dot-a", px(m.x), py(m.t), 4));
      out.push(tx("lab", px(0) - 8, py(TM) - 12, vi ? "Trái Đất" : "Earth", "end"));
      out.push(tx("lab a", 205, 210, vi ? "tên lửa" : "rocket", "start"));
      out.push(tx("lab", 205, 230, it("β") + " = " + t.num(m.beta, 3), "start"));
      out.push(tx("lab", 205, 250, it("t") + " = " + t.num(m.t, 3) + (vi ? " năm" : " years"), "start"));
      out.push(tx("lab", 205, 270, it("x") + " = " + t.num(m.x, 3) + (vi ? " năm ánh sáng" : " ly"), "start"));
      return out.join("");
    },
  };
})());
