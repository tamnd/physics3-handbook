/* S14, chapter 5, fig:tdm-parabola (sec:tdm-horizontal-launch). A horizontal launch, drawn to scale as in the still
   figs/S14/s14-05-parabola.py, 170 px per metre. The ball leaves the edge of a table of height h horizontally at the
   speed v, with no air and g = 9.81 m/s^2, and lands on a level floor after t = sqrt(2h/g), at the range R = v t.
   The accent curve is the path y = -g x^2 / (2 v^2) of the centre of the ball; the ink dots are its places every
   0.05 s, and the last dot is the landing point. Short ticks on the dashed line across from the edge mark the place
   across at each dot, and short ticks on the dashed line down from the edge mark the place down. The grey dashed
   curve is the path of ex:tdm-table-ball (1.5 m/s from 0.80 m), drawn when the reader leaves it. Dimension lines
   give the height and the range. */
phbFigure("tdm-launch", (function () {
  var W = 600, H = 340, G = 9.81, K = 170, EX = 150, FY = 300, DT = 0.05, V0 = 1.5, H0 = 0.8;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function path(c, p) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the path from the edge to the floor, in px, for the speed v and the height h
  function curve(v, h) {
    var tl = Math.sqrt(2 * h / G), p = [], k, q;
    for (k = 0; k <= 80; k++) { q = tl * k / 80; p.push([EX + K * v * q, FY - K * (h - G * q * q / 2)]); }
    return p;
  }
  function near(a, b) { return Math.abs(a - b) < 1e-6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = Math.sqrt(2 * v.h / G), say;
      if (near(v.v, V0) && near(v.h, H0)) say = "example";
      else if (near(v.h, H0)) say = "same-height";
      else if (near(v.v, V0)) say = "same-speed";
      else say = "other";
      return { t: t, R: v.v * t, vl: Math.sqrt(v.v * v.v + 2 * G * v.h), vv: v.v, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var top = FY - K * v.h, xr = EX + K * m.R, n = Math.floor(m.t / DT + 1e-9);
      // the floor and the table
      out.push(rect("ground", 20, FY, 560, 6));
      out.push(rect("ground", 40, top - 6, EX - 40, 6), rect("ground", 52, top, 6, FY - top), rect("ground", 128, top, 6, FY - top));
      // the dashed lines across and down from the edge, with a tick at each dot
      out.push(ln("ref", EX, top, Math.max(xr, EX + 30) + 10, top), ln("ref", EX, top, EX, FY));
      for (k = 1; k <= n; k++) {
        var q = k * DT;
        out.push(ln("tick", EX + K * v.v * q, top - 4, EX + K * v.v * q, top + 4));
        out.push(ln("tick", EX - 4, top + K * G * q * q / 2, EX + 4, top + K * G * q * q / 2));
      }
      // the path of the example, and the path for the chosen speed and height
      if (!(near(v.v, V0) && near(v.h, H0))) out.push(path("alt", curve(V0, H0)));
      out.push(path("path", curve(v.v, v.h)));
      // the dots every 0.05 s, the landing point and the times
      for (k = 0; k <= n; k++) {
        var tk = k * DT, x = EX + K * v.v * tk, y = top + K * G * tk * tk / 2;
        out.push(circ("dot", x, y, 3));
        if (k % 2 === 0 && k > 0 && FY - y > 14 && y - top > 14) out.push(tx("lab", x + 7, y - 4, t.num(tk, 1) + " s"));
      }
      out.push(circ("dot", xr, FY, 3));
      out.push(tx("lab", xr + 7, FY - 6, t.num(m.t, 3) + " s"));
      // the dimension lines of the height and the range
      var hx = 560;
      out.push(ln("ref", xr + 14, top, hx + 6, top), ln("tick", hx, top, hx, FY), ln("tick", hx - 4, top, hx + 4, top));
      out.push(ln("tick", hx - 4, FY, hx + 4, FY));
      out.push(tx("lab", hx - 6, (top + FY) / 2 + 4, it("h") + " = " + t.num(v.h, 2) + " m", "end"));
      out.push(ln("tick", EX, FY + 18, xr, FY + 18), ln("tick", EX, FY + 12, EX, FY + 24), ln("tick", xr, FY + 12, xr, FY + 24));
      out.push(tx("lab", (EX + xr) / 2, FY + 34, it("R") + " = " + t.num(m.R, 2) + " m", "middle"));
      return out.join("");
    }
  };
})());
