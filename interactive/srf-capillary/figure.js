/* B1, chapter 8, fig:srf-tubes. A glass tube of inner radius r stands in water at 20 °C or in mercury, cut through
   along its axis. The reader sets r, the contact angle theta_c and the liquid. The column stands at the height of
   Jurin's law (eq:srf-jurin), h = 2 gamma cos(theta_c)/(rho g r), above the level outside, or below it when
   theta_c is above 90°. Water: gamma = 0.0727 N/m, rho = 998.2 kg/m^3, so 2 l_c^2 = 1.4848e-5 m^2 (LC2 of
   figs/B1/_b1_08.py); mercury: gamma = 0.465 N/m, rho = 13600 kg/m^3 (exr:srf-mercury); g = 9.81 m/s^2. The
   heights are to scale, 1.4 px for each millimetre; the width of the tube is not, and the meniscus is drawn as
   the arc that meets the wall at theta_c. */
phbFigure("srf-capillary", (function () {
  var G = 9.81, LIQ = [{ g: 0.0727, rho: 998.2 }, { g: 0.465, rho: 13600 }];
  var W = 440, H = 300, YS = 150, PX = 1.4, XC = 160, TL = 30, TR = 290, FLOOR = 285, TTOP = 28, TBOT = 265;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  function head(x, y, dir) {   // an arrowhead at (x, y) pointing up (dir = -1) or down (dir = 1)
    return '<polygon class="vel head" points="' + f(x) + "," + f(y) + " " + f(x - 3.5) + "," + f(y - 7 * dir) + " " +
      f(x + 3.5) + "," + f(y - 7 * dir) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = LIQ[v.liq > 0.5 ? 1 : 0], th = v.theta * Math.PI / 180, c = Math.cos(th);
      if (Math.abs(c) < 1e-9) c = 0;
      var h = 2 * L.g * c / (L.rho * G * v.r * 1e-3) * 1000;   // mm
      return { h: h, hd: -h, cos: c, say: c > 0 ? "rise" : c < 0 ? "fall" : "flat" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", hg = v.liq > 0.5, fill = hg ? "fill-grid" : "fill-soft";
      var out = [rect("bg", 0, 0, W, H)];
      var a = 3 + 6 * v.r, th = v.theta * Math.PI / 180;
      var sag = a * Math.tan(Math.PI / 4 - th / 2);     // depth of the middle of the meniscus below the wall contact
      var ymid = YS - m.h * PX, yc = ymid - sag;
      out.push(rect(fill, TL, YS, TR - TL, FLOOR - YS));
      out.push(rect("bg", XC - a, TTOP, 2 * a, TBOT - TTOP));
      out.push('<path class="' + fill + '" d="M' + f(XC - a) + "," + f(TBOT) + " L" + f(XC - a) + "," + f(yc) + " Q" +
        f(XC) + "," + f(yc + 2 * sag) + " " + f(XC + a) + "," + f(yc) + " L" + f(XC + a) + "," + f(TBOT) + ' Z"/>');
      out.push(ln("line", TL, YS, XC - a - 3, YS), ln("line", XC + a + 3, YS, TR, YS));
      out.push('<path class="path" d="M' + f(XC - a) + "," + f(yc) + " Q" + f(XC) + "," + f(yc + 2 * sag) + " " +
        f(XC + a) + "," + f(yc) + '"/>');
      out.push(rect("body", XC - a - 3, TTOP, 3, TBOT - TTOP), rect("body", XC + a, TTOP, 3, TBOT - TTOP));
      out.push('<polyline class="line" points="' + f(TL) + ",100 " + f(TL) + "," + f(FLOOR) + " " + f(TR) + "," +
        f(FLOOR) + " " + f(TR) + ',100"/>');
      // the height h, from the level outside to the middle of the meniscus
      var xd = 322;
      out.push(ln("ref", TR, YS, xd + 8, YS), ln("ref", XC + a + 3, ymid, xd + 8, ymid));
      if (Math.abs(ymid - YS) > 16) {
        var dir = ymid < YS ? -1 : 1;
        out.push(ln("vel", xd, YS, xd, ymid - 6 * dir), head(xd, ymid, dir));
      }
      out.push(tx("lab", xd + 14, (YS + ymid) / 2 + 4, it("h") + " = " + t.num(m.h, 2) + " mm", "start"));
      out.push(tx("lab", TL + 6, YS + 22, hg ? (vi ? "thủy ngân" : "mercury") : (vi ? "nước" : "water"), "start"));
      out.push(tx("lab", TL + 6, YS + 40, it("θ") + sub("c", " = " + t.num(v.theta, 0) + "°"), "start"));
      out.push(tx("lab", TL + 6, YS + 58, it("r") + " = " + t.num(v.r, 2) + " mm", "start"));
      return out.join("");
    },
  };
})());
