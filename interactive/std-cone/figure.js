/* R1, chapter 5, fig:std-cone. The light cone of the event O on a diagram with one direction of space, in metres, as
   panel (b) of figs/R1/r1-05-cone.py and def:std-light-cone. The reader moves an event P = (x, ct). Its interval with
   O is s^2 = c^2t^2 - x^2 (eq:std-interval). For s^2 > 0, P is in the future (ct > 0) or the past (ct < 0) of O, and
   the frame at x/ct along x finds both at one place, sqrt(s^2) metres of light time apart (eq:std-interval-time).
   For s^2 < 0, P is in the elsewhere of O, and the frame at ct/x finds both at one time, sqrt(-s^2) metres apart.
   For s^2 = 0 it lies on the cone. The future and past of O are shaded. Both axes use one scale, 28 px per metre,
   so that light runs at 45 degrees. The start value is the event A of the figure, x = 1 m, ct = 2 m. */
phbFigure("std-cone", (function () {
  var W = 470, H = 290;
  var X0 = 160, Y0 = 145, K = 28;                            // the origin in px, and px per metre
  var R = 4.6;                                               // the half width of the window, in metres
  var WORDS = {
    en: { future: "future", past: "past", elsewhere: "elsewhere", on: "on the cone", origin: "P = O",
      fut: "future of O", pst: "past of O", els: "elsewhere of O" },
    vi: { future: "tương lai", past: "quá khứ", elsewhere: "nơi khác", on: "trên nón", origin: "P = O",
      fut: "tương lai của O", pst: "quá khứ của O", els: "nơi khác của O" },
  };
  function f(x) { return Number(x).toFixed(2); }
  function px(x) { return X0 + K * x; }
  function py(ct) { return Y0 - K * ct; }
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
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(px(p[0])) + "," + f(py(p[1])); }).join(" ") + '"/>';
  }
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x, ct = v.ct, s2 = ct * ct - x * x, ax = Math.abs(x), at = Math.abs(ct), say;
      if (ax < 1e-9 && at < 1e-9) { say = "origin"; }
      else if (Math.abs(s2) < 1e-9) { say = ct > 0 ? "lightf" : "lightp"; }
      else if (s2 > 0) { say = (ct > 0 ? "future" : "past") + (ax < 1e-9 ? "0" : ""); }
      else { say = "else" + (at < 1e-9 ? "0" : ""); }
      var speed = s2 > 1e-9 ? ax / at : (s2 < -1e-9 ? at / ax : (say === "origin" ? 0 : 1));
      return { s2: s2, root: Math.sqrt(Math.abs(s2)), speed: speed, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], out = [], k, x = v.x, ct = v.ct;
      var n = function (z, d) {                               // a true minus, and no minus before a zero
        var s = t.num(z, d);
        return /[1-9]/.test(s) ? s.replace("-", "\u2212") : s.replace("-", "");
      };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the future and the past of O
      out.push(poly("fill-soft", [[0, 0], [R, R], [-R, R]]), poly("fill-soft", [[0, 0], [R, -R], [-R, -R]]));
      out.push(ln("ref", px(-R), py(-R), px(R), py(R)), ln("ref", px(-R), py(R), px(R), py(-R)));
      out.push(arrow("axis", "fill-ink", px(-R), py(0), px(R) + 6, py(0)));
      out.push(arrow("axis", "fill-ink", px(0), py(-R), px(0), py(R) - 4));
      out.push(tx("lab", px(R) + 6, py(0) + 16, it("x"), "middle"));
      out.push(tx("lab", px(0) + 8, py(R) + 10, it("ct"), "start"));
      for (k = -4; k <= 4; k++) {
        if (k === 0) { continue; }
        out.push(ln("tick", px(k), py(0), px(k), py(0) + 4), tx("num", px(k), py(0) + 15, n(k, 0)));
        out.push(ln("tick", px(0) - 4, py(k), px(0), py(k)), tx("num", px(0) - 7, py(k) + 3.5, n(k, 0), "end"));
      }
      out.push(tx("lab", px(-2.6), py(4.1), w.future, "middle"), tx("lab", px(-2.6), py(-4.3), w.past, "middle"));
      out.push(tx("lab", px(-3.4), py(1.0), w.elsewhere, "middle"), tx("lab", px(3.4), py(1.0), w.elsewhere, "middle"));
      // the event P, and the line from O to it
      if (m.say !== "origin") { out.push(ln("path", px(0), py(0), px(x), py(ct))); }
      out.push(circ("dot", px(0), py(0), 3), tx("lab", px(0) + 6, py(0) + 14, it("O"), "start"));
      out.push(circ("dot-a", px(x), py(ct), 4.5));
      out.push(tx("lab a", px(x) + (x > 3.4 ? -8 : 8), py(ct) + (ct > 4 ? 14 : -7), it("P"), x > 3.4 ? "end" : "start"));
      // the numbers at the right
      var xr = 352, kind = { origin: w.origin, lightf: w.on, lightp: w.on, future: w.fut, future0: w.fut, past: w.pst,
        past0: w.pst, "else": w.els, else0: w.els }[m.say];
      out.push(tx("lab", xr, 40, it("x") + " = " + n(x, 1) + " m", "start"));
      out.push(tx("lab", xr, 58, it("ct") + " = " + n(ct, 1) + " m", "start"));
      out.push(tx("lab a", xr, 86, it("s") + "² = " + n(m.s2, 2) + " m²", "start"));
      out.push(tx("lab a", xr, 114, kind, "start"));
      return out.join("");
    },
  };
})());
