/* F1, chapter 7, fig:scl-cubes. Cubes in an oblique view, as figs/F1/f1-07-cubes.py: the depth drawn at half its
   length and at 30 degrees, each cube made of cubes of side 1, with the grid of the unit cubes on the three faces that
   show. The cubes of side 1 and 2 stay; the reader sets the side s of the cube on the right, from 0.5 to 4, in steps of 0.5. Under each
   cube: its area A = 6 s^2, its volume V = s^3 and the area over the volume, A/V = 6/s (eq:scl-square-cube). The
   model also gives the weight on each unit of the base against the cube of side 1, which grows as s for one material.
   At the start value, s = 3, the picture is the still picture. */
phbFigure("scl-square-cube", (function () {
  var W = 400, H = 232, U = 32, K = 0.5, CT = Math.cos(Math.PI / 6), ST = Math.sin(Math.PI / 6), Y0 = 168;
  var XS = [12, 86, 206];

  function f(x) { return Number(x).toFixed(2); }
  function P(x0, x, y, z) { return [x0 + U * (x + K * z * CT), Y0 - U * (y + K * z * ST)]; }
  function poly(c, pts, style) {
    return '<polygon class="' + c + '"' + (style ? ' style="' + style + '"' : "") + ' points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  function pl(c, pts, style) {
    return '<polyline class="' + c + '"' + (style ? ' style="' + style + '"' : "") + ' points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // a number as the still prints it: a whole number with no decimals, else two decimals
  function show(t, x) {
    var r = Math.round(x * 100) / 100;
    return t.num(r, Math.abs(r - Math.round(r)) < 1e-9 ? 0 : 2);
  }

  function cube(x0, s) {
    var out = [];
    out.push(poly("soft", [P(x0, 0, 0, 0), P(x0, s, 0, 0), P(x0, s, s, 0), P(x0, 0, s, 0)], "stroke-width:.9"));
    out.push(poly("soft", [P(x0, 0, s, 0), P(x0, s, s, 0), P(x0, s, s, s), P(x0, 0, s, s)],
      "stroke-width:.9;fill-opacity:.55"));
    out.push(poly("soft", [P(x0, s, 0, 0), P(x0, s, 0, s), P(x0, s, s, s), P(x0, s, s, 0)],
      "stroke-width:.9;fill-opacity:.3"));
    for (var i = 1; i < s - 1e-9; i++) {
      out.push(pl("muted", [P(x0, i, 0, 0), P(x0, i, s, 0), P(x0, i, s, s)], "stroke-width:.5"));
      out.push(pl("muted", [P(x0, 0, i, 0), P(x0, s, i, 0), P(x0, s, i, s)], "stroke-width:.5"));
      out.push(pl("muted", [P(x0, 0, s, i), P(x0, s, s, i), P(x0, s, 0, i)], "stroke-width:.5"));
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.round(v.s * 10) / 10;
      return { s: s, A: 6 * s * s, V: s * s * s, AV: 6 / s, p: s, s2: s * s, s3: s * s * s,
        say: s > 1 + 1e-9 ? "grow" : s < 1 - 1e-9 ? "shrink" : "same" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [1, 2, m.s].forEach(function (s, k) {
        var x0 = XS[k], xm = x0 + U * s / 2;
        out.push(cube(x0, s));
        out.push(tx("lab", xm, Y0 + 18, it("A") + " = " + show(t, 6 * s * s)));
        out.push(tx("lab", xm, Y0 + 34, it("V") + " = " + show(t, s * s * s)));
        out.push(tx("lab", xm, Y0 + 50, it("A") + "/" + it("V") + " = " + show(t, 6 / s)));
      });
      return out.join("");
    },
  };
})());
