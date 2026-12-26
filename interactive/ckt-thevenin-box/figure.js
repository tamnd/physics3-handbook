/* E2, chapter 1, fig:ckt-two-loads. The box of fig:ckt-predict, V_Th = 6.0 V in series with R_Th = 0.50 kohm, with a
   load R_L that the reader sets, as the still program figs/E2/e2-01-two-loads.py. The line of the box falls from
   6.0 V to I_sc = 12 mA; the load is the line V = R_L I through the origin, and they cross at the operating point.
   The open reading and the reading with 1.0 kohm, which fixed the line, stay marked. The start value R_L = 2.0 kohm
   gives 2.4 mA and 4.8 V, the answer of Example ex:ckt-box. */
phbFigure("ckt-thevenin-box", (function () {
  var W = 400, H = 240, X0 = 52, X1 = 352, Y0 = 200, Y1 = 30, IMAX = 13, VMAX = 7, VTH = 6.0, RTH = 0.5;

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
  function X(i) { return X0 + (X1 - X0) * i / IMAX; }
  function Y(v) { return Y0 - (Y0 - Y1) * v / VMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var I = VTH / (RTH + v.rl), V = v.rl * I;
      return { I: I, V: V, P: V * I, say: Math.abs(v.rl - RTH) < 1e-6 ? "match" : v.rl < RTH ? "small" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(ln("axis", X0, Y0, X1 + 10, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      for (k = 0; k <= 12; k += 2) {
        out.push(ln("tick", X(k), Y0, X(k), Y0 + 4), tx("num", X(k), Y0 + 15, t.num(k, 0)));
      }
      for (k = 0; k <= 6; k += 2) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 6, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", X0 - 6, Y1 - 14, it("V") + " (V)", "start"), tx("lab", X1 + 10, Y0 + 30, it("I") + " (mA)", "end"));
      // the line of the box
      out.push('<polyline class="path" points="' + f(X(0)) + "," + f(Y(VTH)) + " " + f(X(VTH / RTH)) + "," + f(Y(0)) + '"/>');
      out.push(tx("lab a", X(9) + 4, Y(VTH - RTH * 9) - 6, vi ? "hộp" : "box", "start"));
      // the load line V = R_L I, cut at the edge of the plot
      var iEnd = Math.min(IMAX, VMAX / v.rl);
      out.push(ln("line", X(0), Y(0), X(iEnd), Y(v.rl * iEnd)));
      var name = it("R") + '<tspan class="sub" dy="3">L</tspan><tspan dy="-3"> = ' + t.num(v.rl, 1) + " kΩ</tspan>";
      out.push(iEnd < IMAX ? tx("lab", X(iEnd) + 6, Y(v.rl * iEnd) + 8, name, "start")
                           : tx("lab", X(iEnd), Y(v.rl * iEnd) - 8, name, "end"));
      // the two readings that fixed the line
      out.push(circ("dot", X(0), Y(VTH), 3), circ("dot", X(4), Y(4), 3));
      out.push(tx("num", X(4) + 6, Y(4) + 14, vi ? "số chỉ với 1,0 kΩ" : "reading with 1.0 kΩ", "start"));
      // the operating point
      out.push(ln("ref", X(m.I), Y0, X(m.I), Y(m.V)), circ("dot-a", X(m.I), Y(m.V), 3.6));
      return out.join("");
    },
  };
})());
