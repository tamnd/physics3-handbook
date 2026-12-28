/* E2, chapter 5, fig:opa-gain-vs-a. The closed-loop gain G = A_0/(1 + A_0 beta_f) of eq:opa-loop against the
   open-loop gain A_0 on a log scale from 1 to 10^6, as the still program figs/E2/e2-05-gain-vs-a.py. The reader sets
   A_0 (by its power of ten lg) and the ideal gain g = 1/beta_f. The shaded band is the range of the MCP6002, 25 100 to
   398 000 [microchip2020mcp6002]. The difference of the inputs is v_out/A_0 for the output of 2.2 V of the opening
   (0.20 V in, gain 11). The start values, A_0 = 10^5.6 = 398 000 and g = 11, are the typical chip of the text. */
phbFigure("opa-golden-rules", (function () {
  var W = 400, H = 240, X0 = 52, X1 = 352, Y0 = 196, Y1 = 30, VOUT = 2.2, AMIN = 25100, ATYP = 398000;
  var POW = ["1", "10", "10<tspan class=\"sup\" dy=\"-5\">2</tspan>", "10<tspan class=\"sup\" dy=\"-5\">3</tspan>",
    "10<tspan class=\"sup\" dy=\"-5\">4</tspan>", "10<tspan class=\"sup\" dy=\"-5\">5</tspan>",
    "10<tspan class=\"sup\" dy=\"-5\">6</tspan>"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // a subscript, then the rest of the label back on the line, a little apart
  function sub(s, rest) {
    return '<tspan class="sub" dx="1" dy="3">' + s + '</tspan><tspan dx="' + (rest ? 3 : 0) + '" dy="-3">' +
      (rest || "") + "</tspan>";
  }
  function X(lg) { return X0 + (X1 - X0) * lg / 6; }
  // the closed-loop gain for the open-loop gain a and the ideal gain g
  function gain(a, g) { return a / (1 + a / g); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.pow(10, v.lga), loop = a / v.g, G = gain(a, v.g), short = 100 / (1 + loop);
      return { A0: a, loop: loop, G: G, short: short, dv: 1e6 * VOUT / a, g: v.g,
        say: short < 0.1 ? "good" : short < 10 ? "fair" : "poor" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j;
      var gmax = 1.1 * v.g;
      function Y(y) { return Y0 - (Y0 - Y1) * y / gmax; }
      // the range of the MCP6002, shaded, with its name
      var lo = Math.log10(AMIN), hi = Math.log10(ATYP);
      out.push('<rect class="fill-soft" x="' + f(X(lo)) + '" y="' + f(Y1 - 8) + '" width="' + f(X(hi) - X(lo)) +
        '" height="' + f(Y0 - Y1 + 8) + '"/>');
      out.push(tx("lab muted", X((lo + hi) / 2), Y(0.62 * v.g), "MCP6002"));
      // the axes, with a tick at each power of ten and the ticks of 2 to 9 between them
      out.push(ln("axis", X0, Y0, X1 + 10, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      for (k = 0; k <= 6; k++) {
        out.push(ln("tick", X(k), Y0, X(k), Y0 + 4), tx("num", X(k), Y0 + 15, POW[k]));
        if (k < 6) {
          for (j = 2; j <= 9; j++) { out.push(ln("tick", X(k + Math.log10(j)), Y0, X(k + Math.log10(j)), Y0 + 2)); }
        }
      }
      var half = v.g / 2, hd = v.g % 2 ? 1 : 0;
      out.push(ln("tick", X0 - 4, Y(0), X0, Y(0)), tx("num", X0 - 6, Y(0) + 3.5, t.num(0, 0), "end"));
      out.push(ln("tick", X0 - 4, Y(half), X0, Y(half)), tx("num", X0 - 6, Y(half) + 3.5, t.num(half, hd), "end"));
      out.push(ln("tick", X0 - 4, Y(v.g), X0, Y(v.g)), tx("num", X0 - 6, Y(v.g) + 3.5, t.num(v.g, 0), "end"));
      out.push(tx("lab", X0 - 6, Y1 - 14, it("G"), "start"), tx("lab", X1 + 10, Y0 + 32, it("A") + sub("0", ""), "end"));
      // the ideal gain 1/beta_f, dashed, with its name at the left
      out.push(ln("alt", X(0), Y(v.g), X(6), Y(v.g)));
      out.push(tx("lab", X(0.1), Y(v.g) - 6, "1/" + it("β") + sub("f", "= " + t.num(v.g, 0)), "start"));
      // the curve of the closed-loop gain
      var pts = [];
      for (k = 0; k <= 240; k++) { pts.push(f(X(6 * k / 240)) + "," + f(Y(gain(Math.pow(10, 6 * k / 240), v.g)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the point of the slider, with G and the difference of the inputs below it, or above it when it is low
      var px = X(v.lga), py = Y(m.G), right = v.lga < 4.2, an = right ? "start" : "end", dx = right ? 8 : -8;
      var y1 = m.G > 0.45 * v.g ? py + 18 : py - 26;
      out.push(circ("dot-a", px, py, 3.6));
      out.push(tx("lab a", px + dx, y1, it("G") + " = " + t.num(m.G, 4), an));
      var dvs = m.dv >= 1000 ? t.num(m.dv / 1000, 1) + " mV" : t.num(m.dv, 1) + " µV";
      out.push(tx("lab", px + dx, y1 + 14, it("v") + sub("+", "− " + it("v") + sub("−", "= " + dvs)), an));
      return out.join("");
    },
  };
})());
