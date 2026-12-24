/* B1, chapter 10, fig:col-drop-ray. A ray of sunlight travels to the right at the height b R above the centre of a
   round drop of radius R and index n. It enters at theta_i = asin b, bends to theta_r = asin(b/n), is reflected
   once at the back and leaves after turning through D = 180° + 2 theta_i - 4 theta_r (eq:col-deviation), heading
   down at 180° - D from the line back toward the Sun. The points where it meets the surface lie at the polar angles
   pi - theta_i - j (pi - 2 theta_r), j = 0, 1, 2, as _b1_10.drop_path. The rainbow angle of the index n is 180° - D
   at cos theta_i = sqrt((n^2 - 1)/3) (eq:col-bow). n comes from the wavelength by the formula of Daimon and Masumura
   for water at 20 °C (_b1_10.n_water). Left: the drop and the ray. Right: 180° - D against b for this n. */
phbFigure("col-drop-rays", (function () {
  var W = 480, H = 280, CX = 234, CY = 100, R = 70, GX0 = 334, GX1 = 462, GY0 = 30, GY1 = 226, AMAX = 45;
  var WC = [0, 5.684027565e-1, 5.101829712e-3, 1.726177391e-1, 1.821153936e-2, 2.086189578e-2, 2.620722293e-2,
    1.130748688e-1, 1.069792721e1];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function nWater(lam) {
    var x2 = (lam / 1000) * (lam / 1000), s = 1 + WC[0], k;
    for (k = 1; k < WC.length; k += 2) s += WC[k] * x2 / (x2 - WC[k + 1]);
    return Math.sqrt(s);
  }
  function angle(b, n) {               // 180° - D in degrees
    var ti = Math.asin(b), tr = Math.asin(b / n);
    return 180 - (Math.PI + 2 * ti - 4 * tr) * 180 / Math.PI;
  }
  function bowAngle(n) {
    var ti = Math.acos(Math.sqrt((n * n - 1) / 3)), tr = Math.asin(Math.sin(ti) / n);
    return 180 - (Math.PI + 2 * ti - 4 * tr) * 180 / Math.PI;
  }
  function GX(b) { return GX0 + (GX1 - GX0) * b; }
  function GY(a) { return GY1 - (GY1 - GY0) * a / AMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = nWater(v.lam), a = angle(v.b, n), bw = bowAngle(n);
      return { n: n, a: a, bw: bw, say: bw - a < 0.3 ? "near" : "below" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var ti = Math.asin(v.b), tr = Math.asin(v.b / m.n), pts = [], d = (180 - m.a) * Math.PI / 180;
      for (k = 0; k < 3; k++) {
        var p = Math.PI - ti - k * (Math.PI - 2 * tr);
        pts.push([CX + R * Math.cos(p), CY - R * Math.sin(p)]);
      }
      var ex = pts[2][0], ey = pts[2][1], ux = Math.cos(d), uy = Math.sin(d);
      // the drop, its axis, and the line back toward the Sun from the point where the ray leaves
      out.push('<circle class="soft" cx="' + CX + '" cy="' + CY + '" r="' + R + '"/>');
      out.push(ln("ref", CX - R - 10, CY, CX + R + 10, CY));
      out.push(ln("ref", ex, ey, ex - 52, ey));
      // the ray: in, across, reflected, across, out
      out.push('<polyline class="path" points="' + f(14) + "," + f(pts[0][1]) + " " +
        pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + " " + f(ex + 84 * ux) + "," +
        f(ey + 84 * uy) + '"/>');
      out.push(tx("lab", 16, pts[0][1] - 7, vi ? "ánh sáng Mặt Trời" : "sunlight", "start"));
      // a small angle: under the ray near the axis, above the line at the edge of the drop
      var ly = m.a >= 15 ? ey + 4 : v.b < 0.5 ? ey + 84 * uy + 18 : ey - 6;
      out.push(tx("lab", ex - 56, ly, vi ? "hướng về Mặt Trời" : "back toward the Sun",
        "end"));
      if (m.a >= 8) {                  // the angle 180° - D at the point where the ray leaves
        var ra = 30, a2 = (180 + m.a) * Math.PI / 180, am = (180 + m.a / 2) * Math.PI / 180;
        out.push('<path class="muted" d="M ' + f(ex - ra) + " " + f(ey) + " A " + ra + " " + ra + " 0 0 0 " +
          f(ex + ra * Math.cos(a2)) + " " + f(ey - ra * Math.sin(a2)) + '"/>');
        if (m.a >= 25) out.push(tx("num", ex + 46 * Math.cos(am), ey - 46 * Math.sin(am) + 4, t.num(m.a, 1) + "°"));
      }
      // the graph of 180° - D against b
      for (k = 0; k <= 40; k += 10) {
        out.push(ln("grid", GX0, GY(k), GX1, GY(k)), tx("num", GX0 - 5, GY(k) + 4, String(k), "end"));
      }
      for (k = 0; k <= 2; k++) {
        out.push(ln("tick", GX(k / 2), GY1, GX(k / 2), GY1 + 4), tx("num", GX(k / 2), GY1 + 16, t.num(k / 2, 1)));
      }
      out.push(ln("axis", GX0, GY1, GX1, GY1), ln("axis", GX0, GY1, GX0, GY0));
      out.push(tx("num", GX1, GY1 + 32, it("b"), "end"));
      out.push(tx("num", GX0 - 22, GY0 - 12, "180° − " + it("D") + " (°)", "start"));
      var cv = [];
      for (k = 0; k <= 200; k++) cv.push(f(GX(k / 200)) + "," + f(GY(angle(Math.max(k / 200, 1e-6), m.n))));
      out.push('<polyline class="line" points="' + cv.join(" ") + '"/>');
      out.push(ln("ref", GX0, GY(m.bw), GX1, GY(m.bw)));
      out.push('<circle class="dot-a" cx="' + f(GX(v.b)) + '" cy="' + f(GY(m.a)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
