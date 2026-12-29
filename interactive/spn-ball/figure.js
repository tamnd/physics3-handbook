/* Q2, chapter 9, fig:spn-precession. The direction of a spin one half runs around a magnetic field, and beside the ball stand the
   hands of its two amplitudes for the results along z. The field lies in the plane of x and z. The particle is an electron, so the
   direction turns around the field like a right-handed screw. The state is turned with the operator cos - i sigma_n sin. */
phbFigure("spn-ball", (function () {
  var W = 420, HT = 236, OX = 118, OY = 118, R = 92, TURN = -25 * Math.PI / 180, LIFT = 20 * Math.PI / 180;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle">' + s + "</text>"; }
  function page(p) {
    var x = p[0] * Math.cos(TURN) - p[1] * Math.sin(TURN), y = p[0] * Math.sin(TURN) + p[1] * Math.cos(TURN);
    return [OX + R * y, OY - R * (p[2] * Math.cos(LIFT) - x * Math.sin(LIFT))];
  }
  function head(c, a, b) {
    var x = b[0] - a[0], y = b[1] - a[1], d = Math.sqrt(x * x + y * y);
    if (d < 3) return '<circle class="' + c + '" cx="' + f(b[0]) + '" cy="' + f(b[1]) + '" r="3"/>';
    x /= d; y /= d;
    var s = Math.min(9, d);
    return '<path class="' + c + ' head" d="M' + f(b[0]) + " " + f(b[1]) + "L" + f(b[0] - s * x - 0.42 * s * y) + " " + f(b[1] - s * y + 0.42 * s * x) +
      "L" + f(b[0] - s * x + 0.42 * s * y) + " " + f(b[1] - s * y - 0.42 * s * x) + 'Z"/>';
  }
  function arrow(line, fill, a, b) {
    var x = b[0] - a[0], y = b[1] - a[1], d = Math.sqrt(x * x + y * y), k = d > 6 ? 1 - 5 / d : 0;
    return ln(line, a[0], a[1], a[0] + k * x, a[1] + k * y) + head(fill, a, b);
  }
  function state(v, t) {
    var h = Math.PI * t, c = Math.cos(h), s = Math.sin(h), q = v.s * Math.PI / 360, g = v.g * Math.PI / 180;
    var a = Math.cos(q), b = Math.sin(q), u = Math.cos(g) * a + Math.sin(g) * b, w = Math.sin(g) * a - Math.cos(g) * b;
    return [c * a, -s * u, c * b, -s * w];
  }
  function arrowOf(z) {
    return [2 * (z[0] * z[2] + z[1] * z[3]), 2 * (z[0] * z[3] - z[1] * z[2]), z[0] * z[0] + z[1] * z[1] - z[2] * z[2] - z[3] * z[3]];
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var z = state(v, v.t), say = "run";
      if (Math.abs(Math.sin((v.s - v.g) * Math.PI / 180)) < 1e-9) say = "still";
      else if (v.t < 1e-9) say = "start";
      else if (Math.abs(v.t - 1) < 1e-9) say = "once";
      else if (Math.abs(v.t - 2) < 1e-9) say = "twice";
      return { turn: 360 * v.t, up: 100 * (z[0] * z[0] + z[1] * z[1]), say: say };
    },
    draw: function (v) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], i, d, p, z, g = v.g * Math.PI / 180, o = [OX, OY], y;
      out.push('<circle class="ref" fill="none" cx="' + OX + '" cy="' + OY + '" r="' + R + '"/>');
      d = [];
      for (i = 0; i <= 72; i++) { p = page([Math.cos(i * Math.PI / 36), Math.sin(i * Math.PI / 36), 0]); d.push(f(p[0]) + " " + f(p[1])); }
      out.push('<path class="ref" fill="none" d="M' + d.join("L") + '"/>');
      p = page([0, 0, 1]); out.push(ln("ref", o[0], o[1], p[0], p[1]));
      p = page([1.12, 0, 0]); out.push(ln("ref", o[0], o[1], p[0], p[1]));
      if (Math.abs(v.g - 90) > 14) out.push(tx(p[0] - 8, p[1] + 8, "x"));
      if (v.g > 14 && v.g < 166) { p = page([0, 0, 1]); out.push(tx(p[0], p[1] - 10, "z")); }
      d = [];
      for (i = 0; i <= 72; i++) { p = page(arrowOf(state(v, i / 72))); d.push(f(p[0]) + " " + f(p[1])); }
      out.push('<path class="line" fill="none" d="M' + d.join("L") + '"/>');
      p = page([1.12 * Math.sin(g), 0, 1.12 * Math.cos(g)]); out.push(arrow("line", "fill-ink", o, p));
      z = page([1.25 * Math.sin(g), 0, 1.25 * Math.cos(g)]); out.push(tx(z[0], z[1] + 4, "B"));
      z = state(v, v.t);
      p = page(arrowOf(z)); out.push(arrow("path", "fill-a", o, p));
      for (i = 0; i < 2; i++) {
        y = 62 + 112 * i;
        out.push('<circle class="ref" fill="none" cx="340" cy="' + y + '" r="44"/>', tx(272, y + 4, i ? "\u2212z" : "+z"));
        d = Math.sqrt(z[2 * i] * z[2 * i] + z[2 * i + 1] * z[2 * i + 1]);
        if (d > 0.02) out.push(arrow("path", "fill-a", [340, y], [340 + 44 * z[2 * i], y - 44 * z[2 * i + 1]]));
      }
      return out.join("");
    },
  };
})());
