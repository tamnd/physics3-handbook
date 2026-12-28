/* R1, chapter 4, fig:lrt-add. Relativistic velocity addition, as figs/R1/r1-04-add.py (b) and eq:lrt-add. A rocket
   moves at v along the x axis of the Earth, and a body moves at u' along the same line in the rocket. The graph
   shows u = (u' + v)/(1 + u'v/c^2) against u' from -c to c for the speed v that the reader sets, with the
   Galilean sum u' + v dashed. The dot marks the u' that the reader sets; the hollow dot on the dashed line is the
   Galilean sum, which may pass c. The start values are those of ex:lrt-probe: 0.6c and 0.6c, so u = 0.882c. */
phbFigure("lrt-add", (function () {
  var W = 470, H = 260;
  var X0 = 62, X1 = 300, Y0 = 226, Y1 = 26, UMIN = -1, UMAX = 2;
  function f(x) { return Number(x).toFixed(2); }
  function X(u) { return X0 + (u + 1) / 2 * (X1 - X0); }
  function Y(u) { return Y0 - (u - UMIN) / (UMAX - UMIN) * (Y0 - Y1); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function add(a, b) { return (a + b) / (1 + a * b); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = add(v.up, v.v), g = v.up + v.v;
      var d = Math.abs(g - u);
      return { u: u, gal: g, gap: 1 - Math.abs(u), diff: d, say: Math.abs(g) > 1 ? "over" : (d < 5e-4 ? "same" : "under") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = function (x, d) { return t.num(x, d).replace("-", "\u2212"); }, out = [], k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [-1, -0.5, 0, 0.5, 1].forEach(function (u) {
        out.push(ln("grid", X(u), Y0, X(u), Y1), ln("tick", X(u), Y0, X(u), Y0 + 4));
        out.push(tx("num", X(u), Y0 + 16, n(u, 1)));
      });
      [-1, -0.5, 0, 0.5, 1, 1.5, 2].forEach(function (u) {
        out.push(ln("grid", X0, Y(u), X1, Y(u)), ln("tick", X0 - 4, Y(u), X0, Y(u)));
        out.push(tx("num", X0 - 7, Y(u) + 3.5, n(u, 1), "end"));
      });
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      out.push(tx("lab", X1 + 10, Y0 + 4, it("u") + "′/" + it("c"), "start"));
      out.push(tx("lab", X0 + 6, Y1 - 12, it("u") + "/" + it("c"), "start"));
      // the speed of light, forward and backward
      out.push(ln("ref", X0, Y(1), X1, Y(1)), ln("ref", X0, Y(-1), X1, Y(-1)));
      // the Galilean sum and the relativistic sum for this v
      var pg = [], pr = [];
      for (k = 0; k <= 100; k++) {
        var up = -1 + 2 * k / 100;
        if (up + v.v <= UMAX) { pg.push([X(up), Y(up + v.v)]); }
        pr.push([X(up), Y(add(up, v.v))]);
      }
      out.push(poly("alt", pg), poly("path", pr));
      out.push(ln("ref", X(v.up), Y0, X(v.up), Y(Math.max(m.u, m.gal))));
      out.push(circ("soft", X(v.up), Y(m.gal), 3.5), circ("dot-a", X(v.up), Y(m.u), 4));
      // the numbers at the right
      var xr = 326;
      out.push(tx("lab", xr, 60, (vi ? "tên lửa: " : "rocket: ") + it("v") + " = " + n(v.v, 2) + it("c"), "start"));
      out.push(tx("lab", xr, 80, (vi ? "vật: " : "body: ") + it("u") + "′ = " + n(v.up, 2) + it("c"), "start"));
      out.push(tx("lab a", xr, 116, it("u") + " = " + n(m.u, 3) + it("c"), "start"));
      out.push(tx("lab", xr, 136, (vi ? "Galilei: " : "Galilean: ") + n(m.gal, 2) + it("c"), "start"));
      out.push(ln("path", xr, 170, xr + 22, 170), tx("lab a", xr + 28, 174, vi ? "tương đối tính" : "relativistic", "start"));
      out.push(ln("alt", xr, 190, xr + 22, 190), tx("lab", xr + 28, 194, vi ? "Galilei" : "Galilean", "start"));
      out.push(ln("ref", xr, 210, xr + 22, 210), tx("lab", xr + 28, 214, it("u") + " = ±" + it("c"), "start"));
      return out.join("");
    },
  };
})());
