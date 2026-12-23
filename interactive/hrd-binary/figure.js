/* A1, chapter 8, fig:hrd-velocity-curves. The binary of ex:hrd-sb-masses and ex:hrd-eclipse-radii, with the numbers
   of figs/A1/_a1_08.py (EX_P, EX_K1, EX_K2, EX_R1, EX_R2, EX_T1, EX_T2, overlap, eclipse_light, ex_shares): circular
   orbits, P = 5.00 d, the relative speed K1 + K2 = 189.0 km/s at i = 90 degrees, so a = 18.7 R_sun and
   m1 + m2 = 3.50 M_sun by eq:hrd-sb-mass with G and M_sun = 1.989e30 kg of the text. The radii 1.80 and 1.40 R_sun and
   the shares 0.80 and 0.20 of the light (L ~ R^2 T^4, 8600 K and 6900 K) stay those of ex:hrd-eclipse-radii.

   The reader sets the mass ratio q = m2/m1 and the inclination i. The sum of the masses, the period and so a stay
   fixed. Star 1 moves on a circle of radius a q/(1 + q) around the barycentre, star 2 on one of a/(1 + q). The
   velocity curves are v1 = K1 sin(2 pi t/P) and v2 = -K2 sin(2 pi t/P), with K1 = 189 sin i q/(1 + q) and
   K2 = 189 sin i/(1 + q) km/s; at t = 0 star 1 passes in front. At each passage, the disks stand b = a cos i apart on
   the sky. Near it the separation is sqrt((v dt)^2 + b^2), as the straight path of fig:hrd-light-curve, and the light
   falls with the area covered (overlap of _a1_08, no darkening of the limb). The deep dip comes when the small cool
   star 2 is in front. Contacts 1 and 4 come at the separation R1 + R2, 2 and 3 at R1 - R2: t14 = 2 sqrt((R1 + R2)^2
   - b^2)/v and t23 = 2 sqrt((R1 - R2)^2 - b^2)/v. The readout (m1 + m2) sin^3 i is what eq:hrd-sb-mass gives from the
   two swings alone. At the start, q = 0.75 and i = 90 degrees, the top panel is the top of the still, with the axis
   of v stretched to 170 km/s on both sides. The light below has its dips where the curves cross 0: the shallow one
   at 0, 5 and 10 d, star 1 in front, and the deep one at 2.5 and 7.5 d, star 2 in front. The still fig:hrd-light-curve
   has the same times on its axis from -30 to 90 h, with the shallow dip at 0 h and the deep one at 60 h. */
