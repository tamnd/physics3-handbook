/* E3, chapter 6, fig:frs-lab-setup. The lab of Brewster's angle with a laptop screen, seen from the side and not
   to scale (lab:frs-brewster-screen). The reader raises and lowers the eye, turns the polarizer and sets the index
   of the glass. The eye stays at x = 40 cm from the point O along the table, at the height h above the glass, so
   that tan theta_1 = x / h (eq:frs-lab-model). The light of the white screen reflects at O with (eq:frs-s,
   eq:frs-p, air to glass, c1 = cos theta_1, c2 = cos theta_2, sin theta_1 = n sin theta_2)
     R_s = ((c1 - n c2) / (c1 + n c2))^2,   R_p = ((c2 - n c1) / (c2 + n c1))^2,
   and the polarizer, its axis at the angle phi from the vertical, passes
     B = (R_p cos^2 phi + R_s sin^2 phi) / 2
   of the light of the screen, taken as equal parts of s and p light. The reflection is darkest at theta_B = arctan n
   (eq:frs-brewster) with the axis vertical. The small pictures at the top show the polarizer as the eye sees it
   and the reflection as bright as B. At the start values, h = 26.75 cm (the mean of the simulated readings),
   phi = 0 and n = 1.52, theta_1 = 56.2 degrees and theta_B = 56.7 degrees. */
