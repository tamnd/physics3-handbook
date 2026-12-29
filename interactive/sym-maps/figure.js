/* Q3, chapter 1, fig:sym-ball. A change of all states of a spin one half, on the ball of directions: before on the left, after on the
   right. The change is a star on the two amplitudes (the mirror that takes y to -y), or not, and then a turn around the axis y. Two
   states are changed together with the three axes. The model works with the amplitudes, and the picture shows their directions. */
phbFigure("sym-maps", (function () {
  var W = 420, HT = 236, OY = 118, R = 80, TURN = -25 * Math.PI / 180, LIFT = 20 * Math.PI / 180, RAD = Math.PI / 180;
  var ONE = [40, 50], AXES = [[90, 0, "x"], [90, 90, "y"], [0, 0, "z"]];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle">' + s + "</text>"; }
  function page(ox, p) {
    var x = p[0] * Math.cos(TURN) - p[1] * Math.sin(TURN), y = p[0] * Math.sin(TURN) + p[1] * Math.cos(TURN);
    return [ox + R * y, OY - R * (p[2] * Math.cos(LIFT) - x * Math.sin(LIFT))];
  }
  function arrow(line, fill, a, b) {
    var x = b[0] - a[0], y = b[1] - a[1], d = Math.sqrt(x * x + y * y), k = d > 6 ? 1 - 5 / d : 0, s = Math.min(9, d);
    if (d < 3) return '<circle class="' + fill + '" cx="' + f(b[0]) + '" cy="' + f(b[1]) + '" r="3"/>';
    x /= d; y /= d;
    return ln(line, a[0], a[1], a[0] + k * (b[0] - a[0]), a[1] + k * (b[1] - a[1])) +
      '<path class="' + fill + ' head" d="M' + f(b[0]) + " " + f(b[1]) + "L" + f(b[0] - s * x - 0.42 * s * y) + " " + f(b[1] - s * y + 0.42 * s * x) +
      "L" + f(b[0] - s * x + 0.42 * s * y) + " " + f(b[1] - s * y - 0.42 * s * x) + 'Z"/>';
  }
  /* a state is [Re a, Im a, Re b, Im b] */
  function state(t, p) { var h = t * RAD / 2; return [Math.cos(h), 0, Math.sin(h) * Math.cos(p * RAD), Math.sin(h) * Math.sin(p * RAD)]; }
  function change(v, z) {
    var h = v.r * RAD / 2, c = Math.cos(h), s = Math.sin(h), g = v.m ? -1 : 1;
    return [c * z[0] - s * z[2], g * (c * z[1] - s * z[3]), s * z[0] + c * z[2], g * (s * z[1] + c * z[3])];
  }
  function along(z) {
    return [2 * (z[0] * z[2] + z[1] * z[3]), 2 * (z[0] * z[3] - z[1] * z[2]), z[0] * z[0] + z[1] * z[1] - z[2] * z[2] - z[3] * z[3]];
  }
  function chance(u, w) {
    var x = u[0] * w[0] + u[1] * w[1] + u[2] * w[2] + u[3] * w[3], y = u[0] * w[1] - u[1] * w[0] + u[2] * w[3] - u[3] * w[2];
    return 100 * (x * x + y * y);
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var a = state(ONE[0], ONE[1]), b = state(v.t, v.p), say = "turn";
      if (!v.m && v.r === 0) say = "none";
      else if (v.m && v.r === 0) say = "mirror";
      else if (v.m && v.r === 180) say = "opposite";
      else if (v.m) say = "both";
      return { before: chance(a, b), after: chance(change(v, a), change(v, b)), say: say };
    },
    draw: function (v) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], n, i, d, p, z, ox;
      for (n = 0; n < 2; n++) {
        ox = n ? 312 : 104;
        out.push('<circle class="ref" fill="none" cx="' + ox + '" cy="' + OY + '" r="' + R + '"/>');
        d = [];
        for (i = 0; i <= 72; i++) { p = page(ox, [Math.cos(i * Math.PI / 36), Math.sin(i * Math.PI / 36), 0]); d.push(f(p[0]) + " " + f(p[1])); }
        out.push('<path class="ref" fill="none" d="M' + d.join("L") + '"/>');
        for (i = 0; i < 3; i++) {
          z = state(AXES[i][0], AXES[i][1]);
          d = along(n ? change(v, z) : z);
          p = page(ox, [1.12 * d[0], 1.12 * d[1], 1.12 * d[2]]);
          out.push(ln("ref", ox, OY, p[0], p[1]));
          p = page(ox, [1.27 * d[0], 1.27 * d[1], 1.27 * d[2]]);
          out.push(tx(p[0], p[1] + 4, AXES[i][2]));
        }
        z = state(ONE[0], ONE[1]);
        out.push(arrow("line", "fill-ink", [ox, OY], page(ox, along(n ? change(v, z) : z))));
        z = state(v.t, v.p);
        out.push(arrow("path", "fill-a", [ox, OY], page(ox, along(n ? change(v, z) : z))));
      }
      out.push(arrow("line", "fill-ink", [194, 24], [222, 24]));
      return out.join("");
    },
  };
})());
