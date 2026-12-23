/* T1, chapter 10, fig:fre-legendre. One mole of nitrogen at a fixed volume, C_V = 5/2 R, with the entropy counted from
   300 K. Left: U against S with the tangent of slope T, its point and the height F at which it meets the axis S = 0.
   Right: that height against T, traced up to the chosen T, and the whole curve F(T) pale. The curves are those of the
   still picture, figs/T1/t1-10-legendre.py. */
phbFigure("fre-legendre", (function () {
  var R = 8.314462618, CV = 2.5 * R, TR = 300;
  var W = 380, H = 226, Y0 = 190, Y1 = 30, AX = 14, AW = 160, BX = 232, BW = 134;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function dot(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>';
  }
  function path(c, pts) {
    return '<path class="' + c + '" d="' + pts.map(function (p, i) {
      return (i ? "L" : "M") + f(p[0]) + " " + f(p[1]);
    }).join("") + '"/>';
  }
  function ent(T) { return CV * Math.log(T / TR); }
  function free(T) { return (CV * T - T * ent(T)) / 1000; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var S = ent(v.T), U = CV * v.T / 1000, ts = v.T * S / 1000;
      return { S: S, U: U, ts: ts, F: U - ts, say: v.T < 299 ? "cold" : v.T > 301 ? "warm" : "same" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, T, pts;
      // left: S from -10 to 10 J/K, U from 3 to 10 kJ
      function ax(s) { return AX + AW * (s + 10) / 20; }
      function ay(u) { return Y0 - (Y0 - Y1) * (u - 3) / 7; }
      [4, 6, 8, 10].forEach(function (u) { out.push(ln("grid", AX, ay(u), AX + AW, ay(u))); });
      [-10, -5, 0, 5, 10].forEach(function (s) {
        out.push(ln("tick", ax(s), Y0, ax(s), Y0 + 4), tx("num", ax(s), Y0 + 15, t.num(s, 0)));
      });
      out.push(ln("axis", AX, Y0, AX + AW + 8, Y0), ln("axis", ax(0), Y0, ax(0), Y1 - 8));
      out.push(tx("lab", ax(0) + 6, 18, it("U") + " (kJ)", "start"));
      out.push(tx("lab", AX + AW + 8, Y0 + 30, it("S") + " (J/K)", "end"));
      pts = [];
      for (T = 186; T <= 480; T += 6) pts.push([ax(ent(T)), ay(CV * T / 1000)]);
      out.push(path("path", pts));
      // the tangent, cut where it leaves the graph
      var lo = Math.max(-10, m.S - 9, (3 - m.F) * 1000 / v.T), hi = Math.min(10, Math.max(2.5, m.S + 3), (10 - m.F) * 1000 / v.T);
      out.push(ln("line", ax(lo), ay(m.F + v.T * lo / 1000), ax(hi), ay(m.F + v.T * hi / 1000)));
      [4, 8, 10].forEach(function (u) { out.push(tx("num", ax(0) - 5, ay(u) + 3.5, t.num(u, 0), "end")); });
      out.push(ln("ref", ax(m.S), ay(m.U), ax(m.S), Y0));
      out.push(dot("dot-a", ax(m.S), ay(m.U), 4), dot("dot", ax(0), ay(m.F), 3.6));
      out.push(tx("lab", ax(0) + 8, ay(m.F) + 14, it("F"), "start"));
      // right: T from 150 to 450 K, F from 5 to 6.4 kJ
      function bx(q) { return BX + BW * (q - 150) / 300; }
      function by(u) { return Y0 - (Y0 - Y1) * (u - 5) / 1.4; }
      [5, 5.5, 6].forEach(function (u) {
        out.push(ln("grid", BX, by(u), BX + BW, by(u)), tx("num", BX - 5, by(u) + 3.5, t.num(u, 1), "end"));
      });
      [200, 300, 400].forEach(function (q) {
        out.push(ln("tick", bx(q), Y0, bx(q), Y0 + 4), tx("num", bx(q), Y0 + 15, t.num(q, 0)));
      });
      out.push(ln("axis", BX, Y0, BX + BW + 8, Y0), ln("axis", BX, Y0, BX, Y1 - 8));
      out.push(tx("lab", BX + 6, 18, it("F") + " (kJ)", "start"), tx("lab", BX + BW + 8, Y0 + 30, it("T") + " (K)", "end"));
      var whole = [], done = [];
      for (i = 0; i <= 60; i++) { T = 150 + 5 * i; whole.push([bx(T), by(free(T))]); }
      for (T = 150; T <= v.T + 0.01; T += 5) done.push([bx(T), by(free(T))]);
      out.push(path("alt", whole), path("path", done));
      out.push(ln("ref", bx(v.T), by(m.F), bx(v.T), Y0), dot("dot", bx(v.T), by(m.F), 3.6));
      return out.join("");
    },
  };
})());
