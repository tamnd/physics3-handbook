/* T1, chapter 3, fig:hwk-two-paths. A path from state 1 (1.0 L, 100 kPa) to state 2 (2.0 L, 200 kPa) of a monatomic ideal
   gas: from 1 at a fixed volume to the pressure pm, out at pm to the volume Vs, then to 200 kPa, and out to 2. The gas does
   the work pm (Vs - 1.0) + 200 (2.0 - Vs), the tinted area, and the change of U is 3/2 (400 - 100) J on every path. With
   pm = 200 kPa it is path (a) of the still program figs/T1/t1-03-two-paths.py, and with pm = 100 kPa and Vs = 2.0 L its path (b). */
phbFigure("hwk-pv-path", (function () {
  var W = 380, H = 232, GX0 = 40, GX1 = 226, YB = 192, YT = 26;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the bars of the work, the heat and the change of U, on a scale of J joules for each pixel
  function bars(m, t, x0, y0, J) {
    var out = [ln("axis", x0, y0, x0 + 106, y0)];
    [[m.W, it("W")], [m.Q, it("Q")], [m.dU, "Δ" + it("U")]].forEach(function (b, k) {
      var x = x0 + 5 + 35 * k, h = Math.abs(b[0]) / J, up = b[0] > 0;
      out.push(rect(k === 2 ? "fill-a" : "fill-ink", x + 3, up ? y0 - h : y0, 20, h));
      out.push(tx("num", x + 13, up ? y0 - h - 4 : y0 + h + 11, t.num(b[0], 0)));
      out.push(tx("lab", x + 13, up ? y0 + 13 : y0 - 5, b[1]));
    });
    return out.join("");
  }
  function X(a) { return GX0 + (GX1 - GX0) * a / 2.5; }
  function Y(p) { return YB - (YB - YT) * p / 270; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.pm * (v.vs - 1) + 200 * (2 - v.vs), a = v.pm === 200 || v.vs < 1.01;
      return { W: -w, out: Math.round(w), dU: 450, Q: 450 + w, say: a ? "up-first" : v.pm === 100 && v.vs > 1.99 ? "right-first" : "other" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var way = v.vs < 1.01 ? [[1, 100], [1, 200], [2, 200]] : [[1, 100], [1, v.pm], [v.vs, v.pm], [v.vs, 200], [2, 200]];
      out.push(rect("fill-soft", X(1), Y(v.pm), X(v.vs) - X(1), YB - Y(v.pm)),
        rect("fill-soft", X(v.vs), Y(200), X(2) - X(v.vs), YB - Y(200)));
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= 2; k++) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 1)));
        out.push(ln("tick", GX0 - 4, Y(100 * k), GX0, Y(100 * k)), tx("num", GX0 - 7, Y(100 * k) + 3.5, t.num(100 * k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (kPa)", "start"), tx("lab", GX1, YB + 29, it("V") + " (L)", "end"));
      out.push(poly("alt", [[1, 100], [2, 100], [2, 200]]), poly("alt", [[1, 100], [1, 200], [2, 200]]), poly("path", way));
      out.push(circ("dot", X(1), Y(100), 3.4), circ("dot", X(2), Y(200), 3.4));
      out.push(tx("lab", X(1) - 10, Y(100) + 4, "1"), tx("lab", X(2) + 11, Y(200) + 4, "2"));
      out.push(tx("lab", X(1.5), Y(24), t.num(m.out, 0) + " J"));
      out.push(tx("lab", 318, YT - 14, "J"), bars(m, t, 266, 138, 7));
      return out.join("");
    },
  };
})());
