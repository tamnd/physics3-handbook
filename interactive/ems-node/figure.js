/* A1, chapter 2, fig:ems-nodes. The tilted orbit of the Moon and the eclipse seasons, as figs/A1/a1-02-nodes.py,
   and under it the shadow at a syzygy, to scale. Panel (a) is the still: the orbit of the Earth seen at a slant from
   azimuth -68 and elevation 24 degrees (the camera of figlib), the Earth at four places a quarter of a year apart, and
   around each the orbit of the Moon tilted by 15 degrees, three times the true 5.145, solid north of the ecliptic and
   dashed south of it, not to scale. The accent is the syzygy of the sliders: the Moon at the angle u from the
   ascending node of the drawn orbit, and the Earth at the place where that Moon is a new Moon (toward the Sun) or a
   full Moon (away from it). The reader sets the latitude beta of the Moon at the syzygy, new or full Moon, and the
   distances of the Moon and the Sun. The model gives u from tan(beta) = tan(i) sin(u) with i = 5.145 degrees. For a
   full Moon it gives the angular radii of the umbra and the penumbra of the Earth at the distance of the Moon,
   eq:ems-shadow-radii divided by x = the distance of the Moon (pi_M + pi_sun -+ s_sun), enlarged by the rule of
   Danjon of the NASA tables as figs/A1/a1-02-lunar-eclipse-2025.py: 1.01 pi_M + pi_sun -+ s_sun, the parallaxes with
   the equatorial radius. With |beta| the distance of the centre of the Moon from the centre of the shadow, the
   eclipse is total (|beta| + s_M < s_u), partial, in the penumbra only, or none, as in ex:ems-lunar-2025; |beta|,
   s_u and s_M go to the words with three decimals, as the text gives them. For a new Moon it puts the Sun on the ecliptic and the Moon at the latitude beta, and takes the
   axis of the shadow of the Moon from the Sun through the Moon. On the plane through the centre of the Earth at
   right angles to the axis, x behind the Moon and y from the axis, eq:ems-shadow-radii gives the umbra and the
   penumbra, and eq:ems-umbra-length the length of the umbra. The penumbra touches the Earth when y < R_E + r_p; the
   eclipse is central when y < R_E, and then total when the umbra reaches the ground nearest the Moon and annular
   when it ends before it. The limits of beta are the text's 0.955, 1.49 and 1.47 degrees at the mean distances.
   Panel (b) is drawn in degrees seen from the centre of the Earth: the full Moon against the shadow, seen from the
   Earth with east to the left, or the shadow of the new Moon on the plane of the Earth, seen from the Sun with east
   to the right, lengths divided by the distance of the Moon. The dashed line is the orbit of the Moon about the
   syzygy. At the start values, a full Moon at the node (beta = 0), the accent lies on the eclipse season on the right
   of the still, and panel (a) is the still picture. */
