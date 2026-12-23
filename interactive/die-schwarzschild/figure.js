/* A1, chapter 9, fig:die-rs-mass. The Schwarzschild radius R_S = 2GM/c^2 against the mass, as the still program
   figs/A1/a1-09-rs-mass.py. The reader moves the mass on a log scale, M = 10^m M_sun, from the mass of the Earth
   (m = -5.52) to that of M87* (m = 9.81). The model gives R_S = 2 GM_sun 10^m / c^2 with GM_sun = 1.3271244e20
   m^3/s^2 (IAU 2015, prsa2016) and c = 299792458 m/s, and names the object whose mass is nearest on the log scale:
   the Earth (GM = 3.986004418e14 m^3/s^2, mean radius 6371 km), Jupiter (GM = 1.2668653e17 m^3/s^2 and equatorial
   radius 71 492 km, the nominal values of IAU 2015, prsa2016), the Sun (radius 695 700 km, prsa2016), a neutron star
   of 1.4 M_sun and 12 km (riley2019, miller2019: PSR J0030+0451, 1.34 to 1.44 M_sun and 12.7 to 13.0 km), and three
   black holes: Cygnus X-1 (21.2 M_sun, millerjones2021), Sgr A* (4.30e6 M_sun, gravity2022) and M87* (6.5e9 M_sun,
   eht2019). For a black hole the picture compares R_S with a length that is known: the radius of the Earth for
   Cygnus X-1, the orbit of Mercury (a = 0.387 au) for Sgr A* and the orbit of Neptune (a = 30.07 au) for M87*
   (standish1992), with 1 au = 149 597 870 700 m.
   At the top a log ruler of lengths from 1 mm to 10^14 m, with R_S of the chosen mass (accent) and the radius of the
   named object or its reference length (ink). Below on the left, to scale, the named object as a circle (for a
   black hole the reference length, dashed) and its own R_S as a dark disc; when R_S is less than half a pixel it
   is marked by a dot, with the ratio below. On the right a table of the seven objects with their masses, radii
   and R_S, the named one in the accent colour. The readout gives log10 of R_S in metres, since R_S runs from
   8.9 mm to 1.9e13 m; R_S in words is in the text. At the start value, 1 M_sun, R_S = 2.95 km against the radius of the Sun, 695 700 km. */
