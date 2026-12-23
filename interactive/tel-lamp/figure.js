/* A1, chapter 4, fig:tel-spheres. The inverse square, as figs/A1/a1-04-spheres.py. On the left, a side view: a small
   lamp S sends a narrow cone of half angle 13 degrees to the right, and two spheres about S cross it, one at the
   start distance r_1 and one at the distance r_2 of the card. Each sphere is a grey arc of +-38 degrees, with the
   patch of the cone on it drawn thick; the patch at r_1 has the area A. On the right, the two patches face on:
   squares whose sides grow as the distance, so their areas grow as its square, A and (r_2/r_1)^2 A
   (der:tel-inverse-square). The larger square is cut into squares the size of the smaller one. The reader sets the
   power L of the lamp, sent evenly in all directions, and the two distances. The model gives the flux
   F = L/(4 pi r^2) at each distance (eq:tel-inverse-square), their ratio F_2/F_1 = (r_1/r_2)^2 and the area ratio
   (r_2/r_1)^2. The side view is to scale with the farther sphere always at the radius of the outer sphere of the
   still, and the face-on view is 1.6 times the scale of the side view, as in the still, less when the two squares
   would not fit. At the start values, L = 1.0 W, r_1 = 1 m and r_2 = 2 m, the picture is the still picture: the
   patch at r_2 is 4A, cut into four squares, and the flux falls from 0.0796 to 0.0199 W/m^2 (exr:tel-torch). */
