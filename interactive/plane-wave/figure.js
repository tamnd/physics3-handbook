/* E1, chapter 13, fig:emw-plane-wave. The fields of a plane wave along +z, as in figs/E1/e1-13-plane-wave-3d.py:
   E = E0 cos(kz - wt) along x (ink, in the plane of x and z) and c B = E0 cos(kz - wt) along y (accent, in the plane
   of y and z), over two wavelengths L = 3, with 25 arrows that are left out where |cos| < 0.08. The point (x, y, z)
   is drawn at P(z, x, y) = (z, -y, x), a rotation, seen with the camera of figlib at azimuth -70 and elevation 18.
   The reader sets the time t/T; the pattern moves along +z by t/T of a wavelength, and E and c B stay equal. */
phbFigure("plane-wave", (function () {
  var L = 3, NA = 25, W = 440, H = 192, S = 54;
  var AZ = -70 * Math.PI / 180, EL = 18 * Math.PI / 180;
  var EYE = [Math.cos(EL) * Math.cos(AZ), Math.cos(EL) * Math.sin(AZ), Math.sin(EL)];
  var RN = Math.hypot(EYE[0], EYE[1]), RIGHT = [-EYE[1] / RN, EYE[0] / RN, 0];
  var UP = [EYE[1] * RIGHT[2] - EYE[2] * RIGHT[1], EYE[2] * RIGHT[0] - EYE[0] * RIGHT[2],
    EYE[0] * RIGHT[1] - EYE[1] * RIGHT[0]];
  var OX = 24 + 0.85 * S, OY = 22 + 1.3 * S;

  function f(x) { return Number(x).toFixed(2); }
  // the point (x, y, z) of the wave on the page
  function Q(z, x, y) {
    var p = [z, -y, x];
    return [OX + S * (p[0] * RIGHT[0] + p[1] * RIGHT[1] + p[2] * RIGHT[2]),
      OY - S * (p[0] * UP[0] + p[1] * UP[1] + p[2] * UP[2])];
  }
  function ln(c, a, b) {
    return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(b[0]) + '" y2="' + f(b[1]) + '"/>';
  }
  function head(c, a, b, h, w) {
    var n = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n;
    var bx = b[0] - ux * h, by = b[1] - uy * h;
    return '<polygon class="' + c + '" points="' + f(b[0]) + "," + f(b[1]) + " " + f(bx - uy * w) + "," +
      f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arrow(c, hc, a, b, h, w) {
    var n = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (n < h) return head(hc, a, b, n, w * n / h);
    return ln(c, a, [b[0] - (b[0] - a[0]) / n * h * 0.8, b[1] - (b[1] - a[1]) / n * h * 0.8]) + head(hc, a, b, h, w);
  }
  function tx(c, p, dx, dy, s, anchor) {
    return '<text class="' + c + '" x="' + f(p[0] + dx) + '" y="' + f(p[1] + dy) + '" text-anchor="' +
      (anchor || "middle") + '">' + s + "</text>";
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = Math.cos(2 * Math.PI * v.t);   // cos(k 0 - w t) at z = 0
      return { tT: v.t, E: e, B: e, say: "move" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, z, c;
      function cs(z) { return Math.cos(2 * Math.PI * (z / L - v.t)); }
      // the axes, from a corner behind the start of the wave
      var o = Q(-0.4, 0, 0);
      out.push(arrow("muted", "fill-ink", o, Q(2 * L + 0.9, 0, 0), 6, 2.6), tx("lab it", Q(2 * L + 0.9, 0, 0), 9, 4, "z"));
      out.push(arrow("muted", "fill-ink", o, Q(-0.4, 1.3, 0), 6, 2.6), tx("lab it", Q(-0.4, 1.3, 0), 0, -5, "x"));
      out.push(arrow("muted", "fill-ink", o, Q(-0.4, 0, 1.3), 6, 2.6), tx("lab it", Q(-0.4, 0, 1.3), -6, 8, "y"));
      // how far the crest that was at z = 0 has gone: a grey line at the height of the crests
      if (v.t > 0.005) out.push(ln("ref", Q(0, 1.12, 0), Q(L * v.t, 1.12, 0)), ln("ref", Q(0, 1.0, 0), Q(0, 1.2, 0)));
      var pe = [], pb = [];
      for (k = 0; k <= 400; k++) {
        z = 2 * L * k / 400;
        pe.push(Q(z, cs(z), 0));
        pb.push(Q(z, 0, cs(z)));
      }
      out.push(poly("line", pe), poly("path", pb));
      for (k = 0; k < NA; k++) {
        z = 2 * L * k / (NA - 1);
        c = cs(z);
        if (Math.abs(c) < 0.08) continue;
        out.push(arrow("tick", "fill-ink", Q(z, 0, 0), Q(z, c, 0), 5, 2.2));
        out.push(arrow("soft", "fill-a", Q(z, 0, 0), Q(z, 0, c), 5, 2.2));
      }
      // the names at the start of each curve: E to the left of its end, B below its end or, when it is behind, to the left
      c = cs(0);
      out.push(tx("lab", Q(0, c, 0), -6, -2, "<tspan font-weight=\"bold\">E</tspan>", "end"));
      out.push(c >= 0 ? tx("lab a", Q(0, 0, c), 0, 15, "<tspan font-weight=\"bold\">B</tspan>") :
        tx("lab a", Q(0, 0, c), -6, 4, "<tspan font-weight=\"bold\">B</tspan>", "end"));
      out.push(arrow("line", "fill-ink", Q(2 * L + 0.2, 1.1, 0), Q(2 * L + 0.9, 1.1, 0), 7, 3));
      out.push(tx("lab it", Q(2 * L + 0.55, 1.1, 0), 0, -7, "c"));
      return out.join("");
    },
  };
})());
