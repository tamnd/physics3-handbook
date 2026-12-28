/* R1, chapter 5, fig:std-axes. The axes of a moving frame on the spacetime diagram of S, as figs/R1/r1-05-axes.py,
   eq:std-axes and eq:std-tilt. The frame S' moves at beta c along x. Its ct' axis is the line x = beta ct and its x'
   axis the line ct = beta x; each turns by theta = arctan(beta) toward the ray of light, and they meet at
   90 - 2 theta degrees. The marks on the axes of S' are its kilometres, at the events (beta gamma k, gamma k) and
   (gamma k, beta gamma k), which lie gamma sqrt(1 + beta^2) km from the origin on the paper. The reader sets the speed
   and an event (x, t) in S, with ct = 0.299792458 km per microsecond; the dashed lines through the event, parallel to
   the axes of S', cross them at ct' and x' (eq:lrt-boost), and c^2t^2 - x^2 is the same in both frames
   (eq:lrt-invariant). Both axes use one scale, 40 px per km, so that light runs at 45 degrees. The start values are
   the flash of ex:lrt-flash: 0.6c, 1.20 km and 10.0 us, so ct' = 2.85 km and x' = -0.75 km. */
phbFigure("std-axes", (function () {
  var W = 470, H = 290, C = 0.299792458;                     // km per microsecond
  var X0 = 160, Y0 = 214, K = 40;                            // the origin in px, and px per km
  var XL = -3.6, XR = 3.6, YB = -1.6, YT = 4.8;              // the window of the diagram, in km
  var WORDS = {
    en: { at: "S′ at ", rest: "S′ at rest" },
    vi: { at: "S′ ở ", rest: "S′ đứng yên" },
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
  // an arrow from (x1, y1) to (x2, y2) in px with a head of 7 px; the line in the class c, the head in h
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  // the part of the line through p with the direction d (in km) that lies in the window, or null
  function clip(p, d) {
    var lo = -1e9, hi = 1e9, i, a = [p[0], p[1]], e = [d[0], d[1]], mn = [XL, YB], mx = [XR, YT];
    for (i = 0; i < 2; i++) {
      if (Math.abs(e[i]) < 1e-12) {
        if (a[i] < mn[i] || a[i] > mx[i]) { return null; }
      } else {
        var s1 = (mn[i] - a[i]) / e[i], s2 = (mx[i] - a[i]) / e[i];
        lo = Math.max(lo, Math.min(s1, s2));
        hi = Math.min(hi, Math.max(s1, s2));
      }
    }
    return lo < hi ? [lo, hi] : null;
  }
  function inside(x, ct) { return x >= XL && x <= XR && ct >= YB && ct <= YT; }
  // the segment from p to q (km), cut to the window
  function seg(c, p, q) {
    var r = clip(p, [q[0] - p[0], q[1] - p[1]]);
    if (!r) { return ""; }
    var a = Math.max(r[0], 0), b = Math.min(r[1], 1);
    if (a >= b) { return ""; }
    return ln(c, px(p[0] + a * (q[0] - p[0])), py(p[1] + a * (q[1] - p[1])),
      px(p[0] + b * (q[0] - p[0])), py(p[1] + b * (q[1] - p[1])));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), x = v.x, ct = C * v.t;
      var th = Math.atan(Math.abs(b)) * 180 / Math.PI;
      return {
        th: th, open: 90 - 2 * th, gamma: g, unit: g * Math.sqrt(1 + b * b),
        xp: g * (x - b * ct), ctp: g * (ct - b * x), s2: ct * ct - x * x,
        say: b === 0 ? "rest" : (b > 0 ? "right" : "left"),
      };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], out = [], k, b = v.beta, g = m.gamma;
      var n = function (x, d) {                               // a true minus, and no minus before a zero
        var s = t.num(x, d);
        return /[1-9]/.test(s) ? s.replace("-", "\u2212") : s.replace("-", "");
      };
      var x = v.x, ct = C * v.t, km = " km";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the rays of light through the origin
      out.push(seg("ref", [-5, -5], [5, 5]), seg("ref", [5, -5], [-5, 5]));
      // the axes of S, with a mark at each kilometre
      out.push(arrow("axis", "fill-ink", px(XL), py(0), px(XR) + 4, py(0)));
      out.push(arrow("axis", "fill-ink", px(0), py(YB), px(0), py(YT) - 4));
      out.push(tx("lab", px(XR) + 8, py(0) + 4, it("x"), "start"));
      out.push(tx("lab", px(0) - 6, py(YT) + 12, it("ct"), "end"));
      for (k = -3; k <= 3; k++) {
        if (k === 0) { continue; }
        out.push(ln("tick", px(k), py(0), px(k), py(0) + 4), tx("num", px(k), py(0) + 15, n(k, 0)));
      }
      for (k = -1; k <= 4; k++) {
        if (k === 0) { continue; }
        out.push(ln("tick", px(0) - 4, py(k), px(0), py(k)), tx("num", px(0) - 7, py(k) + 3.5, n(k, 0), "end"));
      }
      // the dashed lines through the event, parallel to the axes of S', to the points where they cross them
      var ft = [b * g * m.ctp, g * m.ctp], fx = [g * m.xp, b * g * m.xp];
      out.push(seg("alt", [x, ct], ft), seg("alt", [x, ct], fx));
      // the axes of S', with their kilometres
      var rt = clip([0, 0], [b, 1]), rx = clip([0, 0], [1, b]);
      out.push(ln("path", px(b * rt[0]), py(rt[0]), px(b * (rt[1] - 0.3)), py(rt[1] - 0.3)));
      out.push(arrow("path", "fill-a", px(b * (rt[1] - 0.3)), py(rt[1] - 0.3), px(b * rt[1]), py(rt[1])));
      out.push(ln("path", px(rx[0]), py(b * rx[0]), px(rx[1] - 0.3), py(b * (rx[1] - 0.3))));
      out.push(arrow("path", "fill-a", px(rx[1] - 0.3), py(b * (rx[1] - 0.3)), px(rx[1]), py(b * rx[1])));
      var lt = b > 0.55 ? "end" : (b < -0.55 ? "start" : "middle"), dt = b > 0.55 ? -8 : (b < -0.55 ? 8 : 0);
      out.push(tx("lab a", px(b * rt[1]) + dt, py(rt[1]) + (lt === "middle" ? -6 : 10), it("ct") + "′", lt));
      var bot = b * rx[1] < YB + 1e-9;                         // the x' axis leaves the window at the bottom
      out.push(tx("lab a", px(rx[1]) + (bot ? 8 : 4), py(b * rx[1]) + (bot ? 4 : (b < 0 ? 14 : -8)), it("x") + "′", "start"));
      var d = 3.5 / Math.sqrt(1 + b * b);
      for (k = -8; k <= 8; k++) {
        if (k === 0) { continue; }
        var tk = [b * g * k, g * k], xk = [g * k, b * g * k];
        if (inside(tk[0], tk[1])) { out.push(ln("path", px(tk[0]) - d, py(tk[1]) - d * b, px(tk[0]) + d, py(tk[1]) + d * b)); }
        if (inside(xk[0], xk[1])) { out.push(ln("path", px(xk[0]) + d * b, py(xk[1]) + d, px(xk[0]) - d * b, py(xk[1]) - d)); }
      }
      if (inside(ft[0], ft[1])) { out.push(circ("dot-a", px(ft[0]), py(ft[1]), 2.5)); }
      if (inside(fx[0], fx[1])) { out.push(circ("dot-a", px(fx[0]), py(fx[1]), 2.5)); }
      // the event
      out.push(circ("dot", px(x), py(ct), 4));
      out.push(tx("lab", px(x) + (x > 2.4 ? -7 : 7), py(ct) - 6, it("F"), x > 2.4 ? "end" : "start"));
      // the numbers at the right
      var xr = 336;
      out.push(tx("lab a", xr, 40, b === 0 ? w.rest : w.at + n(b, 2) + it("c"), "start"));
      out.push(tx("lab", xr, 68, it("x") + " = " + n(x, 2) + km, "start"));
      out.push(tx("lab", xr, 86, it("ct") + " = " + n(ct, 2) + km, "start"));
      out.push(tx("lab a", xr, 114, it("x") + "′ = " + n(m.xp, 2) + km, "start"));
      out.push(tx("lab a", xr, 132, it("ct") + "′ = " + n(m.ctp, 2) + km, "start"));
      out.push(tx("lab", xr, 160, it("θ") + " = " + n(m.th, 1) + "°", "start"));
      return out.join("");
    },
  };
})());
