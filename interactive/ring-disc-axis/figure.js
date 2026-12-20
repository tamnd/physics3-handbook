/* E1, chapter 2, fig:efl-ring-field. The axial field of a ring, E_z = kQz/(z^2 + R^2)^(3/2), in units of kQ/R^2,
   against u = z/R from 0 to 4, with the point-charge field kQ/z^2 (dashed, from u = sqrt 2, where it enters the
   frame), as in the still program figs/E1/e1-02-ring-field.py. The peak at R/sqrt 2 (0.385) and the Example at
   z = 2R stay marked; the reader's point P moves on the curve, with the point-charge value above it. At z = 2R it is
   the still picture with the point P on the Example. */
phbFigure("ring-disc-axis", (function () {
  var W = 340, H = 212, X0 = 42, Y0 = 182, XS = 68, YS = 320, ZM = 1 / Math.sqrt(2);

  function f(x) { return Number(x).toFixed(2); }
  function X(u) { return X0 + XS * u; }
  function Y(e) { return Y0 - YS * e; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ez(u) { return u / Math.pow(u * u + 1, 1.5); }
  function curve(c, fn, u0, u1) {
    var pts = [], k;
    for (k = 0; k <= 200; k++) {
      var u = u0 + (u1 - u0) * k / 200;
      pts.push(f(X(u)) + "," + f(Y(fn(u))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function dot(c, u, e, r) { return '<circle class="' + c + '" cx="' + f(X(u)) + '" cy="' + f(Y(e)) + '" r="' + r + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = ez(v.z), P = 1 / (v.z * v.z);
      return { E: E, P: P, ratio: E / P, z: v.z, say: v.z < 1.5 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = 1; k <= 4; k++) out.push(ln("grid", X(k), Y(0), X(k), Y(0.5)));
      for (k = 1; k <= 5; k++) out.push(ln("grid", X(0), Y(k / 10), X(4), Y(k / 10)));
      for (k = 0; k <= 4; k++) out.push(tx("num", X(k), Y0 + 13, String(k)));
      for (k = 0; k <= 5; k++) out.push(tx("num", X0 - 5, Y(k / 10) + 3.5, t.num(k / 10, 1), "end"));
      out.push(ln("axis", X(0), Y(0), X(4.15), Y(0)), ln("axis", X(0), Y(0), X(0), Y(0.52)));
      out.push(tx("lab", X(4.15), Y0 - 6, '<tspan class="it">z</tspan>/<tspan class="it">R</tspan>', "end"));
      out.push(tx("lab", X0 + 5, 12, '<tspan class="it">E</tspan><tspan class="sub" dy="3">z</tspan>' +
        '<tspan dy="-3"> / (</tspan><tspan class="it">kQ</tspan>/<tspan class="it">R</tspan>' +
        '<tspan class="sup" dy="-4">2</tspan><tspan dy="4">)</tspan>', "start"));
      // the two curves, the peak and the Example
      out.push(curve("alt", function (u) { return 1 / (u * u); }, Math.sqrt(2), 4));
      out.push(tx("lab", X(1.62), Y(1 / (1.55 * 1.55)) + 4, '<tspan class="it">kQ</tspan>/<tspan class="it">z</tspan>' +
        '<tspan class="sup" dy="-4">2</tspan>', "start"));
      out.push(curve("path", ez, 0, 4));
      out.push(ln("ref", X(ZM), Y(0), X(ZM), Y(ez(ZM))), dot("dot-a", ZM, ez(ZM), 2.6));
      out.push(tx("num", X(ZM) + 4, Y(0) - 5, '<tspan class="it">R</tspan>/√2', "start"));
      out.push(tx("num", X(ZM), Y(ez(ZM)) - 7, t.num(0.385, 3)));
      out.push(dot("dot", 2, ez(2), 2.6));
      out.push(tx("num", X(2) - 5, Y(ez(2)) + 13, t.lang === "vi" ? "Ví dụ" : "Example", "end"));
      // the reader's point, and the point-charge value above it
      var up = Math.min(m.P, 0.52);
      out.push(ln("ref", X(v.z), Y(0), X(v.z), Y(up)));
      if (m.P <= 0.52) out.push(dot("dot", v.z, m.P, 2.4));
      out.push(dot("dot-a", v.z, m.E, 3.6));
      out.push(tx("lab a", X(v.z) + 6, Y(m.E) - 6, "P", "start"));
      return out.join("");
    },
  };
})());
