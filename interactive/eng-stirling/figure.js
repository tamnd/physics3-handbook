/* T1, chapter 6, fig:eng-stirling (b). The ideal Stirling cycle of the toy engine of ex:eng-toy: air between 80 and
   82 cm^3, n = 101 kPa x 82 cm^3/(R x 318 K) = 3.13e-3 mol, with the hot plate at th and the cold plate at tc (°C).
   The work of a turn is n R (T_h - T_c) ln(82/80) (eq:eng-stirling-work). The hot isotherm takes in n R T_h ln(82/80);
   with no regenerator the flame must also warm the air at a fixed volume, C_V (T_h - T_c) with C_V = 5/2 n R, and a
   regenerator of share e gives back e of that. At the start values (70 °C, 20 °C, e = 1) the work is 32.2 mJ and the
   efficiency 0.146, as in ex:eng-toy and figs/T1/t1-06-stirling.py; e = 0 gives 0.0093. With the bottom plate
   the colder one, an engine turned the old way would run its loop anticlockwise and take work. So it turns backward,
   and the loop runs clockwise again and gives work, as on ice in lab:eng-stirling. */
phbFigure("eng-stirling", (function () {
  var R = 8.314, VA = 80, VB = 82, N = 101e3 * 82e-6 / (R * 318), LN = Math.log(VB / VA);
  var W = 380, H = 232, GX0 = 46, GX1 = 362, YB = 200, YT = 26, V0 = 79.5, V1 = 82.5, P0 = 80, P1 = 130;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function X(V) { return GX0 + (GX1 - GX0) * (V - V0) / (V1 - V0); }
  function Y(p) { return YB - (YB - YT) * (p - P0) / (P1 - P0); }      // kPa
  function P(V, T) { return N * R * T / (V * 1e-6) / 1000; }
  function iso(T, va, vb) {
    var pts = [], k, V;
    for (k = 0; k <= 40; k++) { V = va + (vb - va) * k / 40; pts.push(f(X(V)) + "," + f(Y(P(V, T)))); }
    return pts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = v.th + 273.15, tc = v.tc + 273.15, hi = Math.max(th, tc), lo = Math.min(th, tc);
      var w = N * R * (hi - lo) * LN, qin = N * R * hi * LN + (1 - v.e) * 2.5 * N * R * (hi - lo), say;
      if (hi - lo < 0.5) say = "same";
      else if (th < tc) say = "backward";
      else if (v.e > 0.995) say = "perfect";
      else if (v.e < 0.005) say = "none";
      else say = "part";
      return { w: 1000 * w, qin: qin, eta: hi - lo < 0.5 ? 0 : w / qin, etac: 1 - lo / hi, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var th = v.th + 273.15, tc = v.tc + 273.15, up = iso(th, VA, VB), dn = iso(tc, VB, VA);
      out.push('<polygon class="fill-soft" points="' + up.concat(dn).join(" ") + '"/>');
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 80; k <= 82; k++) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      }
      for (k = P0; k <= P1; k += 10) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (kPa)", "start"));
      out.push(tx("lab", GX1, YB + 28, it("V") + " (cm³)", "end"));
      out.push('<polyline class="path" points="' + up.join(" ") + '"/>', '<polyline class="path" points="' + dn.join(" ") + '"/>');
      out.push(ln("path", X(VA), Y(P(VA, tc)), X(VA), Y(P(VA, th))), ln("path", X(VB), Y(P(VB, th)), X(VB), Y(P(VB, tc))));
      out.push(tx("lab", X(VB) + 6, Y(P(VB, th)) + 4, t.num(v.th, 0) + " °C", "start"));
      out.push(tx("lab", X(VB) + 6, Y(P(VB, tc)) + 4, t.num(v.tc, 0) + " °C", "start"));
      out.push(tx("lab a", GX1, YT, it("W") + " = " + t.num(m.w, 1) + " mJ,  " + it("η") + " = " + t.num(m.eta, 3), "end"));
      out.push(tx("lab", GX1, YT + 16, it("η") + sub("C") + " = " + t.num(m.etac, 3), "end"));
      if (m.say === "backward") {
        out.push(tx("lab", GX1, YT + 32, vi ? "quay ngược: vòng vẫn theo chiều kim đồng hồ" : "turning backward: the loop is clockwise again", "end"));
      }
      return out.join("");
    },
  };
})());
