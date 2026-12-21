/* M2, chapter 7, fig:trw-quarter-layer. A harmonic wave goes from a string of Z1 = 0.1 kg/s through a layer of
   impedance Z2 and thickness d into a string of Z3 = 0.9 kg/s, all at 10 N, at 500 Hz. The layer ends in Z3, so at its
   front the wave sees Z_in = Z2 (Z3 cos kd + i Z2 sin kd)/(Z2 cos kd + i Z3 sin kd), and R = (Z1 - Z_in)/(Z1 + Z_in),
   as _m2_07.layer_r. (a) The three strings, the layer in the accent and drawn to its thickness in its own wavelengths.
   (b) |R| against d/lambda2 for the live Z2 (accent) and the dot at the live thickness; the grey curve is the layer
   of the still picture, figs/M2/m2-07-quarter-layer.py (Z2 = sqrt(Z1 Z3) = 0.3 kg/s), drawn when Z2 is another. All
   the curves meet at 0.8 at d = 0, lambda2/2 and lambda2, so the name of the grey curve sits in the free band above 0.8. */
phbFigure("trw-matching-layer", (function () {
  var W = 340, H = 186, Z1 = 0.1, Z3 = 0.9, ZREF = 0.3;
  var GX0 = 196, GXS = 128, GY0 = 150, GYS = 120;           // the graph of panel (b)
  var SY = 104, S0 = 12, S1 = 64, LS = 72, S3 = 172;       // the strings of panel (a)

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x1, y1, x2, y2) {
    return '<rect class="' + c + '" x="' + f(Math.min(x1, x2)) + '" y="' + f(Math.min(y1, y2)) + '" width="' +
      f(Math.abs(x2 - x1)) + '" height="' + f(Math.abs(y2 - y1)) + '"/>';
  }
  function zn(n) { return '<tspan class="it">Z</tspan><tspan class="sub" dy="3">' + n + "</tspan>"; }
  // |R| of the layer: Z_in as a complex number (a + ib)/(c + ie), then (Z1 - Z_in)/(Z1 + Z_in)
  function rabs(d, z2) {
    var k = 2 * Math.PI * d, c = Math.cos(k), s = Math.sin(k);
    var na = z2 * Z3 * c, nb = z2 * z2 * s, da = z2 * c, db = Z3 * s, den = da * da + db * db;
    var re = (na * da + nb * db) / den, im = (nb * da - na * db) / den;
    var mr = Z1 - re, pr = Z1 + re;
    return Math.sqrt((mr * mr + im * im) / (pr * pr + im * im));
  }
  function GX(d) { return GX0 + GXS * d; }
  function GY(r) { return GY0 - GYS * r; }
  function curve(c, z2) {
    var pts = [];
    for (var k = 0; k <= 200; k++) pts.push(f(GX(k / 200)) + "," + f(GY(rabs(k / 200, z2))));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.round(rabs(v.d, v.z) * 1e12) / 1e12, sn = Math.abs(Math.sin(2 * Math.PI * v.d));
      return { Rabs: r, Rsq: r * r, lam: 20 / v.z, dmm: 20 * v.d / v.z,
               say: v.d === 0 ? "none" : Math.abs(v.z - Z1) < 1e-9 || Math.abs(v.z - Z3) < 1e-9 ? "same" : sn < 1e-9 ? "half" : r < 0.005 ? "match" : "part" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      // (a) the strings: thin, the layer, thick; the incoming wave; the thickness of the layer
      var L = LS * v.d, e = S1 + L;
      out.push(rect("fill-ink", S0, SY - 0.8, S1, SY + 0.8));
      out.push(rect("fill-ink", e, SY - 3.5, S3, SY + 3.5));
      if (L > 0) out.push(rect("fill-a", S1, SY - 2, e, SY + 2));
      out.push('<circle class="dot-a" cx="' + f(S1) + '" cy="' + f(SY) + '" r="2.4"/>');
      if (L > 0) out.push('<circle class="dot-a" cx="' + f(e) + '" cy="' + f(SY) + '" r="2.4"/>');
      out.push(tx("lab", (S0 + S1) / 2, SY + 20, zn("1")), tx("lab", (e + S3) / 2, SY + 20, zn("3")));
      if (L >= 6) out.push(tx("lab a", S1 + Math.max(L / 2, 6), SY - 26, zn("2")));
      out.push(ln("line", S0 + 2, SY - 40, S1 - 10, SY - 40),
        '<path class="fill-ink" d="M ' + f(S1 - 6) + " " + f(SY - 40) + " l -7 -3.2 v 6.4 z\"/>");
      out.push(tx("num", (S0 + S1) / 2 - 2, SY - 46, vi ? "sóng tới" : "incoming"));
      if (L > 0) {
        out.push(ln("tick", S1, SY + 28, e, SY + 28), ln("tick", S1, SY + 24, S1, SY + 32), ln("tick", e, SY + 24, e, SY + 32));
      }
      out.push(tx("num", S1 + Math.max(L, 0) / 2, SY + 44, '<tspan class="it">d</tspan> = ' + t.num(m.dmm, 1) + " mm"));
      // (b) |R| against d/lambda2
      [0.25, 0.5, 0.75, 1].forEach(function (d) { out.push(ln("grid", GX(d), GY(0), GX(d), GY(1))); });
      [0.4, 0.8].forEach(function (r) { out.push(ln("grid", GX(0), GY(r), GX(1), GY(r))); });
      out.push(ln("axis", GX(0), GY(0), GX(1.03), GY(0)), ln("axis", GX(0), GY(0), GX(0), GY(1.03)));
      [0, 0.25, 0.5, 0.75, 1].forEach(function (d) {
        out.push(tx("num", GX(d), GY0 + 13, d === 0 || d === 1 ? String(d) : t.num(d, 2)));
      });
      [0, 0.4, 0.8].forEach(function (r) { out.push(tx("num", GX0 - 7, GY(r) + 3.5, r === 0 ? "0" : t.num(r, 1), "end")); });
      out.push(tx("lab", GX0 + 5, GY(1.03) + 2, "|ℛ|", "start"));
      out.push(tx("lab", W - 2, GY0 + 28, '<tspan class="it">d</tspan>/<tspan class="it">λ</tspan>' +
        '<tspan class="sub" dy="3">2</tspan>', "end"));
      if (Math.abs(v.z - ZREF) > 1e-9) {
        out.push(curve("muted", ZREF));
        out.push(ln("muted", GX(0.5), GY(0.93), GX(0.58), GY(0.93)), tx("num", GX(0.6), GY(0.93) + 3.5, zn("2") +
          '<tspan dy="-3"> = ' + t.num(ZREF, 1) + " kg/s</tspan>", "start"));
      }
      out.push(curve("path", v.z));
      out.push('<circle class="dot-a" cx="' + f(GX(v.d)) + '" cy="' + f(GY(m.Rabs)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
