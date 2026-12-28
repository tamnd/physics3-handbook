/* Q1, chapter 12, fig:wpk-single-slit. You set the width a of the slit in wavelengths, a/lambda, from 1.5 to 20. The
   model gives th1, the angle of the first dark place in degrees from sin(th1) = lambda/a (eq:wpk-slit), and
   py = p_y/p = sin(th1) = lambda/a, the momentum along the width of the slit of a particle that goes to the edge of
   the central peak, in units of p. Then a p_y = h at every width. The figure draws the intensity of the far pattern,
   I/I0 = (sin u/u)^2 with u = pi (a/lambda) sin(theta), against theta from -90 to 90 degrees, with dashed lines at
   -th1 and th1, and beside it the momentum triangle of the still: p along the axis, an arrow of the same length
   tilted by th1, and p_y from the first arrow up to the tip of the second. */
phbFigure("wpk-slit", (function () {
  var W = 440, H = 220, X0 = 25, X1 = 265, Y0 = 180, YT = 40, OX = 300, OY = 170, R = 115;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function PX(deg) { return X0 + (deg + 90) / 180 * (X1 - X0); }
  // an arrow from (x1, y1) to (x2, y2) with its head at the end; a short arrow gets no head
  function arrow(c, head, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy), ux, uy;
    if (L < 10) return ln(c, x1, y1, x2, y2);
    ux = dx / L; uy = dy / L;
    return ln(c, x1, y1, x2 - 7 * ux, y2 - 7 * uy) + '<polygon class="' + head + '" points="' + f(x2) + "," + f(y2) +
      " " + f(x2 - 8 * ux - 3 * uy) + "," + f(y2 - 8 * uy + 3 * ux) + " " + f(x2 - 8 * ux + 3 * uy) + "," +
      f(y2 - 8 * uy - 3 * ux) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th1 = Math.asin(1 / v.a) * 180 / Math.PI;
      return { th1: th1, py: 1 / v.a, say: th1 > 20 ? "wide" : (th1 < 5 ? "narrow" : "middle") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var pts = [], i, deg, u, I, th = m.th1 * Math.PI / 180, ex = OX + R * Math.cos(th), ey = OY - R * Math.sin(th);
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", PX(0), Y0, PX(0), YT - 12));
      [-90, -45, 0, 45, 90].forEach(function (d) {
        out.push(ln("tick", PX(d), Y0, PX(d), Y0 + 4), tx("num", PX(d), Y0 + 16, t.num(d, 0).replace("-", "\u2212") + "°"));
      });
      out.push(tx("num", X1, Y0 + 34, it("θ"), "end"), tx("num", PX(0) + 6, YT - 6, it("I") + "/" + it("I") + sub("0"), "start"));
      for (i = 0; i <= 1800; i += 1) {
        deg = -90 + 180 * i / 1800;
        u = Math.PI * v.a * Math.sin(deg * Math.PI / 180);
        I = u === 0 ? 1 : Math.pow(Math.sin(u) / u, 2);
        pts.push(f(PX(deg)) + "," + f(Y0 - I * (Y0 - YT)));
      }
      out.push(ln("ref", PX(-m.th1), Y0, PX(-m.th1), YT), ln("ref", PX(m.th1), Y0, PX(m.th1), YT));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", PX(m.th1) + 3, YT + 8, it("θ") + sub("1"), "start"));
      // the momentum triangle
      out.push(arrow("line", "fill-ink head", OX, OY, OX + R, OY), arrow("line", "fill-ink head", OX, OY, ex, ey));
      out.push(arrow("path", "fill-a head", ex, OY, ex, ey));
      out.push(tx("lab", OX + R / 2, OY + 16, it("p")));
      out.push(tx("lab", OX + 0.5 * R * Math.cos(th) - 8 * Math.sin(th), OY - 0.5 * R * Math.sin(th) - 8 * Math.cos(th) - 2, it("p")));
      out.push(tx("lab a", ex + 6, Math.min((OY + ey) / 2 + 4, OY - 12), it("p") + sub(it("y")), "start"));
      out.push(tx("lab", OX, 40, it("a") + " = " + t.num(v.a, 2) + " " + it("λ"), "start"));
      out.push(tx("lab", OX, 60, it("p") + sub(it("y")) + " = " + it("p") + " sin " + it("θ") + sub("1") + " = " + it("h") + "/" + it("a"), "start"));
      return out.join("");
    },
  };
})());
