/* M1, chapter 2, fig:unit-vector-derivative. A body moves counterclockwise on a circle at constant speed. At the angle
   theta, r-hat = (cos theta, sin theta) points out and theta-hat = (-sin theta, cos theta) points along the circle;
   the velocity v lies along theta-hat and the acceleration a along -r-hat. The grey arrows are the four places of the
   still picture, figs/M1/m1-02-unit-vector-derivative.py (30, 120, 210 and 300 degrees), with its lengths: r-hat and
   theta-hat 0.55, v 1.0 and a 0.8 of a unit, on a circle of radius 2 units. */
phbFigure("unit-vector-derivative", (function () {
  var W = 300, H = 250, CX = 150, CY = 125, U = 40, RAD = 2, LU = 0.55, LV = 1.0, LA = 0.8;
  var PLACES = [30, 120, 210, 300];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  // an arrow in units of the drawing from p along d; an open head for the grey arrows
  function arrow(c, p, d, open) {
    var x1 = CX + U * p[0], y1 = CY - U * p[1], x2 = x1 + U * d[0], y2 = y1 - U * d[1];
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 6, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    if (open) {
      return ln(c, x1, y1, x2, y2) + ln(c, x2, y2, bx - uy * w, by + ux * w) + ln(c, x2, y2, bx + uy * w, by - ux * w);
    }
    return ln(c, x1, y1, bx, by) + '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function basis(deg) {
    var t = deg * Math.PI / 180, r = [Math.cos(t), Math.sin(t)], th = [-Math.sin(t), Math.cos(t)];
    return { p: [RAD * r[0], RAD * r[1]], r: r, th: th };
  }
  function scale(v, k) { return [k * v[0], k * v[1]]; }
  function at(p, d, k) { return [CX + U * (p[0] + k * d[0]), CY - U * (p[1] + k * d[1])]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { th: v.th, dirv: (v.th + 90) % 360, dira: (v.th + 180) % 360, say: "turn" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<circle class="muted" cx="' + CX + '" cy="' + CY + '" r="' + RAD * U + '"/>');
      out.push('<circle class="dot" cx="' + CX + '" cy="' + CY + '" r="1.6"/>');
      PLACES.forEach(function (deg) {
        // the grey place from 40 degrees behind to 45 ahead of the live one gives way to it: the live labels reach
        // about 32 degrees ahead (v), and the places are 90 degrees apart, so at most one is left out
        var dd = ((deg - m.th) % 360 + 360) % 360;
        if (dd <= 45 || dd >= 320) return;
        var b = basis(deg);
        out.push(arrow("muted", b.p, scale(b.r, LU), true), arrow("muted", b.p, scale(b.th, LU), true));
        out.push(arrow("muted", b.p, scale(b.th, LV), true), arrow("muted", b.p, scale(b.r, -LA), true));
      });
      var b = basis(m.th), q;
      out.push(arrow("tick", b.p, scale(b.r, LU)), arrow("tick", b.p, scale(b.th, LU)));
      out.push(arrow("force", b.p, scale(b.th, LV)), arrow("vel", b.p, scale(b.r, -LA)));
      out.push('<circle class="dot" cx="' + f(CX + U * b.p[0]) + '" cy="' + f(CY - U * b.p[1]) + '" r="3.2"/>');
      q = at(b.p, b.r, LU + 0.3);
      out.push(tx("lab vel", q[0], q[1] + 4, "r̂"));
      // theta-hat lies under v, so its label sits a little outside the circle beside it
      q = at([b.p[0] + 0.28 * b.r[0], b.p[1] + 0.28 * b.r[1]], b.th, LU * 0.55);
      out.push(tx("lab vel", q[0], q[1] + 4, "θ̂"));
      q = at(b.p, b.th, LV + 0.25);
      out.push(tx("lab vel a", q[0], q[1] + 4, "v"));
      q = at(b.p, b.r, -LA - 0.25);
      out.push(tx("lab vel", q[0], q[1] + 4, "a"));
      return out.join("");
    },
  };
})());
