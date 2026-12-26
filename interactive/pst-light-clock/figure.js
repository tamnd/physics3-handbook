/* R1, chapter 2, fig:pst-light-clock. A light clock with mirrors L = 0.15 m apart, as figs/R1/r1-02-light-clock.py.
   At the left the clock at rest, with the light up and down and the tick T0 = 2L/c. At the right the same clock on
   the platform, moving at beta c: it is drawn at the start of a tick, at half a tick and at the end, and the light
   runs along the two slanted sides of length cT/2. The scale is 500 px for 1 m in both parts, so the shift of the
   clock, beta c T = beta gamma 2L, is to scale; at beta = 0.9 it is 0.62 m, 310 px. The start value beta = 0.6 is
   the still picture (b). */
phbFigure("pst-light-clock", (function () {
  var W = 470, H = 230, C = 0.299792458, L = 0.15, S = 500, XR = 50, X0 = 130, Y0 = 170, MW = 26;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + (c === "path" ? "fill-a" : c) + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  // the two mirrors with their middle at x, in the class c
  function mirrors(c, x) {
    return ln(c, x - MW / 2, Y0, x + MW / 2, Y0) + ln(c, x - MW / 2, Y0 - S * L, x + MW / 2, Y0 - S * L);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), t0 = 2 * L / C;
      return { beta: b, gamma: g, t0: t0, T: g * t0, say: b === 0 ? "rest" : "moving" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", b = v.beta;
      var n = t.num;                                   // the decimal mark and the minus sign of the page
      var top = Y0 - S * L, half = S * b * C * m.T / 2;   // px, the shift of the clock in half a tick
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the clock at rest
      out.push(mirrors("line", XR));
      out.push(arrow("path", XR - 4, Y0, XR - 4, top), arrow("path", XR + 4, top, XR + 4, Y0));
      out.push(tx("lab", XR, top - 10, vi ? "đứng yên" : "at rest"));
      out.push(tx("num", XR, Y0 + 20, it("T") + sub("0") + " = " + n(m.t0, 2) + " ns"));
      out.push(ln("ref", 92, 20, 92, H - 10));
      // the moving clock at three moments
      out.push(mirrors("muted", X0), mirrors("muted", X0 + 2 * half), mirrors("line", X0 + half));
      if (b > 0) {
        out.push(arrow("path", X0, Y0, X0 + half, top), arrow("path", X0 + half, top, X0 + 2 * half, Y0));
        out.push(ln("ref", X0 + half, Y0, X0 + half, top));
        out.push(tx("lab", X0 + half / 2 - 6, (Y0 + top) / 2, it("cT") + "/2", "end"));
        out.push(tx("lab", X0 + half + 6, (Y0 + top) / 2 + 4, it("L"), "start"));
        out.push(arrow("vel", X0, 22, X0 + 30 + 40 * b, 22));
        out.push(tx("lab vel", X0 + 36 + 40 * b, 26, n(b, 2) + it("c"), "start"));
      } else {
        out.push(arrow("path", X0 - 4, Y0, X0 - 4, top), arrow("path", X0 + 4, top, X0 + 4, Y0));
        out.push(tx("lab", X0 + 10, (Y0 + top) / 2 + 4, it("L"), "start"));
      }
      out.push(tx("num", X0, Y0 + 20, it("T") + " = " + n(m.T, 2) + " ns", "start"));
      out.push(tx("lab", X0 - MW / 2, top - 10, vi ? "trên sân ga" : "on the platform", "start"));
      return out.join("");
    },
  };
})());
