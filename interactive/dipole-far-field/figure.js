/* E1, chapter 2, fig:efl-dipole-loglog. The field on the axis of a dipole, E = kq[1/(z - d/2)^2 - 1/(z + d/2)^2], in
   units of kq/d^2, against z/d from 0.6 to 40 on log-log axes (E from 1e-5 to 1e2), with the field kq/z^2 of one
   charge (grey, slope -2) and the far field 2kp/z^3 = 2kqd/z^3 (dashed, slope -3), as in the still program
   figs/E1/e1-02-dipole-loglog.py. The point P on the exact curve and its partner on the far-field line move with the
   slider; the slope is z E'/E. At z = 5d it is the still picture with the point of the ratio 1.0203. */
phbFigure("dipole-far-field", (function () {
  var W = 340, H = 214, X0 = 44, Y0 = 186, PW = 280, PH = 168, LX0 = Math.log10(0.6), LX1 = Math.log10(40);

  function f(x) { return Number(x).toFixed(2); }
  function X(z) { return X0 + PW * (Math.log10(z) - LX0) / (LX1 - LX0); }
  function Y(e) { return Y0 - PH * (Math.log10(e) + 5) / 7; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function exact(z) { var a = z - 0.5, b = z + 0.5; return 1 / (a * a) - 1 / (b * b); }
  function curve(c, fn) {
    var pts = [], k;
    for (k = 0; k <= 240; k++) {
      var z = 0.6 * Math.pow(40 / 0.6, k / 240), e = fn(z);
      if (e <= 1e2 * 1.02) pts.push(f(X(z)) + "," + f(Y(e)));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function pow10(k) { return "10" + '<tspan class="sup" dy="-4">' + (k < 0 ? "−" + (-k) : k) + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = v.z, a = z - 0.5, b = z + 0.5, e = exact(z), d = -2 / (a * a * a) + 2 / (b * b * b);
      return { ratio: e / (2 / (z * z * z)), slope: z * d / e, z: z, say: z < 3 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j;
      for (k = 0; k <= 1; k++) {
        for (j = 2; j <= 9; j++) {
          var zz = j * Math.pow(10, k - 1);
          if (zz >= 0.6 && zz <= 40) out.push(ln("grid", X(zz), Y(1e-5), X(zz), Y(1e2)));
        }
      }
      [1, 10].forEach(function (z) { out.push(ln("grid", X(z), Y(1e-5), X(z), Y(1e2)), tx("num", X(z), Y0 + 13, String(z))); });
      for (k = -5; k <= 2; k++) {
        out.push(ln("grid", X(0.6), Y(Math.pow(10, k)), X(40), Y(Math.pow(10, k))));
        out.push(tx("num", X0 - 5, Y(Math.pow(10, k)) + 3.5, pow10(k), "end"));
      }
      out.push(ln("axis", X(0.6), Y0, X(40) + 6, Y0), ln("axis", X0, Y0, X0, Y(1e2) - 4));
      out.push(tx("lab", X(40) + 6, Y0 - 6, '<tspan class="it">z</tspan>/<tspan class="it">d</tspan>', "end"));
      out.push(tx("lab", X0 + 5, 11, '<tspan class="it">E</tspan> / (<tspan class="it">kq</tspan>/' +
        '<tspan class="it">d</tspan><tspan class="sup" dy="-4">2</tspan><tspan dy="4">)</tspan>', "start"));
      // the field of one charge, the far field and the exact field
      out.push(curve("muted", function (z) { return 1 / (z * z); }));
      out.push(curve("alt", function (z) { return 2 / (z * z * z); }));
      out.push(curve("path", exact));
      out.push(tx("num", X(5), Y(1 / 25) - 7, '<tspan class="it">kq</tspan>/<tspan class="it">z</tspan>' +
        '<tspan class="sup" dy="-4">2</tspan><tspan dy="4">, ' + (t.lang === "vi" ? "hệ số góc " : "slope ") + "−2</tspan>", "start"));
      out.push(tx("lab", X(10) - 4, Y(2 / 1000) + 12, '2<tspan class="it">kp</tspan>/<tspan class="it">z</tspan>' +
        '<tspan class="sup" dy="-4">3</tspan>', "end"));
      out.push(tx("num", X(25) - 4, Y(2 / 15625) + 12, (t.lang === "vi" ? "hệ số góc " : "slope ") + "−3", "end"));
      out.push(tx("lab a", X(1.1) + 6, Y(exact(1.1)) + 4, t.lang === "vi" ? "lưỡng cực" : "dipole", "start"));
      // the reader's point on the exact curve and on the far field
      var e = exact(v.z), fz = 2 / (v.z * v.z * v.z);
      out.push(ln("ref", X(v.z), Y0, X(v.z), Y(Math.max(e, fz))));
      out.push('<circle class="dot" cx="' + f(X(v.z)) + '" cy="' + f(Y(fz)) + '" r="2.4"/>');
      out.push('<circle class="dot-a" cx="' + f(X(v.z)) + '" cy="' + f(Y(e)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
