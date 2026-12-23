/* A1, chapter 12, fig:bbg-olbers-sum, moving: the sky of a universe of stars that does not change, as it ages.
   The model of section 01 (figs/A1/_a1_12b.py): one star like the Sun in each cube 4000 light-years on a side,
   n = 1 / (4000 ly)^3, each of radius R = 6.957e8 m (the nominal solar radius, IAU 2015 B3, prsa2016). A line of
   sight meets a star after a mean free path lambda = 1 / (n pi R^2) = 3.56e40 m = 3.77e24 light-years. In a
   universe of age t a line of sight reaches out ct, so the fraction of the sky covered by stars is
   f = 1 - exp(-ct / lambda) = 1 - exp(-t / t_cover), t_cover = 3.77e24 yr. Each star seen is as bright per unit of
   sky as the surface of the Sun, so the sky is f times as bright as the surface of the Sun, and gives
   f 4 pi / (pi (R / au)^2) = 184 955 f times the light that the Sun gives us. At 13.8 Gyr, f = 3.7e-15 and the sky
   gives 6.8e-10 of sunlight; f reaches 1/2 at 2.6e24 yr.
   The picture: on the left a small patch of sky, drawn so that about 930 star discs would fill it, with the
   expected number of stars of age t, (t / t_cover) x 928, drawn as discs at fixed random places (so that stars
   are added, not moved, as t grows; past 5000 discs the patch is drawn full). On the right f against log10 t. */
phbFigure("bbg-olbers", (function () {
  var W = 640, H = 330;
  var LY_M = 9.4607304725808e15, R_SUN = 6.957e8, AU = 1.495978707e11, SPACING = 4000;
  var N_SI = 1 / Math.pow(SPACING * LY_M, 3);
  var LAMBDA_M = 1 / (N_SI * Math.PI * R_SUN * R_SUN);
  var T_COVER = LAMBDA_M / LY_M;                         // yr: lambda / c, with c = 1 ly/yr
  var SKY_OVER_SUN = 4 / Math.pow(R_SUN / AU, 2);        // 4 pi / (pi (R/au)^2)
  var AGE = 13.8e9;
  var PX = 20, PY = 30, PS = 270, DR = 5;                // the patch of sky (px) and the radius of a disc
  var PER_COVER = PS * PS / (Math.PI * DR * DR);         // discs in the patch at t = t_cover
  var NMAX = 5000;
  var X0 = 380, X1 = 620, YT = 40, YB = 230, L0 = 3, L1 = 25;

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + f2(r) + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" width="' + f2(w) + '" height="' + f2(h) + '"/>';
  }
  function rnd(i, k) { var x = Math.sin(12.9898 * (i + 1) + 78.233 * k) * 43758.5453; return x - Math.floor(x); }
  var SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻" };
  // a number as "3.7 × 10⁻¹⁵" (two figures), or plain between 0.01 and 1000; vi puts a decimal comma
  function sci(x, vi) {
    var s;
    if (x >= 0.01 && x < 1000) s = Number(x.toPrecision(2)).toString();
    else {
      var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
      if (Number(m.toFixed(1)) >= 10) { m /= 10; e += 1; }
      s = m.toFixed(1) + " × 10" + String(e).split("").map(function (c) { return SUP[c]; }).join("");
    }
    return vi ? s.replace(".", ",") : s;
  }
  function cover(t) { return -Math.expm1(-t / T_COVER); }
  function X(l) { return X0 + (l - L0) / (L1 - L0) * (X1 - X0); }
  function Y(f) { return YB - f * (YB - YT); }
  var CURVE = null;
  function curve() {
    if (CURVE) return CURVE;
    var d = "";
    for (var k = 0; k <= 440; k++) {
      var l = L0 + k * (L1 - L0) / 440;
      d += (k ? "L" : "M") + f2(X(l)) + " " + f2(Y(cover(Math.pow(10, l))));
    }
    CURVE = '<path class="path" d="' + d + '"/>';
    return CURVE;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = Math.pow(10, v.lt), f = cover(t), sun = SKY_OVER_SUN * f;
      var mu = t / T_COVER * PER_COVER;
      return {
        t: t, f: f, lf: Math.log10(f), sun: sun, lsun: Math.log10(sun), t_cover: T_COVER,
        discs: mu > NMAX ? NMAX : Math.round(mu),
        t_en: sci(t, false), t_vi: sci(t, true), f_en: sci(f, false), f_vi: sci(f, true),
        sun_en: sci(sun, false), sun_vi: sci(sun, true),
        say: sun < 1e-6 ? "dark" : f < 0.5 ? "grey" : "bright",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect("bg", 0, 0, W, H)], i;
      // the patch of sky
      out.push(rect("fill-ink", PX, PY, PS, PS));
      if (m.t / T_COVER * PER_COVER > NMAX) out.push(rect("fill-soft", PX, PY, PS, PS));
      else for (i = 0; i < m.discs; i++) out.push(circ("fill-soft", PX + PS * rnd(i, 1), PY + PS * rnd(i, 2), DR));
      // cut the discs at the edge of the patch
      out.push(rect("bg", 0, 0, W, PY), rect("bg", 0, PY + PS, PX + PS + 20, H - PY - PS),
        rect("bg", 0, 0, PX, H), rect("bg", PX + PS, 0, X0 - 60 - PX - PS, H));
      out.push(tx("lab", PX + PS / 2, PY - 14, vi ? "một mảnh trời nhỏ, mỗi đĩa là một ngôi sao" :
        "a small patch of sky, each disc a star", "middle"));
      out.push(tx("num", PX + PS / 2, PY + PS + 18, (vi ? "tuổi " : "age ") + m[vi ? "t_vi" : "t_en"] +
        (vi ? " năm" : " yr")));
      // f against log10 t
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 10));
      [0, 0.5, 1].forEach(function (f) {
        out.push(ln("grid", X0, Y(f), X1, Y(f)), ln("tick", X0 - 4, Y(f), X0, Y(f)),
          tx("num", X0 - 7, Y(f) + 4, vi ? String(f).replace(".", ",") : String(f), "end"));
      });
      [5, 10, 15, 20, 25].forEach(function (l) {
        out.push(ln("tick", X(l), YB, X(l), YB + 4), tx("num", X(l), YB + 17, String(l)));
      });
      out.push(tx("num", (X0 + X1) / 2, YB + 36, "log<tspan baseline-shift=\"sub\" font-size=\"70%\">10</tspan> " +
        '<tspan class="it">t</tspan>' + (vi ? " (năm)" : " (yr)")));
      out.push(tx("it", X0 + 6, YT - 14, "f", "start"));
      out.push(ln("ref", X(Math.log10(AGE)), YB, X(Math.log10(AGE)), YT + 60),
        tx("num", X(Math.log10(AGE)), YT + 54, vi ? "ngày nay" : "today"));
      out.push(curve());
      out.push(ln("ref", X(v.lt), YB, X(v.lt), YT), circ("dot-a", X(v.lt), Y(m.f), 4));
      out.push(tx("num", X0 + 10, YB + 64, '<tspan class="it">f</tspan> = ' + m[vi ? "f_vi" : "f_en"], "start"));
      out.push(tx("num", X0 + 10, YB + 84, (vi ? "bầu trời / ánh nắng = " : "sky / sunlight = ") +
        m[vi ? "sun_vi" : "sun_en"], "start"));
      return out.join("");
    },
  };
})());
