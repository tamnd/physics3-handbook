/* A1, chapter 1, fig:sky-circumpolar. The celestial sphere at the latitude phi, seen from the west, as
   figs/A1/a1-01-circumpolar.py. The meridian is the circle of the drawing, with N on the left, and the axis points
   to the north celestial pole P at the angle phi above N. The daily path of a star of declination delta is the
   chord sin(delta) AX +- cos(delta) NR, at right angles to the axis. The caps of the stars that never set and never
   rise have the angular radius |phi| about the poles (eq:sky-circumpolar, eq:sky-never-rises). The reader sets phi
   and the hour angle H, the same for each star. A star is drawn at sin(delta) AX + cos(delta) cos(H) NR, its place
   seen from the west, so H and -H give the same dot. The model gives the altitude phi of the north celestial pole
   (eq:sky-pole-altitude), the edges of the two caps, and the altitude of Canopus,
   asin(sin delta sin phi + cos delta cos phi cos H). The declinations are those of 1 January 2027 that the still
   program takes from the bright-star catalogue (star_place of figs/A1/_a1_01.py). At the start values each star is
   at its upper transit and the picture is the still picture: H = 0 and phi = 21.03 degrees, Hanoi, where the still
   program has 21.0285. */
phbFigure("sky-latitude", (function () {
  var W = 600, H = 320, CX = 300, CY = 160, R = 130, D = Math.PI / 180;
  // name, declination of the date (degrees), visual magnitude: as DEC and MAG of the still program
  var STARS = [["Kochab", 74.04516379890063, 2.08], ["Betelgeuse", 7.40965429124306, 0.5],
    ["Canopus", -52.71151957332508, -0.72], ["Acrux", -63.24853912626437, 0.76]];
  var CANOPUS = STARS[2][1];

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return CX + R * x; }
  function Y(y) { return CY - R * y; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the radius in px of the dot of a star: 1.3 times star_r of _a1_01.py, whose area grows with the brightness
  function starR(mag) { return 1.3 * Math.max(0.7, Math.min(3.4, 0.7 + 0.53 * (4.5 - mag))); }

  // labels are boxes of the height 11 px about a centre; w is a rough width from the number of letters
  function box(cx, cy, w) { return { x0: cx - w / 2, x1: cx + w / 2, y0: cy - 5.5, y1: cy + 5.5, cx: cx, cy: cy, w: w }; }
  function wid(n) { return 5.6 * n + 2; }
  function hits(a, b) { return a.x0 < b.x1 + 2 && b.x0 < a.x1 + 2 && a.y0 < b.y1 + 1 && b.y0 < a.y1 + 1; }
  function outsideCircle(b) {
    var qx = Math.max(b.x0, Math.min(CX, b.x1)), qy = Math.max(b.y0, Math.min(CY, b.y1));
    return Math.hypot(qx - CX, qy - CY) > R + 2;
  }
  function inView(b) { return b.x0 > 2 && b.x1 < W - 2 && b.y0 > 2 && b.y1 < H - 2; }
  // a box beside the point (px, py), out along the angle a (degrees, counterclockwise from +x), a gap g away
  function radial(px, py, a, g, w) {
    var ux = Math.cos(a * D), uy = -Math.sin(a * D);
    var e = Math.abs(ux) * w / 2 + Math.abs(uy) * 5.5 + g;
    return box(px + ux * e, py + uy * e, w);
  }
  function text(c, b, s) {
    return '<text class="' + c + '" x="' + f(b.cx) + '" y="' + f(b.cy + 3.8) + '" text-anchor="middle">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var phi = v.lat, L = 90 - Math.abs(phi), dset = phi >= 0 ? L : -L;
      var sa = Math.sin(CANOPUS * D) * Math.sin(phi * D) + Math.cos(CANOPUS * D) * Math.cos(phi * D) * Math.cos(15 * v.H * D);
      var say = Math.abs(phi) === 90 ? "pole" : phi === 0 ? "equator" : phi > 0 ? "north" : "south";
      return { lat: phi, alat: Math.abs(phi), hp: phi, dset: dset, drise: -dset,
        hcan: Math.asin(Math.max(-1, Math.min(1, sa))) / D, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", phi = v.lat, fr = phi * D, ha = 15 * v.H * D, ap = Math.abs(phi);
      var AX = [-Math.cos(fr), Math.sin(fr)], NR = [Math.sin(fr), Math.cos(fr)];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], placed = [], i;
      function pt(d, c) { var s = Math.sin(d * D), k = Math.cos(d * D) * c; return [s * AX[0] + k * NR[0], s * AX[1] + k * NR[1]]; }
      function arcPts(a0, a1) {
        var p = [], n = 48;
        for (var j = 0; j <= n; j++) { var a = (a0 + (a1 - a0) * j / n) * D; p.push(f(X(Math.cos(a))) + "," + f(Y(Math.sin(a)))); }
        return p;
      }
      var thP = 180 - phi, thQ = -phi;           // the angles of P and P' on the circle of the drawing

      // the caps of angular radius |phi| about P and P', and the chords of declination +-(90 - |phi|) that bound them
      if (ap > 0) {
        out.push('<polygon class="fill-grid" points="' + arcPts(thP - ap, thP + ap).join(" ") + '"/>');
        out.push('<polygon class="fill-grid" points="' + arcPts(thQ - ap, thQ + ap).join(" ") + '"/>');
        [90 - ap, ap - 90].forEach(function (d) {
          var a = pt(d, -1), b = pt(d, 1);
          out.push(ln("muted", X(a[0]), Y(a[1]), X(b[0]), Y(b[1])));
        });
      }
      out.push('<circle class="line" cx="' + CX + '" cy="' + CY + '" r="' + R + '"/>');
      // the ground: hatches below the horizon inside the circle, clear of N and S, and the thick horizon
      for (var s = -0.88; s <= 0.97; s += 0.12) out.push(ln("muted", X(s), CY, X(s - 0.07), CY + 0.1 * R));
      out.push(ln("line", X(-1.3), CY, X(1.3), CY, ' style="stroke-width:2.6"'));
      placed.push({ x0: X(-1.3), x1: X(1.3), y0: CY - 1.5, y1: CY + 1.5 });
      // the axis and the celestial equator
      out.push(ln("axis", X(-AX[0]), Y(-AX[1]), X(AX[0]), Y(AX[1])));
      out.push(ln("ref", X(-NR[0]), Y(-NR[1]), X(NR[0]), Y(NR[1])));
      // the angle phi at the centre, from the horizon toward N up (or down) to P
      if (ap >= 6) {
        var ra = 42, sw = phi > 0 ? 1 : 0;
        out.push('<path class="muted" d="M ' + f(CX - ra) + " " + f(CY) + " A " + ra + " " + ra + " 0 0 " + sw + " " +
          f(CX + ra * AX[0]) + " " + f(CY - ra * AX[1]) + '"/>');
        var am = (ap >= 14 ? ap / 2 : ap + 7) * (phi > 0 ? 1 : -1);
        out.push(text("lab", box(CX - 56 * Math.cos(am * D), CY - 56 * Math.sin(am * D), 8), it("φ")));
      }
      // the daily paths: solid above the horizon, dashed below
      STARS.forEach(function (st) {
        var lo = pt(st[1], -1), hi = pt(st[1], 1);
        var seg = function (a, b, up) {
          out.push(ln("path", X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), up ? "" : ' stroke-dasharray="4 3" style="stroke-width:1.2"'));
        };
        if (Math.min(lo[1], hi[1]) >= 0) seg(lo, hi, true);
        else if (Math.max(lo[1], hi[1]) <= 0) seg(lo, hi, false);
        else {
          var q = lo[1] / (lo[1] - hi[1]), x = [lo[0] + q * (hi[0] - lo[0]), 0];
          seg(lo[1] < 0 ? lo : hi, x, false);
          seg(x, lo[1] < 0 ? hi : lo, true);
        }
      });
      // the points of the meridian
      out.push(circ("dot", X(AX[0]), Y(AX[1]), 2.5), circ("dot", X(-AX[0]), Y(-AX[1]), 2.5), circ("dot", CX, Y(1), 2.5));
      // the stars at the hour angle H
      STARS.forEach(function (st) {
        var p = pt(st[1], Math.cos(ha));
        out.push(circ("dot", X(p[0]), Y(p[1]), starR(st[2])));
      });

      // the labels of the poles: out from the circle, or beside the pole when it is near N, S, the zenith or the nadir
      function poleBox(th, name, left) {
        var p = [X(Math.cos(th * D)), Y(Math.sin(th * D))], w = wid(name.length), sx = left ? -1 : 1;
        var up = Math.sin(th * D);
        if (ap < 12) return box(p[0] + sx * (4 + w / 2), up >= 0 ? CY - 10 : CY + 12, w);
        if (ap > 75) return box(p[0] + sx * (6 + w / 2), up > 0 ? CY - R - 9 : CY + R + 9, w);
        return radial(p[0], p[1], th, 5, w);
      }
      // P is on the left half of the drawing and P' on the right; at phi = 0 P is at N, so it is labelled above
      var bP = poleBox(phi === 0 ? 179.99 : thP, "P", true), bQ = poleBox(phi === 0 ? -0.01 : thQ, "P′", false);
      out.push(text("lab", bP, it("P")), text("lab", bQ, it("P") + "′"));
      placed.push(bP, bQ);
      // N and S, on the side of the horizon away from P and P' when these are near
      var lN = vi ? "B" : "N", lS = vi ? "N" : "S", near = phi >= 0 && phi < 12;
      var bN = box(X(-1) - 4 - wid(1) / 2, near ? CY + 11 : CY - 9, wid(1));
      var bS = box(X(1) + 4 + wid(1) / 2, near || phi < -70 ? CY - 9 : CY + 11, wid(1));
      out.push(text("lab", bN, lN), text("lab", bS, lS));
      placed.push(bN, bS);
      // the words: the horizon, the celestial equator, and the caps beside their poles
      var wh = vi ? "đường chân trời" : "horizon", bH = box(X(-1.3) - 4 - wid(wh.length) / 2, CY, wid(wh.length));
      out.push(text("lab", bH, wh));
      placed.push(bH);
      var we = vi ? "xích đạo trời" : "celestial equator", ew = wid(we.length);
      var bE = box(X(-NR[0]) + (phi >= 0 ? -1 : 1) * (3 + ew / 2), Y(-NR[1]) + (ap > 70 ? 16 : 9), ew);
      out.push(text("lab", bE, we));
      placed.push(bE);
      if (ap >= 12) {
        var L = 90 - ap, ds = t.num(L, L > 0 && L < 5 ? 1 : 0), dsn = t.num(-L, L > 0 && L < 5 ? 1 : 0);
        var sets = vi ? "không lặn" : "never sets", rises = vi ? "không mọc" : "never rises";
        // north: P holds the stars that never set; south: P holds the stars that never rise
        var sP = (phi > 0 ? sets : rises) + ", " + it("δ") + " &gt; " + ds + "°";
        var sQ = (phi > 0 ? rises : sets) + ", " + it("δ") + " &lt; " + dsn + "°";
        var nP = (phi > 0 ? sets : rises).length + 10, nQ = (phi > 0 ? rises : sets).length + 11;
        var cP = box(bP.x0 - 6 - wid(nP) / 2, bP.cy, wid(nP)), cQ = box(bQ.x1 + 6 + wid(nQ) / 2, bQ.cy, wid(nQ));
        out.push(text("lab", cP, sP), text("lab", cQ, sQ));
        placed.push(cP, cQ);
      }
      // the zenith, above it or to the side when P or P' is there
      var zc = [radial(CX, Y(1), 90, 4, wid(1)), box(CX + 6 + wid(1) / 2, CY - R - 9, wid(1)), box(CX - 6 - wid(1) / 2, CY - R - 9, wid(1))];
      var bZ = zc.filter(function (b) { return !placed.some(function (q) { return hits(b, q); }); })[0] || zc[0];
      out.push(text("lab", bZ, it("Z")));
      placed.push(bZ);
      // the names of the stars, out from the upper end of each path (the upper transit), where there is room
      STARS.forEach(function (st) {
        var hi = pt(st[1], 1), th = Math.atan2(hi[1], hi[0]) / D, w = wid(st[0].length), g = starR(st[2]) + 3, best = null;
        var tries = [0, 6, -6, 12, -12, 18, -18, 26, -26];
        for (var k = 0; k < tries.length && !best; k++) {
          var b = radial(X(Math.cos((th + tries[k]) * D)), Y(Math.sin((th + tries[k]) * D)), th + tries[k], g, w);
          if (inView(b) && outsideCircle(b) && !placed.some(function (q) { return hits(b, q); })) best = b;
        }
        best = best || radial(X(hi[0]), Y(hi[1]), th, g, w);
        out.push(text("lab", best, st[0]));
        placed.push(best);
      });
      return out.join("");
    },
  };
})());