phbFigure("frs-brewster", (function () {
  var W = 400, H = 250, R = Math.PI / 180;
  var XCM = 40, S = 3.6;                                   // the distance x in cm, and px per cm
  var OX = 150, OY = 204, TABLE = 212;                     // the point O on the glass, and the top of the table
  var HX = 52, HY = 206, TILT = 15 * R, SLEN = 190;        // the hinge of the screen, its lean and its length
  var WORDS = {
    en: { pol: "polarizer", refl: "reflection", glass: "glass", cm: "cm" },
    vi: { pol: "kính phân cực", refl: "ảnh phản xạ", glass: "tấm kính", cm: "cm" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function poly(c, pts, extra) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function arc(cx, cy, r, a0, a1) {        // angles in degrees from the upward vertical, clockwise
    var p0 = [cx + r * Math.sin(a0 * R), cy - r * Math.cos(a0 * R)], p1 = [cx + r * Math.sin(a1 * R), cy - r * Math.cos(a1 * R)];
    return '<path class="muted" style="stroke:var(--ink, #1a1a1a)" d="M' + f(p0[0]) + "," + f(p0[1]) + " A" + f(r) + "," + f(r) +
      " 0 0 " + (a1 > a0 ? 1 : 0) + " " + f(p1[0]) + "," + f(p1[1]) + '"/>';
  }

  function refl(th, n) {
    var s1 = Math.sin(th * R), c1 = Math.cos(th * R), s2 = s1 / n, c2 = Math.sqrt(1 - s2 * s2);
    var rs = (c1 - n * c2) / (c1 + n * c2), rp = (c2 - n * c1) / (c2 + n * c1);
    return { Rs: rs * rs, Rp: rp * rp };
  }

  function scene(v, m, t, w) {
    var out = [], th = m.th1, ex = OX + S * XCM, ey = OY - S * v.h;
    var sn = Math.sin(th * R), cs = Math.cos(th * R);
    // the table, the black cloth and the glass
    out.push(rect("ground", 0, TABLE, W, 10), rect("fill-ink", 92, 209, 146, 3), rect("fill-grid", 100, OY, 130, 5));
    out.push(ln("axis", 100, OY, 230, OY));
    out.push(tx("lab", 228, OY - 5, w.glass, "end"));
    // the laptop: the base, and the white screen leaning back
    var u = [-Math.sin(TILT), -Math.cos(TILT)], nn = [Math.cos(TILT), -Math.sin(TILT)];
    var top = [HX + SLEN * u[0], HY + SLEN * u[1]];
    out.push(rect("fill-ink", 48, 206, 40, 6));
    out.push(poly("body", [[HX, HY], top, [top[0] - 5 * nn[0], top[1] - 5 * nn[1]], [HX - 5 * nn[0], HY - 5 * nn[1]]]));
    // where the ray from O, going back, meets the screen: O + s (-sin, -cos) = hinge + q u
    var a11 = -sn, a12 = -u[0], a21 = -cs, a22 = -u[1], b1 = HX - OX, b2 = HY - OY;
    var det = a11 * a22 - a12 * a21, s = (b1 * a22 - a12 * b2) / det;
    var hit = [OX - s * sn, OY - s * cs];
    // the eye, the polarizer across the ray before it, and the rays
    var dx = (ex - OX), dy = (ey - OY), dl = Math.sqrt(dx * dx + dy * dy), ux = dx / dl, uy = dy / dl;
    var px = ex - 18 * ux, py = ey - 18 * uy;
    var lit = Math.min(1, Math.sqrt(m.B / 0.08));
    out.push(ln("path", hit[0], hit[1], OX, OY));
    out.push(ln("path", OX, OY, px, py));
    out.push(ln("path", px, py, ex - 7 * ux, ey - 7 * uy, ' style="stroke-opacity:' + f(lit) + '"'));
    out.push(poly("fill-grid", [[px - 10 * uy - 1.5 * ux, py + 10 * ux - 1.5 * uy], [px + 10 * uy - 1.5 * ux, py - 10 * ux - 1.5 * uy],
      [px + 10 * uy + 1.5 * ux, py - 10 * ux + 1.5 * uy], [px - 10 * uy + 1.5 * ux, py + 10 * ux + 1.5 * uy]], ' style="stroke:var(--ink-2, #404040);stroke-width:.8"'));
    out.push('<ellipse class="body" cx="' + f(ex) + '" cy="' + f(ey) + '" rx="9" ry="5" transform="rotate(' +
      f(Math.atan2(uy, ux) / R) + " " + f(ex) + " " + f(ey) + ')"/>');
    out.push('<circle class="dot" cx="' + f(ex - 3 * ux) + '" cy="' + f(ey - 3 * uy) + '" r="2.6"/>');
    // the normal at O, the angle theta_1 and the line at Brewster's angle
    out.push(ln("ref", OX, OY, OX, OY - 70));
    out.push(ln("ref", OX, OY, OX + 120 * Math.sin(m.thB * R), OY - 120 * Math.cos(m.thB * R)));
    // the name of the line at theta_B: past its end, on the side away from the ray
    var sg = m.thB >= th ? 1 : -1, bx = Math.sin(m.thB * R), by = -Math.cos(m.thB * R);
    var cx0 = OX + 126 * bx + sg * 13 * Math.cos(m.thB * R), cy0 = OY + 126 * by + sg * 13 * Math.sin(m.thB * R);
    out.push(tx("lab", cx0 - 6, cy0 + 4, sym("θ", "B"), "start"));
    out.push(arc(OX, OY, 26, 0, th));
    out.push(tx("lab", OX + 38 * Math.sin(th / 2 * R) - 4, OY - 38 * Math.cos(th / 2 * R) + 4, sym("θ", "1"), "start"));
    out.push('<circle class="dot" cx="' + f(OX) + '" cy="' + f(OY) + '" r="2"/>');
    // O in the middle of the angle between the normal and the incoming ray
    out.push(tx("lab", OX - 24 * Math.sin(th / 2 * R) - 4, OY - 24 * Math.cos(th / 2 * R) + 4, it("O"), "start"));
    // h and x
    out.push(ln("muted", 232, OY, ex + 26, OY, ' style="stroke-dasharray:1.5 2"'));
    out.push(ln("muted", ex, ey + 6, ex, OY, ' style="stroke-dasharray:1.5 2"'));
    out.push(ln("muted", ex + 20, OY, ex + 20, ey), ln("muted", ex + 16, ey, ex + 24, ey));
    out.push(tx("lab", ex + 24, (OY + ey) / 2 + 4, it("h") + " = " + t.num(v.h, 2) + " " + w.cm, "start"));
    out.push(ln("muted", OX, TABLE + 12, OX, TABLE + 26), ln("muted", ex, TABLE + 12, ex, TABLE + 26));
    out.push(ln("muted", OX, TABLE + 20, ex, TABLE + 20));
    out.push(tx("lab", (OX + ex) / 2 - 22, TABLE + 34, it("x") + " = " + t.num(XCM, 0) + " " + w.cm, "start"));
    return out.join("");
  }

  // the polarizer as the eye sees it, and the reflection as bright as B
  function insets(v, m, t, w) {
    var out = [], cx = 122, cy = 30, r = 16, ph = v.phi * R;
    out.push('<circle class="fill-grid" cx="' + f(cx) + '" cy="' + f(cy) + '" r="' + f(r) + '"/>');
    out.push('<circle class="muted" cx="' + f(cx) + '" cy="' + f(cy) + '" r="' + f(r) + '"/>');
    out.push(ln("line", cx - 12 * Math.sin(ph), cy + 12 * Math.cos(ph), cx + 12 * Math.sin(ph), cy - 12 * Math.cos(ph)));
    out.push(tx("lab", cx, cy + r + 13, w.pol));
    var lit = Math.min(1, Math.sqrt(m.B / 0.08));
    out.push(rect("fill-ink", 186, 14, 50, 32), rect("bg", 186, 14, 50, 32, ' style="fill-opacity:' + f(lit) + '"'));
    out.push(rect("muted", 186, 14, 50, 32));
    out.push(tx("lab", 211, cy + r + 13, w.refl));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = Math.max(20, Math.min(40, v.h)), n = Math.max(1.3, Math.min(1.8, v.n)), ph = v.phi * R;
      var th1 = Math.atan(XCM / h) / R, thB = Math.atan(n) / R, r = refl(th1, n);
      var c2 = Math.cos(ph) * Math.cos(ph), B = (r.Rp * c2 + r.Rs * (1 - c2)) / 2;
      var say = c2 >= 0.9 ? (Math.abs(th1 - thB) <= 3 ? "dark" : "pdim") : c2 <= 0.1 ? "s" : "mix";
      return { th1: th1, thB: thB, Rs: r.Rs, Rp: r.Rp, B: B, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en;
      var vv = { h: Math.max(20, Math.min(40, v.h)), phi: v.phi, n: v.n };
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + scene(vv, m, t, w) +
        insets(vv, m, t, w);
    },
  };
})());
