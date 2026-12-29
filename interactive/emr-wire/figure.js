/* R1, chapter 11, fig:emr-densities. A charge moves at u along a wire with a current, as
   figs/R1/r1-11-densities.py. Above, the wire in the frame of the charge: a row of ions (dots) with the spacing
   1/gamma_u and a row of electrons (open circles) with the spacing 1/(gamma_u (1 + u v / c^2)), both in units of
   the spacing in the frame of the wire, and the charge q above it with the force on it. Below, the charge on each
   length against u from -0.9c to 0.9c: the ions gamma_u lambda, the electrons -gamma_u (1 + u v / c^2) lambda and
   their sum (accent), eq:emr-wire-charge, with dots at the value of the slider. The force is F = q u B in the frame
   of the wire and F' = gamma_u q u B in the frame of the charge. The reader sets u and the drift v. The start is
   u = 0.6c, v = 0.2c. */
phbFigure("emr-wire", (function () {
  var W = 460, H = 330;
  var WX0 = 30, WX1 = 430, WY = 70, D0 = 24;
  var GX0 = 70, GX1 = 385, GY0 = 290, GY1 = 140, YMAX = 4;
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
  function arrow(c, h, x1, y1, x2, y2, extra) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 8) return "";
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function gx(u) { return GX0 + (GX1 - GX0) * (u + 0.9) / 1.8; }
  function gy(a) { return (GY0 + GY1) / 2 - (GY0 - GY1) * a / (2 * YMAX); }
  function model(u, v) {
    var g = 1 / Math.sqrt(1 - u * u), i = g, e = -g * (1 + u * v);
    return { gamma: g, ions: i, electrons: e, net: i + e, ratio: g };
  }
  var DOTTED = ' stroke-dasharray="1.5 2.5"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = model(v.u, v.v);
      m.say = Math.abs(m.net) < 1e-12 ? "zero" : (m.net < 0 ? "neg" : "pos");
      return m;
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, x;
      var n = function (x, d) { return t.num(x, d); };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the wire in the frame of the charge
      out.push(ln("line", WX0, WY - 9, WX1, WY - 9), ln("line", WX0, WY + 9, WX1, WY + 9));
      var di = D0 / m.ions, de = -D0 / m.electrons, mid = (WX0 + WX1) / 2;
      for (k = -Math.floor((mid - WX0 - 4) / di); mid + k * di <= WX1 - 4; k++) out.push(dot("dot", mid + k * di, WY - 3.5, 2.4));
      for (k = -Math.floor((mid - WX0 - 4) / de); mid + k * de <= WX1 - 4; k++) {
        x = mid + k * de;
        out.push('<circle class="line" fill="none" cx="' + f(x) + '" cy="' + f(WY + 3.5) + '" r="2.4"/>');
      }
      out.push(tx("lab", WX0, WY + 30, vi ? "dây, trong hệ của điện tích" : "the wire, in the frame of the charge", "start"));
      // the charge and the force on it
      var qx = mid, qy = 31;
      out.push(dot("dot", qx, qy, 3), tx("lab", qx - 8, qy + 4, it("q"), "end"));
      var Fl = Math.min(24, 14 * Math.abs(m.net) / 0.15);
      if (m.net < 0) out.push(arrow("path", "fill-a", qx, qy + 4, qx, qy + 4 + Fl));
      if (m.net > 0) out.push(arrow("path", "fill-a", qx, qy - 4, qx, qy - 4 - Fl));
      // the graph of the charges
      out.push(ln("axis", GX0, GY0, GX1 + 8, GY0), ln("axis", GX0, GY0, GX0, GY1 - 8));
      out.push(ln("muted", GX0, gy(0), GX1, gy(0), DOTTED));
      [-0.9, -0.6, -0.3, 0, 0.3, 0.6, 0.9].forEach(function (a) {
        out.push(ln("tick", gx(a), GY0, gx(a), GY0 + 4), tx("num", gx(a), GY0 + 15, a === 0 ? "0" : t.num(a, 1)));
      });
      [-4, -2, 0, 2, 4].forEach(function (a) {
        out.push(ln("tick", GX0 - 4, gy(a), GX0, gy(a)), tx("num", GX0 - 7, gy(a) + 3.5, a < 0 ? "\u2212" + (-a) : String(a), "end"));
      });
      out.push(tx("lab", GX1 + 8, GY0 + 30, it("u") + "/" + it("c"), "end"));
      out.push(tx("lab", GX0 - 4, GY1 - 16, it("λ") + "′/" + it("λ"), "start"));
      var pi = [], pe = [], pn = [], mm;
      for (k = 0; k <= 180; k++) {
        x = -0.9 + 1.8 * k / 180;
        mm = model(x, v.v);
        pi.push([gx(x), gy(mm.ions)]); pe.push([gx(x), gy(mm.electrons)]); pn.push([gx(x), gy(mm.net)]);
      }
      out.push(poly("line", pi), poly("line", pe), poly("path a", pn));
      out.push(dot("dot", gx(v.u), gy(m.ions), 3), dot("dot", gx(v.u), gy(m.electrons), 3), dot("dot-a", gx(v.u), gy(m.net), 4));
      out.push(tx("lab", GX1 + 4, gy(model(0.9, v.v).ions) + 4, vi ? "ion" : "ions", "start"));
      out.push(tx("lab", GX1 + 4, gy(model(0.9, v.v).electrons) + 4, "electron" + (vi ? "" : "s"), "start"));
      out.push(tx("lab a", GX1 + 4, gy(model(0.9, v.v).net) + 4, vi ? "tổng" : "sum", "start"));
      return out.join("");
    },
  };
})());
