/* E1, chapter 7, fig:mag-circle. A charge on a circle in a uniform field into the page, as in figs/E1/e1-07-circle.py:
   crosses on a grid of step 0.5 over (-1.75..1.75) × (-1.5..1.5), left out near the circle and the centre; the charge
   at 270, 30 and 210 degrees with v along the circle and F toward the centre; the radius r drawn at 150 degrees. A
   positive charge goes round against the turn of a clock, a negative one with it. The circle of the still picture,
   1.0 unit for the proton of ex:mag-proton-orbit (K = 1.0 MeV, B = 30 µT), stays in grey; the live circle has the
   radius r/r0 in the same units, r = mv/(|q|B) with v = sqrt(2K/m) (eq:mag-radius), and T = 2 pi m/(|q|B)
   (eq:mag-period). The constants are those of _e1_07.py: e = 1.602176634e-19 C, m_p = 1.67262192595e-27 kg. The
   arrows of v and F keep the lengths of the still picture (0.52 and 0.5) and shrink with a small circle. */
phbFigure("charge-motion", (function () {
  var E = 1.602176634e-19, MP = 1.67262192595e-27, MEV = 1e6 * E;
  var S = 64, W = 300, H = 244, X0 = 146, Y0 = 110;
  function X(x) { return X0 + S * x; }
  function Y(y) { return Y0 - S * y; }
  function orbit(K, B) {
    var v = Math.sqrt(2 * K * MEV / MP);
    return { v: v, r: MP * v / (E * B * 1e-6), T: 2 * Math.PI * MP / (E * B * 1e-6) };
  }
  var R0 = orbit(1, 30).r;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(7, 0.6 * n), w = h * 0.5, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var o = orbit(v.K, v.B);
      return { K: v.K, B: v.B, q: v.q, v: o.v / 1e7, r: o.r / 1e3, T: o.T * 1e3, f: 1 / o.T, say: v.q > 0 ? "ccw" : "cw" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x, y, k;
      var r = orbit(v.K, v.B).r / R0, q = v.q > 0 ? 1 : -1, sc = Math.min(1, r);
      // the segments of the arrows, so that the crosses of the field keep clear of them
      var segs = [], DEG = [270, 30, 210], c0 = 0.13, lv = 0.52 * sc, lf = 0.5 * sc;
      DEG.forEach(function (deg) {
        var a = deg * Math.PI / 180, ux = Math.cos(a), uy = Math.sin(a), px = r * ux, py = r * uy;
        segs.push([px - uy * q * c0, py + ux * q * c0, px - uy * q * (c0 + lv), py + ux * q * (c0 + lv)]);
        segs.push([px, py, px - (c0 + lf) * ux, py - (c0 + lf) * uy]);
      });
      function near(x, y) {
        return segs.some(function (g) {
          var dx = g[2] - g[0], dy = g[3] - g[1], u = ((x - g[0]) * dx + (y - g[1]) * dy) / (dx * dx + dy * dy);
          u = Math.max(0, Math.min(1, u));
          return Math.hypot(x - g[0] - u * dx, y - g[1] - u * dy) < 0.2;
        });
      }
      // the field into the page
      for (x = -1.75; x <= 1.75 + 1e-9; x += 0.5) {
        for (y = -1.5; y <= 1.5 + 1e-9; y += 0.5) {
          var d = Math.sqrt(x * x + y * y);
          if (Math.abs(d - r) < 0.2 || Math.abs(d - 1) < 0.12 || d < 0.15 || near(x, y)) continue;
          out.push(ln("force", X(x) - 2.4, Y(y) - 2.4, X(x) + 2.4, Y(y) + 2.4), ln("force", X(x) - 2.4, Y(y) + 2.4, X(x) + 2.4, Y(y) - 2.4));
        }
      }
      out.push(tx("lab a", X(1.8) + 4, Y(1.5) + 4, bold("B"), "start"));
      // the circle of the still picture in grey, and the live circle
      if (Math.abs(r - 1) > 0.02) out.push(circ("muted", X(0), Y(0), S));
      out.push(circ("line", X(0), Y(0), S * r), circ("dot", X(0), Y(0), 1.6));
      var a150 = 150 * Math.PI / 180;
      out.push('<line class="alt" x1="' + f(X(0)) + '" y1="' + f(Y(0)) + '" x2="' + f(X(r * Math.cos(a150))) + '" y2="' +
        f(Y(r * Math.sin(a150))) + '"/>');
      out.push(tx("lab", X(0.5 * r * Math.cos(a150)), Y(0.5 * r * Math.sin(a150)) - 5, it("r")));
      // the charge at three points, with v along the circle and F toward the centre
      DEG.forEach(function (deg) {
        var a = deg * Math.PI / 180, px = r * Math.cos(a), py = r * Math.sin(a), tx_ = -Math.sin(a) * q, ty = Math.cos(a) * q;
        var ux = Math.cos(a), uy = Math.sin(a);
        out.push(arrow("vel", X(px + c0 * tx_), Y(py + c0 * ty), X(px + (c0 + lv) * tx_), Y(py + (c0 + lv) * ty)));
        out.push(arrow("force", X(px - c0 * ux), Y(py - c0 * uy), X(px - (c0 + lf) * ux), Y(py - (c0 + lf) * uy)));
        out.push(circ(q > 0 ? "soft" : "body", X(px), Y(py), 0.11 * S));
        out.push(tx(q > 0 ? "num a" : "num", X(px), Y(py) + 3.5, q > 0 ? "+" : "−"));
        if (deg === 270) {
          out.push(tx("lab", X(px + (c0 + lv / 2) * tx_), Y(py) + 16, bold("v")));
          out.push(tx("lab", X(px) + 6, Y(py - (c0 + lf / 2) * uy) + 4, bold("F"), "start"));
        }
      });
      out.push(tx("num", X(0), H - 8, it("K") + " = " + t.num(v.K, 1) + " MeV, " + it("B") + " = " + t.num(v.B, 0) +
        " µT, " + it("q") + " = " + (q > 0 ? "+" : "−") + it("e")));
      return out.join("");
    },
  };
})());