phbFigure("ems-node", (function () {
  var W = 600, H = 436, D = Math.PI / 180;
  // the sizes in km, as figs/A1/_a1_02.py: the mean and the equatorial radius of the Earth, the Moon, the Sun, the au
  var R_E = 6371.0088, R_EQ = 6378.137, R_M = 1737.4, R_SUN = 695700, AU = 149597870.7, INC = 5.145;
  // panel (a), as the still: the tilt as drawn, the orbits of the Earth and the Moon, the discs, in units of the still
  var TILT = 15 * D, A = 3.6, a = 1.0, RE_D = 0.16, RM_D = 0.085, RS_D = 0.3, RIM = A + 1.45 * a;
  var S = 50, CXA = 270, CYA = 121;                    // px for one unit, and the place of the Sun on the page
  // the camera of figlib (space.py) at azimuth -68 and elevation 24 degrees, orthographic, z up
  var EYE = [Math.cos(24 * D) * Math.cos(-68 * D), Math.cos(24 * D) * Math.sin(-68 * D), Math.sin(24 * D)];
  var RT = [-EYE[1], EYE[0], 0], nr = Math.hypot(RT[0], RT[1]);
  RT = [RT[0] / nr, RT[1] / nr, 0];
  var UP = [EYE[1] * RT[2] - EYE[2] * RT[1], EYE[2] * RT[0] - EYE[0] * RT[2], EYE[0] * RT[1] - EYE[1] * RT[0]];
  // (heliocentric angle of the Earth, the words, their side), as PLACES of the still
  var PLACES = [[0, "season", "below"], [180, "season", "below"], [-90, "above", "below"], [90, "below", "above"]];
  // panel (b): the window, the centre of the shadow or of the Earth, and px for one degree
  var XL = 46, XR = 410, YT = 264, YB = 430, XC = 228, YC = 347, K = 38;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, pts, closed, extra) {
    return "<" + (closed ? "polygon" : "polyline") + ' class="' + c + '" points="' + pts.map(function (p) {
      return f(p[0]) + "," + f(p[1]);
    }).join(" ") + '"' + (extra || "") + "/>";
  }
  function P(p) {
    return [CXA + S * (p[0] * RT[0] + p[1] * RT[1] + p[2] * RT[2]), CYA - S * (p[0] * UP[0] + p[1] * UP[1] + p[2] * UP[2])];
  }
  function earthAt(th) { return [A * Math.cos(th * D), A * Math.sin(th * D), 0]; }
  // the Moon on its drawn orbit about the Earth at e, at the angle u (radians) from the ascending node
  function moonAt(e, u) {
    return [e[0] + a * Math.cos(u), e[1] + a * Math.sin(u) * Math.cos(TILT), e[2] + a * Math.sin(u) * Math.sin(TILT)];
  }
  function newMoonU(e) { var n = Math.hypot(e[0], e[1]); return Math.atan2(-e[1] / n, -e[0] / n); }
  function clamp(x) { return Math.max(-1, Math.min(1, x)); }

  // the shadow of the Moon at a new Moon with the latitude beta (degrees), the Moon dM and the Sun dS (km) from the
  // centre of the Earth: x behind the Moon and y from the axis for the centre of the Earth (y signed, north
  // positive), the radii of eq:ems-shadow-radii there and the length of eq:ems-umbra-length
  function solar(beta, dM, dS) {
    var m = [dM * Math.cos(beta * D), dM * Math.sin(beta * D)];
    var v = [m[0] - dS, m[1]], dSM = Math.hypot(v[0], v[1]), ax = [v[0] / dSM, v[1] / dSM];
    var x = -(m[0] * ax[0] + m[1] * ax[1]), foot = [m[0] + x * ax[0], m[1] + x * ax[1]];
    var y = Math.hypot(foot[0], foot[1]);
    return { x: x, y: y, ys: foot[1] < 0 ? -y : y, dSM: dSM, L: dSM * R_M / (R_SUN - R_M),
      ru: R_M - x * (R_SUN - R_M) / dSM, rp: R_M + x * (R_SUN + R_M) / dSM };
  }
  // the latitude of the Moon (degrees) at the angle w (radians) from the node, and its longitude from the node
  function latAt(w) { return Math.asin(Math.sin(INC * D) * Math.sin(w)) / D; }
  function lonAt(w) { return Math.atan2(Math.cos(INC * D) * Math.sin(w), Math.cos(w)) / D; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, ab = Math.abs(b), full = v.syz >= 0.5, dM = v.dM, dS = v.dS * AU;
      var piM = Math.asin(R_EQ / dM) / D, piS = Math.asin(R_EQ / dS) / D;
      var sS = Math.asin(R_SUN / dS) / D, sM = Math.asin(R_M / dM) / D;
      var su = 1.01 * piM + piS - sS, sp = 1.01 * piM + piS + sS;
      // the limit for an eclipse of the Sun: the latitude where the penumbra of the Moon touches the Earth
      var lo = 0, hi = 6;
      for (var i = 0; i < 60; i++) {
        var mid = (lo + hi) / 2, g = solar(mid, dM, dS);
        if (g.y < R_E + g.rp) lo = mid; else hi = mid;
      }
      var m = { beta: b, ab: ab, u: Math.asin(clamp(Math.tan(b * D) / Math.tan(INC * D))) / D, sM: sM, su: su, sp: sp,
        limU: su + sM, limP: sp + sM, limS: (lo + hi) / 2, side_en: b >= 0 ? "above" : "below",
        side_vi: b >= 0 ? "phía trên" : "phía dưới" };
      if (full) {
        [["ab", ab], ["su", su], ["sM", sM]].forEach(function (q) {
          var w = q[1].toFixed(3);
          m[q[0] + "_en"] = w;
          m[q[0] + "_vi"] = w.replace(".", ",");
        });
        m.say = ab + sM <= su ? "moon-total" : ab < su + sM ? "moon-partial" : ab < sp + sM ? "moon-pen" : "moon-none";
      } else {
        var s = solar(b, dM, dS);
        m.yR = s.y / R_E;
        m.L = s.L;
        m.Lr = Math.round(s.L / 100) * 100;
        if (s.y < R_E) {
          var xg = s.x - Math.sqrt(R_E * R_E - s.y * s.y), rg = R_M - xg * (R_SUN - R_M) / s.dSM;
          m.ru = rg;
          if (rg > 0) { m.wkm = Math.round(2 * rg); m.say = "sun-total"; }
          else { m.gap = Math.round((xg - s.L) / 100) * 100; m.say = "sun-annular"; }
        } else if (s.y < R_E + Math.abs(s.ru)) {
          m.say = s.ru > 0 ? "sun-edge-total" : "sun-edge-annular";
        } else m.say = s.y < R_E + s.rp ? "sun-partial" : "sun-none";
      }
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", full = v.syz >= 0.5, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' +
        H + '"/>'], k, j;
      var words = vi ? { season: "mùa thực", above: "trăng non phía trên Mặt Trời", below: "trăng non phía dưới Mặt Trời",
        nodes: "đường nút", earth: "Trái Đất", sun: "Mặt Trời", nts: "không theo tỉ lệ" }
        : { season: "eclipse season", above: "new Moon above the Sun", below: "new Moon below the Sun",
          nodes: "line of the nodes", earth: "Earth", sun: "Sun", nts: "not to scale" };
      function orbit(e, cn, cs, extra) {
        var n = [], s = [];
        for (k = 0; k <= 240; k++) {
          var u = 2 * Math.PI * k / 240;
          if (k <= 120) n.push(P(moonAt(e, u)));
          if (k >= 120) s.push(P(moonAt(e, u)));
        }
        out.push(poly(cs, s, false, extra ? extra + ' stroke-dasharray="4 3"' : ""), poly(cn, n, false, extra));
      }

      // (a) the still: the plane of the orbit of the Earth, the orbit and the arrow of the motion
      var pts = [];
      for (k = 0; k < 240; k++) pts.push(P([RIM * Math.cos(k * 1.5 * D), RIM * Math.sin(k * 1.5 * D), 0]));
      out.push(poly("fill-grid", pts, true));
      pts = [];
      for (k = 0; k < 240; k++) pts.push(P([A * Math.cos(k * 1.5 * D), A * Math.sin(k * 1.5 * D), 0]));
      out.push(poly("muted", pts, true));
      pts = [];
      for (k = 0; k <= 20; k++) pts.push(P([A * Math.cos((-72 + 1.5 * k) * D), A * Math.sin((-72 + 1.5 * k) * D), 0]));
      out.push(poly("muted", pts, false));
      var q1 = pts[19], q2 = pts[20], hl = Math.hypot(q2[0] - q1[0], q2[1] - q1[1]), ux = (q2[0] - q1[0]) / hl,
        uy = (q2[1] - q1[1]) / hl;
      out.push(poly("fill-ink", [q2, [q2[0] - 7 * ux - 2.6 * uy, q2[1] - 7 * uy + 2.6 * ux],
        [q2[0] - 7 * ux + 2.6 * uy, q2[1] - 7 * uy - 2.6 * ux]], true));
      var labels = [];
      PLACES.forEach(function (pl) {
        var e = earthAt(pl[0]), n = Math.hypot(e[0], e[1]), s = [-e[0] / n, -e[1] / n, 0];
        var p0 = P(e), p1 = P([e[0] + (A - 0.1) * s[0], e[1] + (A - 0.1) * s[1], 0]);
        var na = P([e[0] - 1.3 * a, e[1], 0]), nb = P([e[0] + 1.3 * a, e[1], 0]);
        out.push(ln("muted", p0[0], p0[1], p1[0], p1[1]), ln("axis", na[0], na[1], nb[0], nb[1]));
        orbit(e, "line", "alt");
        [0, Math.PI].forEach(function (u) { var q = P(moonAt(e, u)); out.push(circ("dot", q[0], q[1], 2)); });
        var un = newMoonU(e), nw = moonAt(e, un), fu = moonAt(e, un + Math.PI);
        if (pl[0] === 90 || pl[0] === -90) {
          [nw, fu].forEach(function (q) {
            var a1 = P(q), a2 = P([q[0], q[1], 0]);
            out.push(ln("ref", a1[0], a1[1], a2[0], a2[1]));
          });
        }
        out.push(circ("body", p0[0], p0[1], RE_D * S));
        var pn = P(nw), pf = P(fu);
        out.push(circ("fill-grid", pn[0], pn[1], RM_D * S), circ("line", pn[0], pn[1], RM_D * S, ' style="stroke-width:1"'));
        out.push(circ("body", pf[0], pf[1], RM_D * S, ' style="stroke-width:1"'));
        labels.push(pl[2] === "below" ? tx("lab", p0[0], p0[1] + 0.72 * S + 11, words[pl[1]])
          : tx("lab", p0[0], p0[1] - 0.72 * S - 4, words[pl[1]]));
      });
      // the Sun with its rays, and the words of the still
      for (k = 0; k < 12; k++) {
        var ca = Math.cos(k * 30 * D), sa = Math.sin(k * 30 * D), r0 = RS_D * S + 3, r1 = r0 + 0.12 * S;
        out.push(ln("path", CXA + r0 * ca, CYA - r0 * sa, CXA + r1 * ca, CYA - r1 * sa, ' style="stroke-width:1.2"'));
      }
      out.push(circ("sun", CXA, CYA, RS_D * S, ' style="fill-opacity:.85"'));
      labels.push(tx("lab", CXA, CYA + (RS_D + 0.16) * S + 11, words.sun));
      var pn0 = P([earthAt(0)[0] + 1.3 * a, 0, 0]);
      labels.push(tx("lab", pn0[0] + 5, pn0[1] + 4, words.nodes, "start"));
      var pe = P(earthAt(180));
      out.push(ln("axis", pe[0] - 0.09 * S, pe[1] - 0.13 * S, pe[0] - 0.42 * S, pe[1] - 0.78 * S));
      labels.push(tx("lab", pe[0] - 0.42 * S, pe[1] - 0.78 * S - 4, words.earth));
      labels.push(tx("num", CXA + 3.2 * S, CYA + 1.9 * S + 4, words.nts, "start"));
      out.push(labels.join(""));

      // the syzygy of the sliders, in the accent: the Moon at u on the drawn orbit, and the Earth where it is new or full
      var u = m.u * D, dir = [Math.cos(u), Math.sin(u) * Math.cos(TILT)], dn = Math.hypot(dir[0], dir[1]);
      var es = [(full ? A : -A) * dir[0] / dn, (full ? A : -A) * dir[1] / dn, 0], pes = P(es);
      var ns = Math.hypot(es[0], es[1]), ps1 = P([es[0] * (1 - (A - 0.1) / ns), es[1] * (1 - (A - 0.1) / ns), 0]);
      var la = P([es[0] - 1.3 * a, es[1], 0]), lb = P([es[0] + 1.3 * a, es[1], 0]);
      out.push(ln("muted", pes[0], pes[1], ps1[0], ps1[1]), ln("axis", la[0], la[1], lb[0], lb[1]));
      orbit(es, "path", "path", ' style="stroke-width:1.4"');
      var mo = moonAt(es, u), pm = P(mo), pm0 = P([mo[0], mo[1], 0]);
      if (Math.abs(mo[2]) > 1e-9) out.push(ln("ref", pm[0], pm[1], pm0[0], pm0[1]));
      out.push(circ("soft", pes[0], pes[1], RE_D * S, ' style="stroke-width:1.5"'));
      out.push(circ("dot-a", pm[0], pm[1], RM_D * S));
      var wm = full ? (vi ? "trăng tròn" : "full Moon") : (vi ? "trăng non" : "new Moon");
      var right = pm[0] >= pes[0];
      out.push(tx("lab a", pm[0] + (right ? 8 : -8), pm[1] - 7, wm, right ? "start" : "end"));

      // (b) the syzygy to scale, in degrees seen from the centre of the Earth
      out.push(tx("lab", 16, 256, full ? (vi ? "Trăng tròn, nhìn từ Trái Đất: bóng của Trái Đất ở khoảng cách của Mặt Trăng, theo tỉ lệ"
        : "Full Moon, seen from the Earth: the shadow of the Earth at the distance of the Moon, to scale")
        : (vi ? "Trăng non, nhìn từ Mặt Trời: bóng của Mặt Trăng trên Trái Đất, theo tỉ lệ"
          : "New Moon, seen from the Sun: the shadow of the Moon on the Earth, to scale"), "start"));
      out.push('<defs><clipPath id="ems-node-clip"><rect x="' + XL + '" y="' + YT + '" width="' + (XR - XL) +
        '" height="' + (YB - YT) + '"/></clipPath></defs>');
      var g = ['<g clip-path="url(#ems-node-clip)">'], off, east = full ? -1 : 1, i;
      g.push(ln("muted", XL, YC, XR, YC));
      if (full) {
        off = v.beta;
        g.push(circ("fill-grid", XC, YC, K * m.sp), circ("fill-ink", XC, YC, K * m.su));
      } else {
        var sh = solar(v.beta, v.dM, v.dS * AU), rd = function (km) { return Math.atan(km / v.dM) / D; };
        off = rd(sh.ys);
        g.push(circ("body", XC, YC, K * rd(R_E)));
        g.push(circ("fill-grid", XC, YC - K * off, K * rd(sh.rp), ' style="fill-opacity:.85"'));
        g.push(circ("line", XC, YC, K * rd(R_E), ' style="stroke-width:1.2"'));
      }
      // the orbit of the Moon about the syzygy, from the angle u - 40 to u + 40 degrees
      pts = [];
      for (i = -40; i <= 40; i += 2) {
        var w = u + i * D;
        pts.push([XC + east * K * (lonAt(w) - lonAt(u)), YC - K * (off + latAt(w) - latAt(u))]);
      }
      g.push(poly("ref", pts, false));
      if (full) g.push(circ("soft", XC, YC - K * off, K * m.sM, ' style="fill-opacity:.45;stroke-width:1.5"'));
      else if (m.say === "sun-total" || m.say === "sun-edge-total") g.push(circ("fill-ink", XC, YC - K * off, 2.2));
      else g.push(circ("line", XC, YC - K * off, 2.2, ' style="stroke-width:1.2"'));
      g.push("</g>");
      out.push(g.join(""));
      out.push('<rect class="grid" x="' + XL + '" y="' + YT + '" width="' + (XR - XL) + '" height="' + (YB - YT) + '"/>');
      // the scale of degrees, and an arrow where the Moon or its shadow is above or below the window
      out.push(ln("axis", XL, YT, XL, YB));
      for (k = -4; k <= 4; k++) {
        var yk = YC - K * k / 2;
        out.push(ln("tick", XL - (k % 2 === 0 ? 4 : 2), yk, XL, yk));
        if (k % 2 === 0) out.push(tx("num", XL - 7, yk + 3.5, t.num(k / 2, 0) + "°", "end"));
      }
      out.push(tx("lab it", XL + 6, YT + 13, "β", "start"));
      var edge = (YC - YT) / K - 0.1;
      if (Math.abs(off) > edge) {
        var up = off > 0, ya = up ? YT + 4 : YB - 4, yb = up ? YT + 14 : YB - 14;
        out.push(poly("fill-a", [[XC, ya], [XC - 5, yb], [XC + 5, yb]], true));
        out.push(tx("lab a", XC + 9, (ya + yb) / 2 + 4, full ? (vi ? "Mặt Trăng" : "Moon") : (vi ? "bóng của Mặt Trăng" :
          "shadow of the Moon"), "start"));
      }
      // the legend
      var rows = full ? [["fill-ink", vi ? "bóng tối" : "umbra"], ["fill-grid", vi ? "bóng nửa tối" : "penumbra"],
        ["soft", vi ? "Mặt Trăng" : "Moon"]]
        : [["body", vi ? "Trái Đất" : "Earth"], ["fill-grid", vi ? "bóng nửa tối" : "penumbra"],
          m.say === "sun-total" || m.say === "sun-edge-total" ? ["dot", vi ? "bóng tối" : "umbra"]
            : ["ring", vi ? "phía sau đỉnh bóng tối" : "past the tip of the umbra"]];
      rows.forEach(function (r, n) {
        var yy = 284 + 20 * n;
        if (r[0] === "dot") out.push(circ("fill-ink", 430, yy, 2.2));
        else if (r[0] === "ring") out.push(circ("line", 430, yy, 2.2, ' style="stroke-width:1.2"'));
        else out.push(circ(r[0], 430, yy, 6, r[0] === "soft" ? ' style="fill-opacity:.45;stroke-width:1.5"'
          : r[0] === "body" ? ' style="stroke-width:1.2"' : ""));
        out.push(tx("lab", 442, yy + 4, r[1], "start"));
      });
      out.push(ln("muted", 422, 344, 438, 344), tx("lab", 442, 348, vi ? "hoàng đạo" : "ecliptic", "start"));
      out.push(ln("ref", 422, 364, 438, 364), tx("lab", 442, 368, vi ? "quỹ đạo của Mặt Trăng" : "orbit of the Moon",
        "start"));
      return out.join("");
    },
  };
})());