phbFigure("die-schwarzschild", (function () {
  var W = 640, H = 360;
  var GM_SUN = 1.3271244e20, C = 299792458, AU = 149597870700;
  var RX0 = 40, RX1 = 600, RY = 66, LG0 = -3, LG1 = 14;    // the ruler (px), its range in log10 of metres
  var CX = 150, CY = 222, RMAX = 80;                       // the picture to scale
  var SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹",
    "-": "⁻" };
  // name (en, vi), mass in M_sun, radius in m (0 for a black hole), and for a black hole a reference length
  var OBJ = [
    { en: "Earth", den: "the Earth", vi: "Trái Đất", m: 3.986004418e14 / GM_SUN, R: 6.371e6 },
    { en: "Jupiter", vi: "Sao Mộc", m: 1.2668653e17 / GM_SUN, R: 7.1492e7 },
    { en: "Sun", den: "the Sun", vi: "Mặt Trời", m: 1, R: 6.957e8 },
    { en: "neutron star", vi: "sao neutron", m: 1.4, R: 1.2e4 },
    { en: "Cygnus X-1", vi: "Cygnus X-1", m: 21.2, R: 0, ref: 6.371e6,
      ref_en: "the Earth", ref_vi: "Trái Đất" },
    { en: "Sgr A*", vi: "Sgr A*", m: 4.30e6, R: 0, ref: 0.387 * AU,
      ref_en: "the orbit of Mercury", ref_vi: "quỹ đạo Sao Thủy" },
    { en: "M87*", vi: "M87*", m: 6.5e9, R: 0, ref: 30.07 * AU,
      ref_en: "the orbit of Neptune", ref_vi: "quỹ đạo Sao Hải Vương" }];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function mark(s, vi) { return vi ? s.replace(".", ",") : s; }
  function grp(x) {
    var s = String(Math.round(x));
    return Math.abs(x) >= 1e4 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, " ") : s;
  }
  function sig(x, vi) {
    if (x >= 1000) return grp(Number(x.toPrecision(3)));
    return mark(String(Number(x.toPrecision(3))), vi);
  }
  function sci(x, vi) {
    var e = Math.floor(Math.log10(x) + 1e-12), a = (x / Math.pow(10, e)).toFixed(2);
    if (a === "10.00") { a = "1.00"; e += 1; }
    return mark(a, vi) + " × 10" + String(e).split("").map(function (c) { return SUP[c]; }).join("");
  }
  // a length in words: mm, m, km, or au from 0.01 au
  function len(x, vi) {
    if (x < 1) return sig(x * 1e3, vi) + " mm";
    if (x < 1e3) return sig(x, vi) + " m";
    if (x < 0.01 * AU) return sig(x / 1e3, vi) + " km";
    return sig(x / AU, vi) + " au";
  }
  function mass(x, vi) { return (x < 0.01 || x >= 1e4 ? sci(x, vi) : sig(x, vi)) + " M☉"; }
  function ratio(x, vi) { return x >= 1e4 ? sci(x, vi) : sig(x, vi); }
  function rs(m) { return 2 * GM_SUN * m / (C * C); }
  function near(lgM) {
    var b = 0;
    for (var i = 1; i < OBJ.length; i++) {
      if (Math.abs(lgM - Math.log10(OBJ[i].m)) < Math.abs(lgM - Math.log10(OBJ[b].m))) b = i;
    }
    return b;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var M = Math.pow(10, v.lgM), R_S = rs(M), k = near(v.lgM), o = OBJ[k], ro = rs(o.m);
      var bh = o.R === 0, size = bh ? o.ref : o.R, q = bh ? ro / o.ref : o.R / ro;
      return {
        M: M, RS: R_S, lgRS: Math.log10(R_S), k: k, Mo: o.m, RSo: ro, Ro: o.R, ref: bh ? o.ref : 0, q: q,
        name_en: o.den || o.en, name_vi: o.vi,
        M_en: mass(M, false), M_vi: mass(M, true), Mo_en: mass(o.m, false), Mo_vi: mass(o.m, true),
        RS_en: len(R_S, false), RS_vi: len(R_S, true), RSo_en: len(ro, false), RSo_vi: len(ro, true),
        R_en: len(size, false), R_vi: len(size, true), q_en: ratio(q, false), q_vi: ratio(q, true),
        ref_en: bh ? o.ref_en : "", ref_vi: bh ? o.ref_vi : "",
        say: bh ? "bh" : k === 3 ? "ns" : "far",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var o = OBJ[m.k], i;
      function X(lg) { return RX0 + (lg - LG0) / (LG1 - LG0) * (RX1 - RX0); }

      // the ruler of lengths
      out.push(tx("lab", RX0, 18, (vi ? "Khối lượng " : "Mass ") + it("M") + " = " + (vi ? m.M_vi : m.M_en) +
        ": " +
        it("R") + sub("S") + " = 2" + it("GM") + "/" + it("c") + "² = " + (vi ? m.RS_vi : m.RS_en), "start"));
      out.push(ln("axis", RX0, RY, RX1, RY));
      for (i = LG0; i <= LG1; i++) out.push(ln("tick", X(i), RY, X(i), RY + (i % 3 === 0 ? 6 : 3)));
      [[-3, "1 mm"], [0, "1 m"], [3, "1 km"], [6, "1000 km"], [9, "10⁹ m"], [12, "10¹² m"]].forEach(function (q) {
        out.push(tx("num", X(q[0]), RY + 18, q[1]));
      });
      var xs = X(m.lgRS);
      out.push('<polygon class="dot-a" points="' + f(xs) + "," + f(RY - 1) + " " + f(xs - 5) + "," + f(RY - 10) + " " +
        f(xs + 5) + "," + f(RY - 10) + '"/>');
      out.push(tx("lab a", xs, RY - 14, it("R") + sub("S")));
      var size = o.R > 0 ? o.R : o.ref, xo = X(Math.log10(size));
      out.push(circ("dot", xo, RY, 3.5));
      var what = o.R > 0 ? (vi ? o.vi : m.k === 1 ? o.en : "the " + o.en) : (vi ? o.ref_vi : o.ref_en);
      var lo = (vi ? "bán kính " : "radius of ") + what;
      out.push(tx("lab", Math.min(Math.max(xo, RX0 + 70), RX1 - 70), RY + 36, lo));

      // the picture to scale: the object (or the orbit) and its own R_S
      var big = Math.max(size, m.RSo), sc = RMAX / big, rS = m.RSo * sc, rO = size * sc;
      out.push(tx("lab", CX, 126, (vi ? "theo tỉ lệ: " : "to scale: ") + (vi ? o.vi : o.en) + ", " +
        (vi ? m.Mo_vi : m.Mo_en)));
      if (o.R > 0) {
        out.push(circ("fill-grid", CX, CY, rO), circ("muted", CX, CY, rO));
      }
      if (rS >= 0.5) out.push(circ("fill-ink", CX, CY, rS));
      else out.push(circ("dot-a", CX, CY, 1.5));
      if (o.R === 0) {
        out.push('<circle class="ref" cx="' + f(CX) + '" cy="' + f(CY) + '" r="' + f(rO) + '"' +
          (rO < rS ? ' style="stroke:#fff"' : "") + "/>");
      }
      var note = o.R > 0 ?
        (vi ? "bán kính = " + m.q_vi + " × " : "radius = " + m.q_en + " × ") + it("R") + sub("S") :
        it("R") + sub("S") + " = " + (vi ? m.q_vi : m.q_en) + " × " + lo + (vi ? " (nét đứt)" : " (dashed)");
      out.push(tx("num", CX, CY + RMAX + 30, note));
      out.push(tx("num", CX, CY + RMAX + 44, (vi ? "đĩa đen: " : "black disc: ") + it("R") + sub("S") + " = " +
        (vi ? m.RSo_vi : m.RSo_en) + (rS < 0.5 ? (vi ? " (quá nhỏ để vẽ)" : " (too small to draw)") : "")));

      // the table of the seven objects
      var TX = [318, 470, 548, 630], TY = 128;
      out.push(tx("num", TX[0], TY, vi ? "vật" : "object", "start"), tx("num", TX[1], TY, it("M") + " (M☉)", "end"),
        tx("num", TX[2], TY, vi ? "bán kính" : "radius", "end"), tx("num", TX[3], TY, it("R") + sub("S"), "end"));
      out.push(ln("grid", TX[0], TY + 6, TX[3], TY + 6));
      for (i = 0; i < OBJ.length; i++) {
        var q = OBJ[i], y = TY + 24 + 21 * i, c = i === m.k ? "lab a" : "lab";
        out.push(tx(c, TX[0], y, vi ? q.vi : q.en, "start"),
          tx(c, TX[1], y, q.m < 0.01 || q.m >= 1e4 ? sci(q.m, vi) : sig(q.m, vi), "end"),
          tx(c, TX[2], y, q.R > 0 ? len(q.R, vi) : (vi ? "lỗ đen" : "black hole"), "end"),
          tx(c, TX[3], y, len(rs(q.m), vi), "end"));
      }
      return out.join("");
    },
  };
})());
