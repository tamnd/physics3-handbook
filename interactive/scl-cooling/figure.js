/* F1, chapter 7, fig:scl-cooling. The part of the change of temperature that the centre of a ball has reached,
   1 - centre(kappa t / R^2), against time, as figs/F1/f1-07-cooling.py: the surface of the ball is put at a new
   temperature at t = 0 and held there, and centre() is the series of a sphere of figs/F1/_f1_07.py, 60 terms. kappa is
   that of the potato of ex:scl-potato. The ball of radius R = 2.5 cm stays (accent); the reader sets the radius of the
   second ball (ink) and a time t. The dots are at 90 percent of the change, at the times 0.304 R^2/kappa, so the two
   times differ by the square of the ratio of the radii (eq:scl-cooling). For t > 0 a line marks the time and the
   parts that the two centres have reached. At the start values, 5 cm and t = 0, the graph is the still picture. */
phbFigure("scl-cooling", (function () {
  var W = 400, H = 230, X0 = 40, X1 = 388, Y0 = 194, Y1 = 26, TMAX = 120;
  var KAPPA = 1.4e-7, R1 = 0.025, FO90 = Math.log(20) / (Math.PI * Math.PI);

  function centre(fo) {
    if (fo <= 0) return 1;
    var s = 0;
    for (var k = 1; k <= 60; k++) s += (k % 2 ? 1 : -1) * Math.exp(-(k * Math.PI) * (k * Math.PI) * fo);
    return 2 * s;
  }
  function part(tmin, r) { return 1 - centre(KAPPA * tmin * 60 / (r * r)); }
  function t90(r) { return FO90 * r * r / KAPPA / 60; }

  function f(x) { return Number(x).toFixed(2); }
  function X(t) { return X0 + t / TMAX * (X1 - X0); }
  function Y(p) { return Y0 - p * (Y0 - Y1); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circle(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function curve(c, r, style) {
    var pts = [];
    for (var i = 0; i <= 480; i++) pts.push(f(X(i / 4)) + "," + f(Y(part(i / 4, r))));
    return '<polyline class="' + c + '" style="fill:none;' + style + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R2 = Math.round(v.R2 * 10) / 10 / 100, t = Math.round(v.t);
      var q = R2 / R1;
      return { t: t, t1: t90(R1), t2: t90(R2), q2: q * q, p1: 100 * part(t, R1), p2: 100 * part(t, R2),
        say: t > 0 ? "at-t" : "times" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", R2 = Math.round(v.R2 * 10) / 10 / 100, q = R2 / R1;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 30, 60, 90, 120].forEach(function (x) {
        out.push(ln("grid", X(x), Y0, X(x), Y1));
        out.push(ln("tick", X(x), Y0, X(x), Y0 + 4));
        out.push(tx("num", X(x), Y0 + 15, t.num(x, 0)));
      });
      [0, 0.5, 0.9, 1].forEach(function (y) {
        out.push(ln("grid", X0, Y(y), X1, Y(y)));
        out.push(ln("tick", X0 - 4, Y(y), X0, Y(y)));
        out.push(tx("num", X0 - 7, Y(y) + 3.5, t.num(y, y === 0.5 || y === 0.9 ? 1 : 0), "end"));
      });
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1));
      out.push(tx("lab", X1, Y0 + 31, it("t") + (vi ? " (phút)" : " (min)"), "end"));
      out.push(tx("lab", X0 + 4, Y1 - 10, vi ? "phần thay đổi" : "part of the change", "start"));

      // the ball of radius R in the accent and the second ball in ink, each with its dot at 90 percent
      var qs = Math.abs(q - 1) < 1e-9 ? "" : t.num(Math.round(q * 100) / 100,
        Math.abs(q * 10 - Math.round(q * 10)) < 1e-9 ? (Math.abs(q - Math.round(q)) < 1e-9 ? 0 : 1) : 2);
      [[R1, "path", "stroke-width:1.2", "dot-a", "lab a", ""], [R2, "line", "stroke-width:1", "dot", "lab", qs]]
        .forEach(function (b) {
          var tc = t90(b[0]);
          out.push(curve(b[1], b[0], b[2]));
          if (tc <= TMAX) {
            out.push(circle(b[3], X(tc), Y(0.9), 2.6));
            out.push(tx(b[4], X(tc) + 6, Y(0.9) + 14, b[5] + it("R"), "start"));
          }
        });
      if (m.t > 0) {
        out.push(ln("ref", X(m.t), Y0, X(m.t), Y1));
        out.push(circle("dot-a", X(m.t), Y(m.p1 / 100), 2.2), circle("dot", X(m.t), Y(m.p2 / 100), 2.2));
      }
      return out.join("");
    },
  };
})());
