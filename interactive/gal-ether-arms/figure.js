/* R1, chapter 1, fig:gal-arms. The two arms of the apparatus in an ether wind of speed beta c, seen from above in
   the frame of the laboratory (der:gal-arms). Arm 1 makes the angle phi with the wind and arm 2 the angle phi + 90
   degrees; each is 90 px long, with a mirror at its end, and the lamp sits behind the plate on the line of arm 1.
   The wind blows to the left, in arrows 150 px long for beta = 1, above and below the arms, which never reach them.
   An arm at the angle a to the wind takes (2L/c) sqrt(1 - beta^2 sin^2 a) / (1 - beta^2); the bars at the right give
   the two times in units of 2L/c, 80 px for a unit, with a line at 1, the time with no wind, and the value of each
   to the right of its bar. The start values beta = 0.3, phi = 0 are the still picture: 1.0989 and 1.0483. */
phbFigure("gal-ether-arms", (function () {
  var W = 450, H = 240, CX = 130, CY = 130, ARM = 90, KW = 150, KB = 80, X0 = 270;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = v.phi * Math.PI / 180, s = Math.sin(th), c = Math.cos(th), g = 1 - v.beta * v.beta;
      var t1 = Math.sqrt(1 - v.beta * v.beta * s * s) / g, t2 = Math.sqrt(1 - v.beta * v.beta * c * c) / g;
      var say = v.beta === 0 ? "still" : v.phi === 0 ? "along" : v.phi === 90 ? "turned" : v.phi === 45 ? "equal"
        : "between";
      return { beta: v.beta, phi: v.phi, t1: t1, t2: t2, diff: t1 - t2, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi";
      function n(x, d) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the ether wind, blowing to the left
      var L = KW * v.beta;
      [12, 200, 225].forEach(function (y) {
        if (L >= 8) { out.push(arrow("ref", 235, y, 235 - L, y)); }
      });
      out.push(tx("num", 20, 18, (vi ? "gió ête " : "ether wind ") + n(v.beta, 2) + " c", "start"));
      // the apparatus: two arms with mirrors, the lamp on the line of arm 1, and the plate along the bisector of the
      // arms, which sends the light of the lamp into both
      var th = v.phi * Math.PI / 180, e1 = [Math.cos(th), -Math.sin(th)], e2 = [-Math.sin(th), -Math.cos(th)];
      [[e1, "1"], [e2, "2"]].forEach(function (a) {
        var u = a[0], px = CX + ARM * u[0], py = CY + ARM * u[1];
        out.push(ln("vel", CX, CY, px, py));
        out.push(ln("line", px - 12 * u[1], py + 12 * u[0], px + 12 * u[1], py - 12 * u[0]));
        out.push(tx("lab", CX + (ARM + 18) * u[0], CY + (ARM + 18) * u[1] + 4, a[1]));
      });
      var lx = CX - 45 * e1[0], ly = CY - 45 * e1[1];
      out.push(ln("vel", lx, ly, CX, CY), '<circle class="soft" cx="' + f(lx) + '" cy="' + f(ly) + '" r="6"/>');
      var d = [(e1[0] + e2[0]) / Math.SQRT2, (e1[1] + e2[1]) / Math.SQRT2];
      out.push(ln("line", CX - 12 * d[0], CY - 12 * d[1], CX + 12 * d[0], CY + 12 * d[1]));
      // the bars of the two times, in units of 2L/c
      [[m.t1, "1"], [m.t2, "2"]].forEach(function (r, k) {
        var y = 80 + 40 * k;
        out.push(rect("vel", X0, y, KB * r[0], 16));
        out.push(tx("num", X0 - 6, y + 12, it("t") + sub(r[1]), "end"));
        out.push(tx("num", X0 + KB * r[0] + 6, y + 12, n(r[0], 4), "start"));
      });
      out.push(ln("ref", X0 + KB, 66, X0 + KB, 156));
      out.push(tx("num", X0 + KB, 172, "2" + it("L") + "/" + it("c")));
      return out.join("");
    },
  };
})());
