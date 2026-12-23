/* A1, chapter 12, fig:bbg-stretch, moving: a photon stretched by the expansion, from last scattering to today.
   The light leaves the surface of last scattering at a = 1/1101 (z = 1100) and the reader moves the scale factor a
   up to 1 (log10 a from -3.042 to 0; a is held at 1/1101 or more). The wavelength grows in proportion to a:
   lambda = lambda_em (a / a_em), and 1 + z = 1 / a for the light that we see at a, so z = 1/a - 1. The radiation
   cools as T = T0 / a with T0 = 2.7255 K (fixsen2009): 3000.8 K at z = 1100. Two photons: 0, light of 500 nm (green)
   given out at last scattering, which ends at 550.5 um, in the far infrared; 1, the peak of the blackbody of the gas
   at 3001 K, lambda_max = b / T with Wien's b = 2.897771955e-3 m K (CODATA 2018), 0.966 um at last scattering and
   b / T0 = 1.063 mm today, in the microwave. The bands: visible 0.38 to 0.75 um, infrared 0.75 um to 1 mm,
   microwave above 1 mm.
   The picture: on top a wave of five crests over a ruler whose marks move apart with space; the drawing squeezes the
   stretch onto a log scale (the drawn wavelength grows 8 times while the true one grows 1101 times). Below, a log
   axis of wavelength from 0.1 um to 10 mm with the bands and the wavelength of the photon. */
