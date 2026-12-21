/* A1, chapter 1, fig:sky-frames. The horizon frame (s to the south point, e to the east point, z to the zenith) and
   the equator frame (m, e, p) of an observer at the latitude phi, drawn in the plane of the meridian seen from the
   east, as the still program figs/A1/a1-01-frames.py: south on the left, north on the right, e out of the page. The
   reader sets the hour angle H and the declination delta of a star, and phi. The model writes the unit vector u of
   the star in the equator frame, (cos delta cos H, -cos delta sin H, sin delta) on (m, e, p), and turns it into the
   horizon frame with the matrix R of eq:sky-rotation. Its components on (s, e, z) are (-cos h cos A, cos h sin A,
   sin h), which give the altitude h and the azimuth A. The picture is the projection on the page: the star sits at R
   times the part of u in the page, inside the circle of the sky when it is off the meridian. A dot in a circle marks
   a star east of the meridian (out of the page), a cross in a circle one west of it. The dashed chord through the star
   is its daily circle seen edge on. The start values, H = 0 and delta = 0 at phi = 35 degrees, put u on m. */
phbFigure("sky-frames", (function () {
  var W = 600, H = 320, OX = 300, OY = 160, U = 110, R = 1.25, L = 0.9, D = Math.PI / 180;

  function f(x) { return Number(x).toFixed(2); }
  function px(x, y) { return [OX + U * x, OY - U * y]; }                  // the units of the still to the view
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, n), w = 2.8;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arc(c, r, a0, a1) {                                           // a circle of radius r (units), angles in degrees
    var n = Math.max(2, Math.ceil(Math.abs(a1 - a0) / 2)), pts = [];
    for (var i = 0; i <= n; i++) {
      var a = (a0 + (a1 - a0) * i / n) * D, q = px(r * Math.cos(a), r * Math.sin(a));
      pts.push(f(q[0]) + "," + f(q[1]));
    }
    return '<polyline class="' + c + '" fill="none" points="' + pts.join(" ") + '"/>';
  }
  function hat(ch) { return '<tspan font-weight="700">' + ch + "</tspan>"; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function segDist(x, y, a, b) {                                         // the distance from (x, y) to the segment a b
    var dx = b[0] - a[0], dy = b[1] - a[1], l2 = dx * dx + dy * dy;
    var s = l2 === 0 ? 0 : Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / l2));
    return Math.hypot(x - a[0] - s * dx, y - a[1] - s * dy);
  }

  // u on (s, e, z) from (H, delta, phi): the column (cos d cos H, -cos d sin H, sin d) on (m, e, p), times R
  function star(v) {
    var p = v.phi * D, d = v.d * D, h = v.H * D, onMer = Math.abs(Math.sin(h)) < 1e-12;
    var q = [Math.cos(d) * Math.cos(h), onMer ? 0 : -Math.cos(d) * Math.sin(h), Math.sin(d)];
    return { onMer: onMer, u: [Math.sin(p) * q[0] - Math.cos(p) * q[2], q[1], Math.cos(p) * q[0] + Math.sin(p) * q[2]] };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var st = star(v), u = st.u;
      var alt = Math.atan2(u[2], Math.hypot(u[0], u[1])) / D;
      if (Math.abs(alt) < 1e-9) alt = 0;
      var A = Math.hypot(u[0], u[1]) < 1e-12 ? 0 : Math.atan2(u[1], -u[0]) / D;
      A = ((A % 360) + 360) % 360;
      if (A > 360 - 1e-9) A = 0;
      var say = st.onMer ? "meridian" : Math.abs(alt) < 0.005 ? "horizon" : alt > 0 ? "above" : "below";
      return { h: alt, A: A, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var phi = v.phi * D, d = v.d * D, u = star(v).u, O = px(0, 0);
      // the page: x to the north (-s), y up (z); e out of the page
      var S = [-1, 0], Z = [0, 1], M = [-Math.sin(phi), Math.cos(phi)], P = [Math.cos(phi), Math.sin(phi)];
      var Up = [-u[0], u[2]], ue = u[1];
      // the sky: the half above the horizon as the still, the half below faint
      out.push(arc("grid", R, 180, 360), arc("muted", R, 0, 180));
      // the daily circle of the star seen edge on, from its centre R sin(delta) p out to both sides along m
      var thin = [];
      var C = [R * Math.sin(d) * P[0], R * Math.sin(d) * P[1]], hw = R * Math.cos(d);
      [1, -1].forEach(function (k) {
        if (hw > 1e-6) {
          var a = px(C[0], C[1]), b = px(C[0] + k * hw * M[0], C[1] + k * hw * M[1]);
          out.push(ln("ref", a[0], a[1], b[0], b[1]));
          thin.push([a, b]);
        }
      });
      // the dashed lines to the pole and to the equator, as the still
      var Rp = px(R * P[0], R * P[1]), Rm = px(R * M[0], R * M[1]);
      out.push(ln("ref", O[0], O[1], Rp[0], Rp[1]), ln("ref", O[0], O[1], Rm[0], Rm[1]));
      // the horizon over hatched ground, no hatches under O
      [[-1.45, -0.3], [0.3, 1.45]].forEach(function (r) {
        var n = Math.max(1, Math.floor((r[1] - r[0]) / 0.12));
        for (var i = 0; i <= n; i++) {
          var s = r[0] + (r[1] - r[0]) * i / n, a = px(s, 0), b = px(s - 0.07, -0.1);
          out.push(ln("muted", a[0], a[1], b[0], b[1]));
        }
      });
      var h0 = px(-1.45, 0), h1 = px(1.45, 0);
      out.push(ln("line", h0[0], h0[1], h1[0], h1[1]));
      // the two angles 90 - phi: from p to z and from m to s
      var g = 90 - v.phi, rA = 0.52;
      if (g > 0.5) out.push(arc("axis", rA, v.phi, 90), arc("axis", rA, 90 + v.phi, 180));
      var placed = [], segs = [];
      // the star: on the sky at R times the part of u in the page
      var X = px(R * Up[0], R * Up[1]), rS = 6;
      function starMark() {
        if (Math.abs(ue) < 1e-9) return circ("dot", X[0], X[1], 3.5);
        var s = circ("body", X[0], X[1], rS);
        if (ue > 0) return s + circ("dot", X[0], X[1], 1.6);
        var c = rS * 0.62;
        return s + ln("axis", X[0] - c, X[1] - c, X[0] + c, X[1] + c) + ln("axis", X[0] - c, X[1] + c, X[0] + c, X[1] - c);
      }
      if (ue < 0) out.push(starMark());                                  // west of the meridian: behind the page
      // the vectors, 0.9 long as in the still; u drawn first, under the frames
      var Ut = px(L * Up[0], L * Up[1]), uLen = Math.hypot(Ut[0] - O[0], Ut[1] - O[1]);
      if (uLen > 9) out.push(arrow("vel", O[0], O[1], Ut[0], Ut[1]));
      var vecs = [[S, "ŝ", "vel", "lab"], [Z, "ẑ", "vel", "lab"], [M, "m\u0302", "force", "lab a"], [P, "p\u0302", "force", "lab a"]];
      vecs.forEach(function (w) {
        var tip = px(L * w[0][0], L * w[0][1]);
        out.push(arrow(w[2], O[0], O[1], tip[0], tip[1]));
        segs.push([O, tip]);
      });
      if (uLen > 9) segs.push([O, Ut]);
      segs.push([h0, h1]);
      out.push(circ("body", O[0], O[1], 0.06 * U), circ("dot", O[0], O[1], 1.5));
      // the labels 90 - phi of the two angles, on the bisector, out far enough to clear the two vectors, and moved
      // in the wedge when the star, u or a dashed line is in the way
      placed.push(X);
      var angTexts = [];
      if (g >= 8) [(v.phi + 90) / 2, (v.phi + 270) / 2].forEach(function (deg) {
        var r0 = Math.min(1.1, Math.max(rA + 0.17, 26 / U / Math.sin(g * D / 2))), best = null, bs = -1;
        [0, 1, -1, 2, -2].forEach(function (k) {
          [r0, r0 + 0.17, r0 + 0.34].forEach(function (r) {
            if ((best && bs >= 1) || r > 1.12) return;
            var a = (deg + k * g / 6) * D, q = px(r * Math.cos(a), r * Math.sin(a)), y = q[1] - 4;
            var sc = Math.min.apply(null, [-21, -10, 0, 10, 21].map(function (dx) { return clear(q[0] + dx, y, null); }));
            if (sc > bs) { bs = sc; best = q; }
          });
        });
        placed.push([best[0] - 12, best[1] - 4], [best[0] + 12, best[1] - 4]);
        angTexts.push(tx("lab", best[0], best[1], "90° \u2212 " + it("φ")));
      });
      if (ue >= 0) out.push(starMark());                                 // east of the meridian, or on it: in front
      // the fixed labels
      var lab = [];
      lab.push(tx("lab", px(-R, 0)[0] - 3, OY - 5, vi ? "N" : "S", "end"), tx("lab", px(R, 0)[0] + 3, OY - 5, vi ? "B" : "N", "start"));
      lab.push(tx("lab", OX, OY - U * R - 8, "Z"));
      placed.push([px(-R, 0)[0] - 7, OY - 9], [px(R, 0)[0] + 7, OY - 9], [OX, OY - U * R - 12]);
      lab.push(tx("lab", O[0] + 9, O[1] + 17, hat("ê"), "start"), tx("lab", O[0] - 9, O[1] + 17, it("O"), "end"));
      placed.push([O[0] + 13, O[1] + 13], [O[0] - 13, O[1] + 13]);
      // the words pole and equator outside the circle, beside the end of each dashed line
      function outside(Q, word, ang) {
        var c = Math.cos(ang), s = Math.sin(ang), x = OX + (U * R + 6) * c, y = OY - (U * R + 6) * s;
        var anchor = c > 0.25 ? "start" : c < -0.25 ? "end" : "middle";
        if (Math.abs(c) <= 0.25) { x += c >= 0 ? 16 : -16; anchor = c >= 0 ? "start" : "end"; }
        y += s > 0 ? -1 : 9;
        if (Math.abs(s) < 0.2) y = OY + 25;                               // near S or N: under the ground
        placed.push([x + (anchor === "start" ? 14 : anchor === "end" ? -14 : 0), y - 4]);
        return tx("lab", x, y, word, anchor).replace("<text ", '<text fill-opacity="0.7" ');
      }
      lab.push(outside(Rp, vi ? "thiên cực" : "pole", phi), outside(Rm, vi ? "xích đạo" : "equator", Math.PI / 2 + phi));
      // the labels of the vectors: beside the tip, on the first side that is clear of the other labels and lines
      function clear(x, y, own) {
        var dmin = 1e9;
        placed.forEach(function (q) { dmin = Math.min(dmin, Math.hypot(x - q[0], y - q[1]) / 18); });
        segs.forEach(function (sg) { if (sg !== own) dmin = Math.min(dmin, segDist(x, y, sg[0], sg[1]) / 8); });
        thin.forEach(function (sg) { dmin = Math.min(dmin, segDist(x, y, sg[0], sg[1]) / 6); });
        return dmin;
      }
      function place(cands, text, cls, own) {
        var best = cands[0], bs = -1;
        for (var i = 0; i < cands.length; i++) {
          var sc = clear(cands[i][0], cands[i][1], own);
          if (sc >= 1) { best = cands[i]; bs = sc; break; }
          if (sc > bs) { bs = sc; best = cands[i]; }
        }
        placed.push(best);
        lab.push(tx(cls, best[0], best[1] + 4, text));
      }
      function around(tip, dir, first) {                                // dir: the unit direction of the arrow on the view
        var cw = [-dir[1], dir[0]], ccw = [dir[1], -dir[0]], o = 11;
        var a = [tip[0] + o * cw[0], tip[1] + o * cw[1]], b = [tip[0] + o * ccw[0], tip[1] + o * ccw[1]];
        var c = [tip[0] + 12 * dir[0], tip[1] + 12 * dir[1]];
        return first === "ccw" ? [b, a, c] : [a, b, c];
      }
      vecs.forEach(function (w, i) {
        var tip = px(L * w[0][0], L * w[0][1]);
        place(around(tip, [w[0][0], -w[0][1]], "cw"), hat(w[1]), w[3], segs[i]);
      });
      var uc = [];
      if (uLen > 9) uc = around(Ut, [(Ut[0] - O[0]) / uLen, (Ut[1] - O[1]) / uLen], "ccw");
      for (var k = 0; k < 8; k++) {
        var a = (k * 45 + 135) * D;
        uc.push([X[0] + 19 * Math.cos(a), X[1] - 19 * Math.sin(a)]);
      }
      place(uc, hat("û"), "lab", uLen > 9 ? segs[4] : null);
      return out.concat(angTexts, lab).join("");
    },
  };
})());
