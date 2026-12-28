/* E2, chapter 5, fig:opa-gbw. The open-loop gain A(f) = A_0/(1 + i f/f_a) of an op-amp with one pole, A_0 = 10^5.6 =
   398 107 and f_a = f_GBW/A_0, and the closed loop G = A/(1 + A beta_f) of eq:opa-loop, on log scales from 1 Hz to 10
   MHz, as the still program figs/E2/e2-05-gbw.py. The reader sets the ideal gain g = 1/beta_f (by its power of ten),
   the gain-bandwidth product (1 MHz for the MCP6002, 8 MHz for the OPA2134) and a frequency at which to read the gain.
   The start values, g = 100, 1 MHz and 10^4.3 Hz = 19.95 kHz, are near those of ex:opa-gbw: the corner at 10 kHz and
   |G| = 44.8 (the text has 44.7 at 20 kHz exactly). */
phbFigure("opa-gbw", (function () {
  var W = 400, H = 250, X0 = 52, X1 = 372, Y0 = 206, Y1 = 22, A0 = Math.pow(10, 5.6);
  var POW = ["1", "10", "10<tspan class=\"sup\" dy=\"-5\">2</tspan>", "10<tspan class=\"sup\" dy=\"-5\">3</tspan>",
    "10<tspan class=\"sup\" dy=\"-5\">4</tspan>", "10<tspan class=\"sup\" dy=\"-5\">5</tspan>",
    "10<tspan class=\"sup\" dy=\"-5\">6</tspan>", "10<tspan class=\"sup\" dy=\"-5\">7</tspan>"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, rest) {
    return '<tspan class="sub" dx="1" dy="3">' + s + '</tspan><tspan dx="' + (rest ? 3 : 0) + '" dy="-3">' +
      (rest || "\u200b") + "</tspan>";
  }
  // x is log10 f from 0 to 7, y is log10 |G| from -1 to 6
  function X(lg) { return X0 + (X1 - X0) * lg / 7; }
  function Y(lg) { return Y0 - (Y0 - Y1) * (lg + 1) / 7; }
  // the size of the open loop and of the closed loop at the frequency fr, for the product gbw and the gain g
  function aol(fr, gbw) { var x = fr * A0 / gbw; return { re: A0 / (1 + x * x), im: -A0 * x / (1 + x * x) }; }
  function closed(fr, gbw, g) {
    var a = aol(fr, gbw), dr = 1 + a.re / g, di = a.im / g, d2 = dr * dr + di * di;
    return Math.sqrt((a.re * a.re + a.im * a.im) / d2);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gbw = v.gbw * 1e6, g = Math.pow(10, v.lgg), fr = Math.pow(10, v.lgf), G = closed(fr, gbw, g);
      var fc = gbw / g, pct = 100 * G / g, r = fr / fc;
      return { g: g, fc: fc / 1000, Gf: G, pct: pct, fk: fr / 1000,
        say: pct >= 99 ? "flat" : r < 3 ? "corner" : "above" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j;
      var gbw = v.gbw * 1e6, g = m.g;
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      for (k = 0; k <= 7; k++) {
        out.push(ln("grid", X(k), Y0, X(k), Y1), ln("tick", X(k), Y0, X(k), Y0 + 4), tx("num", X(k), Y0 + 15, POW[k]));
        if (k < 7) {
          for (j = 2; j <= 9; j++) { out.push(ln("tick", X(k + Math.log10(j)), Y0, X(k + Math.log10(j)), Y0 + 2)); }
        }
      }
      for (k = 0; k <= 6; k += 2) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 6, Y(k) + 3.5, POW[k], "end"));
      }
      out.push(tx("lab", X0 - 6, Y1 - 10, "|" + it("G") + "|", "start"));
      out.push(tx("lab", X1 + 8, Y0 + 32, it("f") + " (Hz)", "end"));
      // the open loop in ink and the closed loop in the accent colour; each ends where it leaves the picture at the
      // bottom (|G| = 0.1), at the point found between the last two samples, so that no curve runs along the axis
      function trace(gain) {
        var pts = [], lg0 = 0, y0 = Math.log10(gain(1));
        for (var i = 0; i <= 280; i++) {
          var lg = 7 * i / 280, y = Math.log10(gain(Math.pow(10, lg)));
          if (y < -1) {
            if (i > 0) { pts.push(f(X(lg0 + (lg - lg0) * (y0 + 1) / (y0 - y))) + "," + f(Y(-1))); }
            break;
          }
          pts.push(f(X(lg)) + "," + f(Y(y)));
          lg0 = lg; y0 = y;
        }
        return pts.join(" ");
      }
      var po = trace(function (fr) { var a = aol(fr, gbw); return Math.sqrt(a.re * a.re + a.im * a.im); });
      var pc = trace(function (fr) { return closed(fr, gbw, g); });
      out.push('<polyline class="line" points="' + po + '"/>');
      out.push('<polyline class="path" points="' + pc + '"/>');
      out.push(tx("lab", X(0.6), Y(Math.log10(A0)) - 6, it("A") + sub("0", ""), "start"));
      // the corner, and the point read at the chosen frequency
      var lc = Math.log10(gbw / g);
      if (lc <= 7) { out.push(circ("dot", X(lc), Y(Math.log10(g / Math.SQRT2)), 3)); }
      var gl = "1/" + it("β") + sub("f", "= " + t.num(g, g < 10 ? 1 : 0));
      out.push(tx("lab a", X(0.2), Y(Math.log10(g)) - 6, gl, "start"));
      // the point read at the chosen frequency; its value stands in the empty top right corner, above the open loop
      var px = X(v.lgf), py = Y(Math.log10(m.Gf));
      out.push(ln("alt", px, Y0, px, Y1));
      if (m.Gf >= 0.1) { out.push(circ("dot-a", px, py, 3.6)); }   // below 0.1 the point is out of the picture
      out.push(tx("lab a", X1 + 8, Y1 - 10, "|" + it("G") + "| = " + t.num(m.Gf, m.Gf < 10 ? 2 : 1), "end"));
      return out.join("");
    },
  };
})());