phbFigure("hrd-binary", (function () {
  var W = 640, H = 430;
  var P = 5.00, V = 189.0, G = 6.67430e-11, M_SUN = 1.989e30, R_SUN = 6.957e8;
  var R1 = 1.80, R2 = 1.40, T1 = 8600, T2 = 6900;
  var L1 = R1 * R1 * Math.pow(T1, 4), L2 = R2 * R2 * Math.pow(T2, 4), S1 = L1 / (L1 + L2), S2 = L2 / (L1 + L2);
  var VH = V * 3600 / (R_SUN / 1000);                      // the relative speed, R_sun per hour
  var A = V * 1000 * P * 86400 / (2 * Math.PI) / R_SUN;    // the distance of the stars, R_sun
  var MSUM = P * 86400 * Math.pow(V * 1000, 3) / (2 * Math.PI * G) / M_SUN;
  var HOT = "#a8b8f0", COOL = "#e8b896", BLUE = "#2850c8", RED = "#a1381b";

  // the area of the lens where two disks of radii r1 and r2, d apart, overlap (overlap of _a1_08)
  function overlap(r1, r2, d) {
    if (d >= r1 + r2) return 0;
    if (d <= Math.abs(r1 - r2)) return Math.PI * Math.pow(Math.min(r1, r2), 2);
    var a1 = Math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1));
    var a2 = Math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2));
    return r1 * r1 * (a1 - Math.sin(2 * a1) / 2) + r2 * r2 * (a2 - Math.sin(2 * a2) / 2);
  }
  // the light of the pair at the separation d on the sky, with star 2 in front (deep) or behind (shallow)
  function deep(d) { return 1 - S1 * overlap(R1, R2, d) / (Math.PI * R1 * R1); }
  function shallow(d) { return 1 - S2 * overlap(R2, R1, d) / (Math.PI * R2 * R2); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function poly(pts, style) { return '<polyline class="line" style="' + style + '" points="' + pts.join(" ") + '"/>'; }
  // three significant figures, with the decimal mark of the language
  function sig(x, vi) { var s = x.toPrecision(3); return vi ? s.replace(".", ",") : s; }
  // the number of the slider as set, with the decimal mark of the language
  function num(x, vi) { var s = String(Math.round(x * 100) / 100); return vi ? s.replace(".", ",") : s; }
  function fix(x, k, vi) { var s = x.toFixed(k); return vi ? s.replace(".", ",") : s; }

  // the frames (px): the sky, the two dips close up, the velocities, the light; t in days for the right column
  var SX = 70, SY = 112, BX = 200, SS = 3.6;
  var ZX0 = 44, ZX1 = 226, ZYT = 268, ZY0 = 380, ZA = -5, ZB = 5, LA = 0.45, LB = 1.05;
  var TX0 = 312, TX1 = 616, VYT = 24, VY0 = 184, VA = -170, VB = 170, LYT = 248, LY0 = 380;
  function TX(t) { return TX0 + (TX1 - TX0) * t / (2 * P); }
  function VY(v) { return VY0 - (VY0 - VYT) * (v - VA) / (VB - VA); }
  function LY(l) { return LY0 - (LY0 - LYT) * (l - LA) / (LB - LA); }
  function LYZ(l) { return ZY0 - (ZY0 - ZYT) * (l - LA) / (LB - LA); }
  function ZX(h) { return ZX0 + (ZX1 - ZX0) * (h - ZA) / (ZB - ZA); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.q, i = v.i * Math.PI / 180, s = Math.sin(i), ci = Math.cos(i);
      if (v.i === 90) ci = 0;
      var K1 = V * s * q / (1 + q), K2 = V * s / (1 + q);
      var ms = P * 86400 * Math.pow((K1 + K2) * 1000, 3) / (2 * Math.PI * G) / M_SUN;
      var b = A * ci, t14 = 0, t23 = 0;
      if (b < R1 + R2) t14 = 2 * Math.sqrt(Math.pow(R1 + R2, 2) - b * b) / VH;
      if (b < R1 - R2) t23 = 2 * Math.sqrt(Math.pow(R1 - R2, 2) - b * b) / VH;
      var dd = 1 - deep(b), ds = 1 - shallow(b), s3 = s * s * s;
      var say = b >= R1 + R2 ? "none" : b > R1 - R2 ? "partial" : "total";
      return {
        K1: K1, K2: K2, m1: MSUM / (1 + q), m2: MSUM * q / (1 + q), ms: ms, s3: s3, a: A, b: b, msum: MSUM,
        t14: t14, t23: t23, dd: dd, ds: ds, s1: S1,
        i_en: num(v.i, false), i_vi: num(v.i, true), q_en: fix(q, 2, false), q_vi: fix(q, 2, true),
        s3_en: sig(s3, false), s3_vi: sig(s3, true), ms_en: fix(ms, 2, false), ms_vi: fix(ms, 2, true),
        dd_en: sig(dd, false), dd_vi: sig(dd, true), ds_en: sig(ds, false), ds_vi: sig(ds, true),
        t14_en: fix(t14, 2, false), t14_vi: fix(t14, 2, true), say: say,
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, h, q = v.q, a1 = A * q / (1 + q), a2 = A / (1 + q), ci = m.b / A;
      var SUN = sub("☉");

      // left: the sky seen from the Earth, the two orbits and the stars at the deep dip, star 2 in front;
      // right: the same seen from the side, along the line through the barycentre where the orbit cuts the sky
      var si = Math.sin(v.i * Math.PI / 180), y1 = SY - a1 * ci * SS, y2 = SY + a2 * ci * SS;
      out.push(tx("lab", SX, 14, vi ? "nhìn từ Trái Đất" : "seen from the Earth"),
        tx("lab", BX, 14, vi ? "nhìn từ bên cạnh" : "seen from the side"),
        tx("num", BX, 28, vi ? "Trái Đất ở bên phải" : "the Earth to the right"),
        tx("num", (SX + BX) / 2, 210, vi ? "lúc che khuất sâu, sao 2 ở phía trước" : "at the deep dip, star 2 in front"));
      [a1, a2].forEach(function (r) {
        out.push('<ellipse class="muted" cx="' + f(SX) + '" cy="' + f(SY) + '" rx="' + f(r * SS) + '" ry="' +
          f(Math.max(r * ci * SS, 0.4)) + '"/>');
      });
      function star(x, y, r, c) {
        return '<circle cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r * SS) + '" fill="' + c + '" stroke="#1a1a1a" stroke-width="0.8"/>';
      }
      out.push(star(SX, y1, R1, HOT), star(SX, y2, R2, COOL));
      out.push(ln("axis", SX - 4, SY, SX + 4, SY), ln("axis", SX, SY - 4, SX, SY + 4));
      // the side view: the line of sight to the right, the plane of the orbit tilted, its normal at i from the line
      out.push(ln("ref", BX - 62, SY, BX + 62, SY), ln("vel", BX + 50, SY, BX + 62, SY),
        '<path class="head" style="fill:#1a1a1a" d="M' + f(BX + 66) + " " + f(SY) + "L" + f(BX + 58) + " " + f(SY - 3.5) +
        "L" + f(BX + 58) + " " + f(SY + 3.5) + 'Z"/>');
      out.push(ln("line", BX - a1 * si * SS, SY - a1 * ci * SS, BX + a2 * si * SS, SY + a2 * ci * SS, ' style="stroke-width:1"'));
      out.push(star(BX - a1 * si * SS, y1, R1, HOT), star(BX + a2 * si * SS, y2, R2, COOL));
      out.push(tx("num", BX - a1 * si * SS, y1 - R1 * SS - 4, "1"), tx("num", BX + a2 * si * SS, y2 + R2 * SS + 11, "2"));
      var nx = BX + 34 * ci, ny = SY - 34 * si;
      out.push(ln("vel", BX, SY, nx, ny, ' style="stroke-width:1"'));
      if (v.i >= 6) {
        var ar = 20, steps = [];
        for (k = 0; k <= 20; k++) {
          var ang = (v.i * Math.PI / 180) * k / 20;
          steps.push(f(BX + ar * Math.cos(ang)) + "," + f(SY - ar * Math.sin(ang)));
        }
        out.push('<polyline class="muted" points="' + steps.join(" ") + '"/>');
        var am = (v.i >= 30 ? v.i / 2 : v.i + 12) * Math.PI / 180;
        out.push(tx("lab", BX + 28 * Math.cos(am) + 2, SY - 28 * Math.sin(am) + 4, it("i"), "start"));
      }
      // a bar of 5 R_sun
      out.push(ln("axis", 14, 228, 14 + 5 * SS, 228), tx("num", 14 + 5 * SS + 4, 231.5, "5 " + it("R") + SUN, "start"));

      // the two dips close up, in hours from the middle
      out.push(ln("axis", ZX0, ZY0, ZX1, ZY0), ln("axis", ZX0, ZY0, ZX0, ZYT - 6));
      [-4, -2, 0, 2, 4].forEach(function (x) {
        out.push(ln("tick", ZX(x), ZY0, ZX(x), ZY0 + 4), tx("num", ZX(x), ZY0 + 15, x < 0 ? "−" + (-x) : String(x)));
      });
      [[0.5, "0.5"], [0.75, "0.75"], [1, "1"]].forEach(function (p) {
        out.push(ln("tick", ZX0 - 4, LYZ(p[0]), ZX0, LYZ(p[0])),
          tx("num", ZX0 - 7, LYZ(p[0]) + 3.5, vi ? p[1].replace(".", ",") : p[1], "end"));
      });
      out.push(tx("num", ZX1, ZY0 + 28, it("t") + " (h)", "end"));
      out.push(tx("lab", ZX0 - 30, ZYT - 12, vi ? "độ sáng, hai lần che khuất" : "light, the two dips", "start"));
      var pd = [], ps = [];
      for (k = 0; k <= 200; k++) {
        h = ZA + (ZB - ZA) * k / 200;
        var d = Math.sqrt(Math.pow(VH * h, 2) + m.b * m.b);
        pd.push(f(ZX(h)) + "," + f(LYZ(deep(d))));
        ps.push(f(ZX(h)) + "," + f(LYZ(shallow(d))));
      }
      out.push(poly(ps, "stroke:" + RED + ";stroke-width:1.5;stroke-dasharray:5 3"), poly(pd, "stroke-width:1.6"));

      // the velocities over two periods
      out.push(ln("axis", TX0, VYT, TX0, VY0), ln("axis", TX0, VY0, TX1, VY0), ln("muted", TX0, VY(0), TX1, VY(0)));
      [-100, 0, 100].forEach(function (x) {
        out.push(ln("tick", TX0 - 4, VY(x), TX0, VY(x)), tx("num", TX0 - 7, VY(x) + 3.5, x < 0 ? "−" + (-x) : String(x), "end"));
      });
      out.push(tx("lab", TX0 + 6, VYT + 4, it("v") + sub("r") + " (km/s)", "start"));
      // the moments the stars cross the line of sight, through both frames
      for (k = 1; k <= 4; k++) out.push(ln("ref", TX(k * P / 2), VYT, TX(k * P / 2), VY0), ln("ref", TX(k * P / 2), LYT, TX(k * P / 2), LY0));
      var p1 = [], p2 = [];
      for (k = 0; k <= 240; k++) {
        h = 2 * P * k / 240;
        p1.push(f(TX(h)) + "," + f(VY(m.K1 * Math.sin(2 * Math.PI * h / P))));
        p2.push(f(TX(h)) + "," + f(VY(-m.K2 * Math.sin(2 * Math.PI * h / P))));
      }
      out.push(poly(p1, "stroke:" + BLUE + ";stroke-width:1.8"), poly(p2, "stroke:" + RED + ";stroke-width:1.8;stroke-dasharray:5 3"));
      out.push(tx("lab", TX(6.25), VY(m.K1) - 6, vi ? "sao 1" : "star 1", "middle", ' style="fill:' + BLUE + '"'));
      out.push(tx("lab", TX(8.75), VY(m.K2) - 6, vi ? "sao 2" : "star 2", "middle", ' style="fill:' + RED + '"'));

      // the light over two periods, on the same time axis
      out.push(ln("axis", TX0, LYT - 6, TX0, LY0), ln("axis", TX0, LY0, TX1, LY0));
      [[0.5, "0.5"], [0.75, "0.75"], [1, "1"]].forEach(function (p) {
        out.push(ln("tick", TX0 - 4, LY(p[0]), TX0, LY(p[0])),
          tx("num", TX0 - 7, LY(p[0]) + 3.5, vi ? p[1].replace(".", ",") : p[1], "end"));
      });
      [0, 2, 4, 6, 8, 10].forEach(function (x) {
        out.push(ln("tick", TX(x), LY0, TX(x), LY0 + 4), tx("num", TX(x), LY0 + 15, String(x)));
        out.push(ln("tick", TX(x), VY0, TX(x), VY0 + 4), tx("num", TX(x), VY0 + 15, String(x)));
      });
      out.push(tx("num", TX1, LY0 + 28, it("t") + " (d)", "end"), tx("num", TX1, VY0 + 28, it("t") + " (d)", "end"));
      out.push(tx("lab", TX0 + 6, LYT - 2, vi ? "độ sáng" : "light", "start"));
      // the light: 1 between the dips; each dip sampled within the contacts 1 and 4 at the widest, in days
      var w = (R1 + R2) / VH / 24, pl = [f(TX(0)) + "," + f(LY(1))];
      for (k = 0; k <= 4; k++) {
        var tc = k * P / 2;
        for (var j = 0; j <= 60; j++) {
          h = tc - w + 2 * w * j / 60;
          if (h < 0 || h > 2 * P) continue;
          var dd = Math.sqrt(Math.pow(VH * 24 * (h - tc), 2) + m.b * m.b);
          pl.push(f(TX(h)) + "," + f(LY(k % 2 ? deep(dd) : shallow(dd))));
        }
      }
      pl.push(f(TX(2 * P)) + "," + f(LY(1)));
      out.push(poly(pl, "stroke-width:1.6"));
      return out.join("");
    },
  };
})());
