/* E1, chapter 3, fig:gau-div-signs. Three fields in the plane, (a) E = (x, y), (b) E = (x, -y) and
   (c) E = (1 - 0.4 x, 0), with the divergences +2, 0 and -0.4, drawn as the 5 x 5 arrows of the still picture,
   figs/E1/e1-03-div-signs.py. The same square box, centre (x0, y0) and side s, sits in all three. The net flux out
   of it is the sum over its four sides of E.n times the length, by the midpoint rule with 40 steps a side, as in the
   still program; it equals the divergence times the area s^2 wherever the box is. At x0 = y0 = 0 and s = 0.6 it is
   the still picture. */
phbFigure("div-drag", (function () {
  var PW = 142, W = 3 * PW, H = 162, SC = 50, CY = 66;
  var FIELDS = [function (x, y) { return [x, y]; }, function (x, y) { return [x, -y]; },
    function (x) { return [1 - 0.4 * x, 0]; }];
  var TITLES = ["&gt; 0", "= 0", "&lt; 0"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(5, 0.6 * n), w = 2.2,
      bx = x2 - ux * h, by = y2 - uy * h;
    return ln("axis", x1, y1, bx, by) + '<polygon class="fill-ink" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  // the net flux out of the square of centre (x0, y0) and half side h: the sum over the four sides
  function flux(fn, x0, y0, h) {
    var n = 40, ds = 2 * h / n, sum = 0, k, u;
    for (k = 0; k < n; k++) {
      u = -h + (k + 0.5) * ds;
      sum += (fn(x0 + h, y0 + u)[0] - fn(x0 - h, y0 + u)[0] + fn(x0 + u, y0 + h)[1] - fn(x0 + u, y0 - h)[1]) * ds;
    }
    return Math.round(sum * 1e12) / 1e12;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.s / 2;
      return { area: Math.round(v.s * v.s * 1e12) / 1e12, fa: flux(FIELDS[0], v.x0, v.y0, h),
        fb: flux(FIELDS[1], v.x0, v.y0, h), fc: flux(FIELDS[2], v.x0, v.y0, h), say: "box" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], h = v.s / 2;
      var flx = [m.fa, m.fb, m.fc];
      FIELDS.forEach(function (fn, i) {
        var cx = PW * (i + 0.5);
        function X(x) { return cx + SC * x; }
        function Y(y) { return CY - SC * y; }
        for (var a = 0; a < 5; a++) {
          for (var b = 0; b < 5; b++) {
            var x = -1 + 0.5 * a, y = -1 + 0.5 * b, e = fn(x, y);
            if (Math.abs(e[0]) + Math.abs(e[1]) < 1e-9) {
              out.push('<circle class="dot" cx="' + f(X(x)) + '" cy="' + f(Y(y)) + '" r="1.4"/>');
              continue;
            }
            out.push(arrow(X(x - 0.17 * e[0]), Y(y - 0.17 * e[1]), X(x + 0.17 * e[0]), Y(y + 0.17 * e[1])));
          }
        }
        out.push('<rect class="path" stroke-dasharray="4 3" x="' + f(X(v.x0 - h)) + '" y="' + f(Y(v.y0 + h)) +
          '" width="' + f(SC * v.s) + '" height="' + f(SC * v.s) + '"/>');
        out.push(tx("lab", cx, Y(-1.42), "∇·<tspan font-weight=\"700\">E</tspan> " + TITLES[i]));
        out.push(tx("lab a", cx, Y(-1.42) + 15, (t.lang === "vi" ? "thông lượng ra " : "flux out ") +
          t.num(flx[i], 3).replace("-", "−")));
      });
      return out.join("");
    },
  };
})());
