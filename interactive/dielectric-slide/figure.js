/* E1, chapter 5, fig:cap-slab-field. A slab with the dielectric constant kappa and the thickness t lies on the lower
   plate of a capacitor with the gap d = 3.0 mm and the free charges +-sigma, sigma = 5.0 µC/m^2 (ex:cap-glass). The
   field of the free charges is E0 = sigma/eps0 in the whole gap; the bound charges sigma_b = (1 - 1/kappa) sigma on
   the faces of the slab give -E_b = -(1 - 1/kappa) E0 in the slab only, so the field is E0 in the air and E0/kappa
   in the slab. The voltage is V = E0 (d - t) + E0 t/kappa, and C/C0 = d/((d - t) + t/kappa) (eq:cap-layers), with
   eps0 = 8.8541878188e-12 F/m. Left, the plates and the signs: nine free signs on each plate and round(9 sigma_b/sigma)
   bound signs on each face of the slab, six at kappa = 3 as in figs/E1/e1-05-slab-field.py. Right, the field
   against the height on the same scale, positive downwards: E0 dashed, -E_b dotted and the sum solid. */
phbFigure("dielectric-slide", (function () {
  var EPS0 = 8.8541878188e-12, SIG = 5.0e-6, D = 3.0;
  var W = 360, H = 196, XA = 50, XB = 170, YT = 36, YB = 156;     // the plates: 120 px wide, 120 px apart
  var FX0 = 288, FK = 46;                                         // the field panel: px per E0, E = 0 at FX0
  function YH(h) { return YB - (YB - YT) * h / D; }             // the height h in mm above the lower plate
  function FX(e) { return FX0 + FK * e; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, i) { return it(s) + '<tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function signs(n, y, s, c) {
    var out = [], i;
    for (i = 0; i < n; i++) out.push(tx(c, XA + (i + 0.5) * (XB - XA) / n, y, s));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E0 = SIG / EPS0, E = E0 / v.kappa, Vv = E0 * (D - v.t) / 1000 + E * v.t / 1000;
      return { kappa: v.kappa, t: v.t, E0: E0 / 1000, E: E / 1000, sb: (1 - 1 / v.kappa) * SIG * 1e6, V: Vv,
        gain: D / ((D - v.t) + v.t / v.kappa), say: v.kappa === 1 ? "vacuum" : "slab" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var ys = YH(v.t), nb = Math.round(9 * (1 - 1 / v.kappa)), kb = 1 - 1 / v.kappa, ek = 1 / v.kappa;
      // the plates, the slab and the signs
      out.push(rect("fill-soft", XA, ys, XB - XA, YB - ys));
      out.push(ln("muted", XA, ys, XB, ys));
      out.push(rect("fill-a", XA, YT - 1.5, XB - XA, 3), rect("fill-ink", XA, YB - 1.5, XB - XA, 3));
      out.push(signs(9, YT - 5, "+", "lab a"), signs(9, YB + 13, "−", "lab"));
      if (nb > 0) out.push(signs(nb, ys + 10, "−", "num"), signs(nb, YB - 4, "+", "num a"));
      out.push(tx("lab a", XA - 6, YT + 4, "+" + it("σ"), "end"), tx("lab", XA - 6, YB + 4, "−" + it("σ"), "end"));
      if (nb > 0) {
        var yl = Math.min(ys + 9, YB - 19);
        out.push(tx("lab", XB + 6, yl, "−" + sub("σ", "b"), "start"), tx("lab", XB + 6, YB - 2, "+" + sub("σ", "b"), "start"));
      }
      var kap = it("κ") + " = " + t.num(v.kappa, 1);
      if (YB - ys >= 26) out.push(tx("lab", (XA + XB) / 2, (ys + YB) / 2 + 4, kap));
      else out.push(tx("lab", (XA + XB) / 2, ys - 8, kap));
      out.push(tx("num", (XA + XB) / 2, H - 8, it("d") + " = " + t.num(D, 1) + " mm, " +
        it("t") + " = " + t.num(v.t, 1) + " mm"));
      // the field across the gap, positive downwards, in units of E0
      out.push(rect("fill-soft", FX(-1.3), ys, FK * 2.6, YB - ys));
      out.push(ln("muted", FX(-1.3), YT, FX(1.3), YT), ln("muted", FX(-1.3), YB, FX(1.3), YB));
      out.push(ln("axis", FX(0), YT - 8, FX(0), YB + 8));
      out.push(ln("tick", FX(1), YB, FX(1), YB + 4));
      out.push(tx("num", FX(0), YB + 16, "0"), tx("num", FX(1), YB + 16, sub("E", "0")));
      out.push(ln("ref", FX(1), YT, FX(1), YB));
      if (nb > 0 || kb > 0) {
        out.push('<line class="line" x1="' + f(FX(-kb)) + '" y1="' + f(ys) + '" x2="' + f(FX(-kb)) + '" y2="' + f(YB) +
          '" stroke-dasharray="1.5 2.5"/>');
      }
      out.push('<polyline class="path" points="' + [[FX(1), YT], [FX(1), ys], [FX(ek), ys], [FX(ek), YB]]
        .map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      var ym = (ys + YB) / 2 + 4;
      out.push(tx("lab a", FX(ek) + 5, ym, it("E"), "start"));
      if (kb > 0) out.push(tx("lab", FX(-kb) - 5, ym, "−" + sub("E", "b"), "end"));
      return out.join("");
    },
  };
})());
