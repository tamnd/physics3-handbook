/* R1, chapter 7, fig:fvc-opening. The three arrows of the opening on the diagram of a frame S' that moves at beta c
   along x, as panel (b) of figs/R1/r1-07-opening.py. In S the arrows from the departure of the ship are A = (5, 4) to
   the arrival, L = (4, 4) to the flash of light at the planet and B = (2, 4) to the beacon, in years and light years.
   The boost of eq:fvc-boost gives their components in S'. The norms stay 9, 0 and -12 and A.B stays -6
   (ex:fvc-three-arrows). The time component of B is gamma (2 - 4 beta): zero at 0.5c, negative above it, so in the
   frames faster than 0.5c the beacon flashes before the departure (exr:fvc-beacon). Both axes use one scale, chosen so
   that the three arrows fill the diagram. The start values are those of the figure: 0.6c, with A = (3.25, 1.25),
   L = (2, 2) and B = (-0.5, 3.5). */
phbFigure("fvc-components", (function () {
  var W = 470, H = 300;
  var X0 = 58, XR = 250, YT = 26, YB = 272;                  // the origin across, and the edges of the diagram in px
  var STEPS = [1, 2, 5];
  var WORDS = {
    en: { x: " (light years)", ct: " (years)", at: "S′ at ", rest: "S′ at rest in S" },
    vi: { x: " (năm ánh sáng)", ct: " (năm)", at: "S′ ở ", rest: "S′ đứng yên trong S" },
  };
  function f(x) { return Number(x).toFixed(2); }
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b);
      var a0 = g * (5 - 4 * b), a1 = g * (4 - 5 * b), l0 = g * (4 - 4 * b), b0 = g * (2 - 4 * b), b1 = g * (4 - 2 * b);
      var say = b === 0 ? "rest" : (Math.abs(b0) < 1e-9 ? "once" : (b0 > 0 ? "after" : "before"));
      return {
        gamma: g, a0: a0, a1: a1, l0: l0, b0: b0, b1: b1,
        nA: a0 * a0 - a1 * a1, nL: l0 * l0 - l0 * l0, nB: b0 * b0 - b1 * b1, ab: a0 * b0 - a1 * b1, say: say,
      };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], out = [], k, b = v.beta, vi = t.lang === "vi";
      var n = function (x, d) {                               // a true minus, and no minus before a zero
        var s = t.num(x, d);
        return /[1-9]/.test(s) ? s.replace("-", "\u2212") : s.replace("-", "");
      };
      var lo = Math.min(0, m.b0), mx = Math.max(m.a1, m.b1), top = m.a0;
      var K = Math.min((XR - X0) / (mx + 0.5), (YB - YT - 14) / (top - lo + 1.0));
      var Y0 = YB - K * (0.35 - lo) - (lo < 0 ? 0 : 6);
      var px = function (x) { return X0 + K * x; }, py = function (ct) { return Y0 - K * ct; };
      var span = Math.max(mx, top - lo), st = STEPS.filter(function (s) { return span / s <= 6; })[0];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the rays of light through the origin, cut to the diagram
      var xl = (X0 - 14 - X0) / K, xr = mx + 0.3, yb = (Y0 - YB) / K, yt = top + 0.3;
      var up = Math.min(xr, yt), dn = Math.min(-yb, xr), ul = Math.min(-xl, yt), dl = Math.min(-xl, -yb);
      out.push(ln("ref", px(-dl), py(-dl), px(up), py(up)), ln("ref", px(-ul), py(ul), px(dn), py(-dn)));
      // the axes of S', with their names and ticks
      var xe = px(mx) + 22, ye = py(top) - 26;
      out.push(arrow("axis", "fill-ink", X0 - 8, Y0, xe, Y0), arrow("axis", "fill-ink", X0, YB, X0, ye));
      out.push(tx("lab", xe + 5, Y0 + 4, it("x") + "′" + w.x, "start"));
      out.push(tx("lab", X0 + 7, ye + 8, it("ct") + "′" + w.ct, "start"));
      var below = m.b0 >= 0;                                  // the numbers of the x' axis go where B is not
      for (k = 1; k * st <= mx + 1e-9; k++) {
        out.push(ln("tick", px(k * st), Y0, px(k * st), Y0 + (below ? 4 : -4)));
        out.push(tx("num", px(k * st), Y0 + (below ? 15 : -7), n(k * st, 0)));
      }
      for (k = Math.ceil(lo / st); k * st <= top + 1e-9; k++) {
        if (k === 0) { continue; }
        out.push(ln("tick", X0 - 4, py(k * st), X0, py(k * st)));
        out.push(tx("num", X0 - 7, py(k * st) + 3.5, n(k * st, 0), "end"));
      }
      // the three arrows
      out.push(arrow("line", "fill-ink", X0, Y0, px(m.l0), py(m.l0)));
      out.push(arrow("line", "fill-ink", X0, Y0, px(m.b1), py(m.b0)));
      out.push(arrow("path", "fill-a", X0, Y0, px(m.a1), py(m.a0)));
      out.push(circ("dot", X0, Y0, 3));
      if (K * (m.a0 - m.a1) > 20) { out.push(tx("lab a", px(m.a1) + 7, py(m.a0) + 4, it("A"), "start")); }
      else { out.push(tx("lab a", px(m.a1), py(m.a0) - 7, it("A"))); }   // near the ray of light: above the tip
      out.push(tx("lab", px(m.l0) + 6, py(m.l0) + 12, it("L"), "start"));
      out.push(tx("lab", px(m.b1) + 7, py(m.b0) + (m.b0 >= 0 ? -6 : 13), it("B"), "start"));  // off the x' axis
      // the numbers at the right
      var xr2 = 366, sep = vi ? "; " : ", ", y = 44;
      out.push(tx("lab a", xr2, y, b === 0 ? w.rest : w.at + n(b, 2) + it("c"), "start"));
      var rows = [
        ["lab a", it("A") + ": " + n(m.a0, 2) + sep + n(m.a1, 2)],
        ["lab", it("L") + ": " + n(m.l0, 2) + sep + n(m.l0, 2)],
        ["lab", it("B") + ": " + n(m.b0, 2) + sep + n(m.b1, 2)],
        null,
        ["lab a", it("A") + "·" + it("A") + " = " + n(m.nA, 2)],
        ["lab", it("L") + "·" + it("L") + " = " + n(m.nL, 2)],
        ["lab", it("B") + "·" + it("B") + " = " + n(m.nB, 2)],
        ["lab", it("A") + "·" + it("B") + " = " + n(m.ab, 2)],
      ];
      y += 10;
      rows.forEach(function (r) {
        y += r ? 18 : 10;
        if (r) { out.push(tx(r[0], xr2, y, r[1], "start")); }
      });
      return out.join("");
    },
  };
})());