phbFigure("bbg-stretch", (function () {
  var W = 640, H = 300;
  var T0 = 2.7255, B_WIEN = 2.897771955e-3, Z_LS = 1100, A_LS = 1 / (1 + Z_LS);
  var LA0 = Math.log10(A_LS);
  var WX = 40, WY = 80, AMP = 22, NCREST = 5;            // the wave (px)
  var AX0 = 40, AX1 = 600, AY = 240, D0 = -1, D1 = 4;     // the axis of log10 (wavelength in um)

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + f2(r) + '"/>'; }
  function rect(c, x, y, w, h, style) {
    return '<rect class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" width="' + f2(w) + '" height="' + f2(h) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  // the colour of visible light of wavelength w (um), a simple fit to the eye's colours
  function rgb(w) {
    var nm = 1000 * w, r = 0, g = 0, b = 0;
    if (nm < 440) { r = (440 - nm) / 60; b = 1; }
    else if (nm < 490) { g = (nm - 440) / 50; b = 1; }
    else if (nm < 510) { g = 1; b = (510 - nm) / 20; }
    else if (nm < 580) { r = (nm - 510) / 70; g = 1; }
    else if (nm < 645) { r = 1; g = (645 - nm) / 65; }
    else r = 1;
    var k = function (c) { return Math.round(205 * Math.min(1, Math.max(0, c))); };
    return "rgb(" + k(r) + "," + k(g) + "," + k(b) + ")";
  }
  function band(w) { return w < 0.38 ? "uv" : w <= 0.75 ? "vis" : w < 1000 ? "ir" : "mw"; }
  function length(w, vi) {                                // a wavelength in um as words: "0.500 um", "1.06 mm"
    var s = w < 1000 ? Number(w.toPrecision(3)) + " µm" : Number((w / 1000).toPrecision(3)) + " mm";
    return vi ? s.replace(".", ",") : s;
  }
  function AXX(w) { return AX0 + (Math.log10(w) - D0) / (D1 - D0) * (AX1 - AX0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.max(Math.pow(10, v.la), A_LS), p = v.photon >= 0.5 ? 1 : 0;
      var lam_em = p ? 1e6 * B_WIEN / (T0 * (1 + Z_LS)) : 0.5;           // um, at last scattering
      var lam = lam_em * a / A_LS, z = 1 / a - 1, T = T0 / a;
      var zr = z < 10 ? Number(z.toFixed(2)) : Math.round(z);
      return {
        a: a, z: z, lam: lam, T: T, lam_em: lam_em, band: band(lam),
        lam_en: length(lam, false), lam_vi: length(lam, true),
        z_en: String(zr), z_vi: String(zr).replace(".", ","),
        T_en: (T < 10 ? T.toFixed(2) : String(Math.round(T))) + " K",
        T_vi: (T < 10 ? T.toFixed(2).replace(".", ",") : String(Math.round(T))) + " K",
        say: band(lam),
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect("bg", 0, 0, W, H)], k;
      // the wave over the stretching ruler
      var s = (Math.log10(m.a) - LA0) / -LA0, L = 14 * Math.pow(8, s), d = "";
      for (k = 0; k <= 400; k++) {
        var x = NCREST * L * k / 400;
        d += (k ? "L" : "M") + f2(WX + x) + " " + f2(WY - AMP * Math.cos(2 * Math.PI * x / L));
      }
      var vis = m.band === "vis";
      out.push('<path class="' + (vis ? "line" : "path") + '" d="' + d + '"' +
        (vis ? ' style="stroke:' + rgb(m.lam) + ';stroke-width:2.5"' : "") + "/>");
      out.push(ln("axis", WX, WY + 40, WX + NCREST * L, WY + 40));
      for (k = 0; k <= NCREST; k++) {
        out.push(ln("tick", WX + k * L, WY + 34, WX + k * L, WY + 46), tx("num", WX + k * L, WY + 60, String(k)));
      }
      out.push(tx("lab", WX, 26, (vi ? "hệ số tỉ lệ " : "scale factor ") + '<tspan class="it">a</tspan> = ' +
        (vi ? m.a.toPrecision(3).replace(".", ",") : m.a.toPrecision(3)) + ", " + '<tspan class="it">z</tspan> = ' +
        m[vi ? "z_vi" : "z_en"] + ", " + '<tspan class="it">T</tspan> = ' + m[vi ? "T_vi" : "T_en"], "start"));
      out.push(tx("muted", W - 20, 160, vi ? "thước giãn theo không gian; độ giãn vẽ trên thang logarit" :
        "the ruler stretches with space; the stretch is drawn on a log scale", "end"));
      // the bands and the wavelength axis
      var bands = [[0.1, 0.38, "uv"], [0.38, 0.75, "vis"], [0.75, 1000, "ir"], [1000, 10000, "mw"]];
      var names = { uv: vi ? "tử ngoại" : "ultraviolet", vis: vi ? "nhìn thấy" : "visible",
        ir: vi ? "hồng ngoại" : "infrared", mw: vi ? "vi sóng" : "microwave" };
      bands.forEach(function (b, j) {
        var x0 = AXX(b[0]), x1 = AXX(b[1]);
        if (b[2] === "vis") {
          for (var q = 0; q < 12; q++) {
            var w = b[0] + (b[1] - b[0]) * (q + 0.5) / 12, xa = AXX(b[0] + (b[1] - b[0]) * q / 12);
            out.push(rect("fill-soft", xa, AY - 28, AXX(b[0] + (b[1] - b[0]) * (q + 1) / 12) - xa + 0.3, 20,
              "fill:" + rgb(w)));
          }
        } else out.push(rect(j % 2 ? "fill-grid" : "fill-soft", x0, AY - 28, x1 - x0, 20));
        out.push(b[2] === "uv" ? tx("num", x1 - 16, AY - 34, names.uv, "end")
          : tx("num", (x0 + x1) / 2, AY - 34, names[b[2]]));
      });
      out.push(ln("axis", AX0, AY, AX1 + 10, AY));
      [0.1, 1, 10, 100, 1000, 10000].forEach(function (w) {
        out.push(ln("tick", AXX(w), AY, AXX(w), AY + 4),
          tx("num", AXX(w), AY + 17, w < 1000 ? (vi ? String(w).replace(".", ",") : String(w)) + " µm" :
            String(w / 1000) + " mm"));
      });
      out.push(tx("num", (AX0 + AX1) / 2, AY + 40, vi ? "bước sóng (thang logarit)" : "wavelength (log scale)"));
      out.push(ln("ref", AXX(m.lam), AY - 56, AXX(m.lam), AY), circ("dot-a", AXX(m.lam), AY, 4.5));
      out.push(tx("lab", AXX(m.lam), AY - 60, m[vi ? "lam_vi" : "lam_en"]));
      return out.join("");
    },
  };
})());
