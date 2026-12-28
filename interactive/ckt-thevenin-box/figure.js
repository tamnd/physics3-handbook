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

  // The labels that move take the first of their places that keeps clear of the lines and of the labels already
  // placed. CH and TH are the width of a character and the height of a line of text, in the units of the view.
  var CH = 6.2, TH = 10;
  function plain(s) { return s.replace(/<[^>]*>/g, "").replace(/&#?\w+;/g, "x"); }
  function boxOf(x, y, s, anchor) {
    var w = plain(s).length * CH, a = anchor === "end" ? x - w : anchor === "start" ? x : x - w / 2;
    return [a, y - TH + 1, a + w, y + 2];
  }
  function placer(x0, y0, x1, y1) {
    var pts = [], boxes = [];
    function hits(b) {
      var k, o;
      if (b[0] < x0 || b[2] > x1 || b[1] < y0 || b[3] > y1) { return true; }
      for (k = 0; k < pts.length; k++) {
        if (pts[k][0] > b[0] - 2 && pts[k][0] < b[2] + 2 && pts[k][1] > b[1] - 2 && pts[k][1] < b[3] + 2) { return true; }
      }
      for (k = 0; k < boxes.length; k++) {
        o = boxes[k];
        if (b[0] < o[2] + 2 && o[0] < b[2] + 2 && b[1] < o[3] + 2 && o[1] < b[3] + 2) { return true; }
      }
      return false;
    }
    return {
      line: function (xa, ya, xb, yb) {
        var n = Math.ceil(Math.max(Math.abs(xb - xa), Math.abs(yb - ya)) / 2) + 1, k;
        for (k = 0; k <= n; k++) { pts.push([xa + (xb - xa) * k / n, ya + (yb - ya) * k / n]); }
      },
      take: function (b) { boxes.push(b); },
      // cands is a list of [x, y, anchor]; the first free one is taken, else null
      find: function (s, cands) {
        var k, b;
        for (k = 0; k < cands.length; k++) {
          b = boxOf(cands[k][0], cands[k][1], s, cands[k][2]);
          if (!hits(b)) { boxes.push(b); return cands[k]; }
        }
        return null;
      },
    };
  }
  // the places round a point, the nearest first: to the right with text-anchor start, to the left with end
  function around(x, y) {
    var c = [], dx = [8, 20, 35, 50, 70, -8, -20, -35], dy = [4, -8, 16, -20, 28, -32, 40], i, j;
    for (i = 0; i < dx.length; i++) {
      for (j = 0; j < dy.length; j++) { c.push([x + dx[i], y + dy[j], dx[i] > 0 ? "start" : "end", Math.hypot(dx[i], dy[j] - 4)]); }
    }
    return c.sort(function (a, b) { return a[3] - b[3]; });
  }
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
      var P = placer(X0 + 2, 2, W - 2, Y0 - 2), q;
      // the line of the box
      out.push('<polyline class="path" points="' + f(X(0)) + "," + f(Y(VTH)) + " " + f(X(VTH / RTH)) + "," + f(Y(0)) + '"/>');
      P.line(X(0), Y(VTH), X(VTH / RTH), Y(0));
      out.push(tx("lab a", X(9) + 4, Y(VTH - RTH * 9) - 6, vi ? "hộp" : "box", "start"));
      P.take(boxOf(X(9) + 4, Y(VTH - RTH * 9) - 6, vi ? "hộp" : "box", "start"));
      // the load line V = R_L I, cut at the edge of the plot
      var iEnd = Math.min(IMAX, VMAX / v.rl);
      out.push(ln("line", X(0), Y(0), X(iEnd), Y(v.rl * iEnd)));
      P.line(X(0), Y(0), X(iEnd), Y(v.rl * iEnd));
      // the operating point
      out.push(ln("ref", X(m.I), Y0, X(m.I), Y(m.V)), circ("dot-a", X(m.I), Y(m.V), 3.6));
      P.line(X(m.I), Y0, X(m.I), Y(m.V));
      P.take([X(m.I) - 4, Y(m.V) - 4, X(m.I) + 4, Y(m.V) + 4]);
      // the two readings that fixed the line; the label of the second above it and to the right where there is room
      out.push(circ("dot", X(0), Y(VTH), 3), circ("dot", X(4), Y(4), 3));
      P.take([X(0) - 3, Y(VTH) - 3, X(0) + 3, Y(VTH) + 3]);
      P.take([X(4) - 3, Y(4) - 3, X(4) + 3, Y(4) + 3]);
      var rd = vi ? "số chỉ với 1,0 kΩ" : "reading with 1.0 kΩ";
      var c = around(X(4), Y(4)), up = c.filter(function (d) { return d[2] === "start" && d[1] < Y(4); });
      q = P.find(rd, up.concat(c)) || up[0];
      out.push(tx("num", q[0], q[1], rd, q[2]));
      var name = it("R") + '<tspan class="sub" dx="1.5" dy="3">L</tspan><tspan dy="-3">\u00a0= ' + t.num(v.rl, 1) + " kΩ</tspan>";
      var ends = iEnd < IMAX ? [[X(iEnd) + 6, Y(v.rl * iEnd) + 8, "start"], [X(iEnd) - 6, Y(v.rl * iEnd) + 8, "end"]]
                             : [[X(iEnd), Y(v.rl * iEnd) - 8, "end"], [X(iEnd), Y(v.rl * iEnd) + 16, "end"]];
      q = P.find(name, ends) || ends[0];
      out.push(tx("lab", q[0], q[1], name, q[2]));
      return out.join("");
    },
  };
})());