phbFigure("tel-lamp", (function () {
  var W = 600, H = 264, SX = 25, SY = 130, U = 100, D = Math.PI / 180;
  var HALF = 13, CONE = 2.35, ARC = 38, FAR = 2;            // degrees; radii in units of the inner sphere of the still
  var X0 = 3.0, YC = 0.16, GAP = 0.45, INSET = 1.6, SUM = 2.16;   // the face-on view, as in the still
  var SIN = Math.sin(HALF * D), COS = Math.cos(HALF * D);

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return SX + U * x; }
  function Y(y) { return SY - U * y; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  // the arc of the sphere of radius r (units) about S, from the angle a0 to a1 (degrees)
  function arc(c, r, a0, a1, extra) {
    var p = [], n = 32;
    for (var j = 0; j <= n; j++) {
      var a = (a0 + (a1 - a0) * j / n) * D;
      p.push(f(X(r * Math.cos(a))) + "," + f(Y(r * Math.sin(a))));
    }
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"' + (extra || "") + "/>";
  }
  // a dimension from S to the radius r at the height y (units), with open heads at both ends and its name above
  function dim(r, y, name) {
    var x0 = X(0), x1 = X(r), yy = Y(y), s = '';
    s += ln("muted", x0, yy, x1, yy);
    if (x1 - x0 > 12) {
      s += '<polyline class="muted" points="' + f(x0 + 6) + "," + f(yy - 3) + " " + f(x0) + "," + f(yy) + " " +
        f(x0 + 6) + "," + f(yy + 3) + '"/>';
      s += '<polyline class="muted" points="' + f(x1 - 6) + "," + f(yy - 3) + " " + f(x1) + "," + f(yy) + " " +
        f(x1 - 6) + "," + f(yy + 3) + '"/>';
    }
    return s + tx("lab", Math.max((x0 + x1) / 2, x0 + 8), yy - 6, name);
  }
  // the factor of A of the patch at r_2: none for 1, a whole number when it is one, else two decimals
  function times(k2, t) {
    if (k2 >= 0.995 && Math.abs(k2 - Math.round(k2)) < 0.005) return Math.round(k2) === 1 ? "" : String(Math.round(k2));
    return t.num(k2, 2);
  }
  // a square of the side s (units) with its lower left corner at (x, y)
  function square(x, y, s) {
    var p = [[x, y], [x + s, y], [x + s, y + s], [x, y + s]].map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); });
    return '<polygon class="fill-soft" points="' + p.join(" ") + '"/>' +
      '<polygon class="line" points="' + p.join(" ") + '" style="stroke-width:1.2"/>';
  }
  // lines across the square (x, y, s) at the steps c from its lower left corner
  function grid(x, y, s, c) {
    var out = "";
    for (var i = 1; i * c < s - 1e-6; i++) {
      out += ln("line", X(x + i * c), Y(y), X(x + i * c), Y(y + s), ' style="stroke-width:1.2"');
      out += ln("line", X(x), Y(y + i * c), X(x + s), Y(y + i * c), ' style="stroke-width:1.2"');
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = v.L, r1 = v.r1, r2 = v.r2, k = r2 / r1;
      var F1 = L / (4 * Math.PI * r1 * r1), F2 = L / (4 * Math.PI * r2 * r2);
      return { L: L, r1: r1, r2: r2, k: k, k2: k * k, F1: F1, F2: F2, q: F2 / F1,
        say: r2 > r1 ? "farther" : r2 < r1 ? "nearer" : "same" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var big = Math.max(v.r1, v.r2), d1 = FAR * v.r1 / big, d2 = FAR * v.r2 / big;
      var labA = it("A"), labK = times(m.k2, t) + it("A");

      // the cone of light from S
      out.push('<polygon class="fill-soft" points="' + f(X(0)) + "," + f(Y(0)) + " " + f(X(CONE * COS)) + "," +
        f(Y(CONE * SIN)) + " " + f(X(CONE * COS)) + "," + f(Y(-CONE * SIN)) + '"/>');
      [1, -1].forEach(function (s) {
        out.push(ln("path", X(0), Y(0), X(CONE * COS), Y(s * CONE * SIN), ' style="stroke-width:1.2"'));
      });
      // the two spheres, and the patches of the cone on them
      [d1, d2].forEach(function (d) {
        out.push(arc("muted", d, -ARC, ARC), arc("line", d, -HALF, HALF, ' style="stroke-width:2.2"'));
      });
      out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="3"/>');
      out.push(tx("lab it", X(0) - 7, Y(0) + 4, "S", "end"));
      // the names of the patches, above left of the upper edge of each; the patch at r_2 below left when the two
      // patches are close
      var close = Math.abs(d1 - d2) < 0.15;
      out.push(tx("lab", X(d1 * COS) - 3, Y(d1 * SIN) - 5, labA, "end"));
      if (!(close && labK === labA)) {
        out.push(close ? tx("lab", X(d2 * COS) - 3, Y(-d2 * SIN) + 13, labK, "end")
          : tx("lab", X(d2 * COS) - 3, Y(d2 * SIN) - 5, labK, "end"));
      }
      // the two distances, the shorter one above
      var n1 = it("r") + sub("1"), n2 = it("r") + sub("2");
      if (d1 <= d2) out.push(dim(d1, -0.95, n1), dim(d2, -1.25, n2));
      else out.push(dim(d2, -0.95, n2), dim(d1, -1.25, n1));

      // the patches face on: sides as the distances, the larger cut into squares of the smaller
      var e1 = 2 * SIN * d1, e2 = 2 * SIN * d2, g = Math.min(INSET, SUM / (e1 + e2));
      var s1 = e1 * g, s2 = e2 * g, x1 = X0, x2 = X0 + s1 + GAP, y1 = YC - s1 / 2, y2 = YC - s2 / 2;
      out.push(square(x1, y1, s1), square(x2, y2, s2));
      var lo = Math.min(s1, s2), hi = Math.max(s1, s2);
      if (hi / lo > 1 + 1e-6 && hi / lo <= 20) {
        out.push(s2 > s1 ? grid(x2, y2, s2, s1) : grid(x1, y1, s1, s2));
      }
      out.push(tx("lab", X(x1 + s1 / 2), Y(y1) + 14, labA), tx("lab", X(x2 + s2 / 2), Y(y2) + 14, labK || labA));
      // the flux through each patch
      var yf = Y(YC - hi / 2) + 32, wm = " W/m²";
      out.push(tx("lab", X(x1 + s1 / 2), yf, it("F") + sub("1", " = " + t.num(m.F1, 4) + wm)));
      out.push(tx("lab", X(x2 + s2 / 2), yf, it("F") + sub("2", " = " + t.num(m.F2, 4) + wm)));
      return out.join("");
    },
  };
})());
