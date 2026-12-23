/* F2, chapter 1, fig:msr-compatible. One number line for the results and the difference: x1 at 0 and x2 at d with
   their bars of +-u, then the difference d with its bar of +-2u(d) on the lower line, and a dashed line at zero
   through both. The scale runs from -10 to 18 units at 11.5 px a unit, wide enough for every slider value. At the start
   values the picture is panel (a) of figs/F2/f2-01-compatible.py. */
phbFigure("compatible-results", (function () {
  var W = 360, H = 176, S = 11.5, LO = -10, HI = 18, X0 = 19;
  var Y1 = 52, Y2 = 72, YD = 116, YA = 146;
  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return X0 + (x - LO) * S; }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // a bar from x - h to x + h at the height y, with end caps
  function bar(c, x, h, y) {
    return ln(c, X(x - h), y, X(x + h), y) + ln(c, X(x - h), y - 4, X(x - h), y + 4) +
      ln(c, X(x + h), y - 4, X(x + h), y + 4);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ud = Math.sqrt(v.u1 * v.u1 + v.u2 * v.u2), ad = Math.abs(v.d);
      return { ud: ud, ratio: ad / ud, ad: ad, lim: 2 * ud, say: ad <= 2 * ud ? "compatible" : "conflict" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the axis, its ticks every 2 units and its numbers every 4
      out.push(ln("axis", X(LO), YA, X(HI), YA));
      for (var k = LO; k <= HI; k += 2) {
        out.push(ln("tick", X(k), YA, X(k), YA + (k % 4 === 0 ? 4 : 2.5)));
        if (k % 4 === 0) out.push(tx("num", X(k), YA + 15, t.num(k, 0)));
      }
      out.push(ln("ref", X(0), 28, X(0), YA));
      // the two results
      out.push(bar("line", 0, v.u1, Y1), '<circle class="dot" cx="' + f(X(0)) + '" cy="' + Y1 + '" r="3"/>');
      out.push(bar("line", v.d, v.u2, Y2), '<circle class="dot" cx="' + f(X(v.d)) + '" cy="' + Y2 + '" r="3"/>');
      out.push(tx("lab", X(0) - v.u1 * S - 6, Y1 + 4, it("x") + sub("1"), "end"));
      out.push(tx("lab", X(v.d) + v.u2 * S + 6, Y2 + 4, it("x") + sub("2"), "start"));
      // the difference with its bar of +-2u(d)
      out.push(bar("path", v.d, m.lim, YD), '<circle class="dot-a" cx="' + f(X(v.d)) + '" cy="' + YD + '" r="3.4"/>');
      out.push(tx("lab a", X(v.d), YD - 9, it("d") + " ± 2" + it("u") + "(" + it("d") + ")"));
      // the legend and the verdict
      out.push(tx("num", 8, 16, (vi ? "trên: " : "top: ") + it("x") + " ± " + it("u") + (vi ? "; dưới: " : "; bottom: ") +
        it("d") + " ± 2" + it("u") + "(" + it("d") + ")", "start"));
      out.push(tx("lab" + (m.say === "conflict" ? " a" : ""), W - 8, 16, "|" + it("d") + "|/" + it("u") + "(" +
        it("d") + ") = " + t.num(m.ratio, 2), "end"));
      out.push(tx("num", W - 8, H - 4, m.say === "compatible" ? (vi ? "tương thích" : "compatible")
        : (vi ? "không tương thích" : "not compatible"), "end"));
      return out.join("");
    },
  };
})());
