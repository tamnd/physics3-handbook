/* R1, chapter 9, fig:cld-compton. Compton scattering of a photon of energy E on a free electron at rest, with
   m c^2 = 510.999 keV [navas2024] and h c = 1239.842 keV pm. By eq:cld-compton-energy the scattered photon has
   E' = E / (1 + (E / m c^2) (1 - cos theta)), and by eq:cld-compton its wavelength grows by
   (h / m c) (1 - cos theta), with h / m c = 2.42631 pm. The reader sets the angle theta and log10(E/keV). Left, the
   share E'/E against theta for that E, with a dot at theta, as figs/R1/r1-09-compton.py. Right, the momenta: the
   photon p in, the photon p' out at theta, and the electron p - p', drawn to one scale in which p has a fixed
   length. Below, E', the kinetic energy K = E - E' of the electron, and the wavelengths. The start value is
   theta = 90 degrees and E = 10^2.821 = 662.2 keV, near the gamma ray of caesium 137 of ex:cld-compton-90. */
phbFigure("cld-compton", (function () {
  var W = 460, H = 300, MC2 = 510.99895, HC = 1239.84198;
  var X0 = 50, X1 = 220, Y0 = 200, Y1 = 50, OX = 320, OY = 120, L = 62;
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
  function poly(c, pts) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"/>';
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 8) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function share(E, deg) { return 1 / (1 + E / MC2 * (1 - Math.cos(deg * Math.PI / 180))); }
  function gx(deg) { return X0 + (X1 - X0) * deg / 180; }
  function gy(s) { return Y0 + (Y1 - Y0) * s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = Math.pow(10, v.le), s = share(E, v.th), Ep = E * s, lam = HC / E, lamp = HC / Ep;
      var say = v.th === 0 ? "zero" : (Ep < 0.5 * E ? "most" : "shift");
      return { E: E, Ep: Ep, K: E - Ep, s: s, lam: lam, lamp: lamp, dlam: lamp - lam, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi";
      var n = function (x, d) {          // every number here is positive; 10 000 and above get a space
        var r = t.num(x, d), i = r.search(/[.,]|$/);
        return i > 4 ? r.slice(0, i - 3) + "\u2009" + r.slice(i - 3) : r;
      };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the graph of E'/E against theta
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      [0, 90, 180].forEach(function (d) {
        out.push(ln("tick", gx(d), Y0, gx(d), Y0 + 4), tx("num", gx(d), Y0 + 15, String(d)));
      });
      [0, 0.5, 1].forEach(function (s) {
        out.push(ln("tick", X0 - 4, gy(s), X0, gy(s)), tx("num", X0 - 7, gy(s) + 3.5, s === 0.5 ? n(0.5, 1) : String(s), "end"));
      });
      out.push(tx("lab", X1, Y0 + 30, it("θ") + " (°)", "end"));
      out.push(tx("lab", X0 - 4, Y1 - 18, it("E") + "′/" + it("E"), "start"));
      var pts = [];
      for (k = 0; k <= 180; k++) { pts.push([gx(k), gy(share(m.E, k))]); }
      out.push(poly("path a", pts), dot("dot-a", gx(v.th), gy(m.s), 3.6));
      // the momenta, to one scale: p in along x, p' out at theta, the electron p - p'
      var c = Math.cos(v.th * Math.PI / 180), sn = Math.sin(v.th * Math.PI / 180);
      var px = OX + L, qx = OX + L * m.s * c, qy = OY - L * m.s * sn;
      out.push(arrow("line", "fill-ink", OX - L, OY, OX - 3, OY), tx("lab", OX - L / 2, OY + 16, it("p") + (vi ? " tới" : " in")));
      out.push(arrow("path", "fill-a", OX, OY, qx, qy));
      out.push(arrow("muted", "fill-ink", OX, OY, OX + L * (1 - m.s * c), OY + L * m.s * sn));
      out.push(dot("dot", OX, OY, 2.4));
      out.push(tx("lab a", qx + (c > 0.3 ? 8 : (c < -0.3 ? -8 : 0)), qy - 8, it("p") + "′", c > 0.3 ? "start" : (c < -0.3 ? "end" : "middle")));
      // the name of the electron: beside the middle of the shaft, on the side away from p', or past the tip when short
      var ex = L * (1 - m.s * c), ey = L * m.s * sn, ed = Math.hypot(ex, ey);
      if (v.th > 0 && ed >= 8) {
        var eux = ex / ed, euy = ey / ed, lx, ly, an = "start";
        if (ed < 30) {
          lx = OX + ex + 9 * eux; ly = OY + ey + 9 * euy + 4;
          if (eux < 0.3) { an = "middle"; ly += 8; }
        } else {
          lx = OX + ex / 2 + 11 * euy; ly = OY + ey / 2 - 11 * eux + 4;
        }
        out.push(tx("lab", lx, ly, it("p") + sub("e"), an));
      }
      // the numbers
      var c1 = 20, c2 = 250;
      out.push(tx("lab", c1, 250, it("E") + " = " + n(m.E, 1) + " keV", "start"));
      out.push(tx("lab a", c2, 250, it("E") + "′ = " + n(m.Ep, 1) + " keV", "start"));
      out.push(tx("lab", c1, 268, it("θ") + " = " + n(v.th, 0) + "°", "start"));
      out.push(tx("lab", c2, 268, "electron: " + it("K") + " = " + n(m.K, 1) + " keV", "start"));
      out.push(tx("lab", c1, 286, it("λ") + " = " + n(m.lam, 3) + " pm", "start"));
      out.push(tx("lab a", c2, 286, it("λ") + "′ − " + it("λ") + " = " + n(m.dlam, 3) + " pm", "start"));
      return out.join("");
    },
  };
})());
