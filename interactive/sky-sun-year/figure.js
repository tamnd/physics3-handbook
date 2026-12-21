/* A1, chapter 1, fig:sky-sun-paths. The path of the Sun across the sky for a day of 2027 and a latitude that the
   reader sets, altitude against azimuth, as figs/A1/a1-01-sun-paths.py. The places of the Sun come from sun_altaz of
   figs/A1/_a1_01.py: the low-accuracy Sun of Meeus, chapter 25, and the sidereal time of Meeus 12.4, for the centre of
   the Sun with no refraction. The path has a place every 2 minutes of the clock and a dot at each whole hour. The
   clock is UTC+7 and the longitude is that of Hanoi, 105.8542 degrees E, for every latitude. The grey dashed paths are
   21 June, 20 March and 22 December at the same latitude; the accent path is the day of the slider. The noon is the
   instant when the hour angle of the Sun is zero. The sunrise and the sunset are the instants when the centre of the
   Sun is at -0.833 degrees (refraction and the radius of the Sun). Each is found by the steps of SunEvents of
   sims/A1/skychart, with the place of the Sun at the instant itself. The readout gives the declination at noon, the
   day from sunrise to sunset, the altitude at noon and its sine, the share of the sunlight of an overhead Sun on a
   level square metre. The labels of the accent path are its date, its noon altitude and the azimuth A0 where the
   centre of the Sun crosses the horizon in the morning, as in the still. At the start values, Hanoi on 21 June, the
   accent path lies on the June path of the still picture. */
phbFigure("sky-sun-year", (function () {
  var W = 600, H = 286, L = 46, R = 568, T = 34, B = 248;
  var LON = 105.8542, TZ = 7, H0 = -0.833, J2000 = 2451545.0, D = Math.PI / 180;
  var JAN1 = 2461406.5 - TZ / 24;                       // 1 January 2027, 00:00 of UTC+7, as a Julian date (UT)
  var DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  var EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];
  var REFS = [[172, "21 June", "21 tháng 6"], [79, "20 March", "20 tháng 3"], [356, "22 December", "22 tháng 12"]];
  var STEP = 2, N = 24 * 60 / STEP;                     // a place every 2 minutes from 00:00 to 24:00

  function X(az) { return L + (R - L) * az / 360; }
  function Y(alt) { return B - (B - T) * alt / 95; }
  function f(x) { return Number(x).toFixed(2); }
  function mod(x, y) { return ((x % y) + y) % y; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }

  // the right ascension and the declination of the Sun at the Julian date t (UT), as sun_place of _a1_01.py
  function sunPlace(t) {
    var c = (t - J2000) / 36525;
    var L0 = 280.46646 + 36000.76983 * c + 0.0003032 * c * c;
    var M = (357.52911 + 35999.05029 * c - 0.0001537 * c * c) * D;
    var C = (1.914602 - 0.004817 * c - 0.000014 * c * c) * Math.sin(M) + (0.019993 - 0.000101 * c) * Math.sin(2 * M) +
      0.000289 * Math.sin(3 * M);
    var om = (125.04 - 1934.136 * c) * D;
    var lam = (L0 + C - 0.00569 - 0.00478 * Math.sin(om)) * D;
    var eps = (23.439291 - 0.0130042 * c + 0.00256 * Math.cos(om)) * D;
    return [mod(Math.atan2(Math.cos(eps) * Math.sin(lam), Math.cos(lam)) / D, 360),
      Math.asin(Math.sin(eps) * Math.sin(lam)) / D];
  }
  // the local mean sidereal time in degrees at the longitude of Hanoi, Meeus 12.4
  function lst(t) {
    var c = (t - J2000) / 36525;
    return mod(280.46061837 + 360.98564736629 * (t - J2000) + c * c * (0.000387933 - c / 38710000) + LON, 360);
  }
  // the altitude and the azimuth (from north through east) of hour angle ha and declination dec at latitude lat
  function altaz(ha, dec, lat) {
    var h = ha * D, d = dec * D, p = lat * D;
    var sa = Math.sin(d) * Math.sin(p) + Math.cos(d) * Math.cos(p) * Math.cos(h);
    var y = -Math.cos(d) * Math.sin(h), x = Math.sin(d) * Math.cos(p) - Math.cos(d) * Math.sin(p) * Math.cos(h);
    return [Math.asin(Math.max(-1, Math.min(1, sa))) / D, mod(Math.atan2(y, x) / D, 360)];
  }
  function hourAngle(ra, t) { var h = mod(lst(t) - ra + 540, 360) - 180; return h === -180 ? 180 : h; }
  function sunAltAz(t, lat) { var s = sunPlace(t); return altaz(lst(t) - s[0], s[1], lat); }

  // the noon, the sunrise and the sunset of a day of 2027 at latitude lat, with the centre of the Sun at the altitude
  // h0, as SunEvents of skychart: a rise or a set is null when cos H0 leaves [-1, 1], and cut keeps the sign of that
  // cos H0 (below -1: the Sun stays up)
  function events(day, lat, h0) {
    var t = JAN1 + day - 1 + (12 - LON / 15 + TZ) / 24, i, dt;
    for (i = 0; i < 10; i++) {
      dt = -hourAngle(sunPlace(t)[0], t) / 360;
      t += dt;
      if (Math.abs(dt) < 1e-6 / 24) break;
    }
    var out = { noon: t, cut: 0 };
    [-1, 1].forEach(function (sign) {
      var u = t, k, s, c;
      for (k = 0; k < 20; k++) {
        s = sunPlace(u);
        c = (Math.sin(h0 * D) - Math.sin(lat * D) * Math.sin(s[1] * D)) / (Math.cos(lat * D) * Math.cos(s[1] * D));
        if (Math.abs(c) > 1) { out.cut = c; out[sign < 0 ? "rise" : "set"] = null; return; }
        dt = (sign * Math.acos(c) / D - hourAngle(s[0], u)) / 360;
        u += dt;
        if (Math.abs(dt) < 1e-6 / 24) { out[sign < 0 ? "rise" : "set"] = u; return; }
      }
      out[sign < 0 ? "rise" : "set"] = null;
    });
    return out;
  }

  function date(day) {
    var m = 0, d = day;
    while (d > DAYS[m]) { d -= DAYS[m]; m++; }
    return [d + " " + EN[m], d + " tháng " + (m + 1)];
  }

  // the path of a day above the horizon, in pieces of [azimuth, altitude], cut at the horizon and where the azimuth
  // passes north (0 or 360 degrees), with the places of the whole hours
  function path(day, lat) {
    var pieces = [], cur = null, dots = [], prev = null, i;
    for (i = 0; i <= N; i++) {
      var p = sunAltAz(JAN1 + day - 1 + i * STEP / 1440, lat);
      if (prev !== null) {
        var daz = p[1] - prev[1];
        if (daz > 180) daz -= 360;
        if (daz < -180) daz += 360;
        if ((prev[0] >= 0) !== (p[0] >= 0)) {
          var s = prev[0] / (prev[0] - p[0]), hz = [mod(prev[1] + s * daz, 360), 0];
          if (p[0] >= 0) { cur = [hz]; pieces.push(cur); } else { cur.push(hz); cur = null; }
        } else if (p[0] >= 0 && Math.abs(p[1] - prev[1]) > 180) {
          var edge = prev[1] > 180 ? 360 : 0, a = prev[0] + (edge - prev[1]) / daz * (p[0] - prev[0]);
          cur.push([edge, a]);
          cur = [[360 - edge, a]];
          pieces.push(cur);
        }
      } else if (p[0] >= 0) { cur = []; pieces.push(cur); }
      if (p[0] >= 0) {
        cur.push([p[1], p[0]]);
        if (i % (60 / STEP) === 0 && i < N) dots.push([p[1], p[0]]);
      }
      prev = p;
    }
    var top = null;
    pieces.forEach(function (pc) { pc.forEach(function (q) { if (top === null || q[1] > top[1]) top = q; }); });
    return { pieces: pieces, dots: dots, top: top };
  }

  // the boxes of the labels against the curves: a label goes to the first of its places that meets no curve, no other
  // label and no edge of the graph
  function hits(box, segs, boxes) {
    var x0 = box[0], y0 = box[1], x1 = box[2], y1 = box[3], i;
    if (x0 < L + 2 || x1 > R - 2 || y0 < T - 12 || y1 > B - 1) return true;
    for (i = 0; i < boxes.length; i++) {
      var b = boxes[i];
      if (x0 < b[2] && x1 > b[0] && y0 < b[3] && y1 > b[1]) return true;
    }
    for (i = 0; i < segs.length; i++) {
      var s = segs[i], t0 = 0, t1 = 1, dx = s[2] - s[0], dy = s[3] - s[1], ok = true;
      [[-dx, s[0] - x0], [dx, x1 - s[0]], [-dy, s[1] - y0], [dy, y1 - s[1]]].forEach(function (pq) {
        if (!ok) return;
        if (pq[0] === 0) { if (pq[1] < 0) ok = false; return; }
        var r = pq[1] / pq[0];
        if (pq[0] < 0) { if (r > t1) ok = false; else if (r > t0) t0 = r; } else if (r < t0) ok = false; else if (r < t1) t1 = r;
      });
      if (ok) return true;
    }
    return false;
  }
  function place(cands, wid, segs, boxes, keep) {
    for (var i = 0; i < cands.length; i++) {
      var c = cands[i], x0 = c[2] === "start" ? c[0] : c[2] === "end" ? c[0] - wid : c[0] - wid / 2;
      var box = [x0 - 1, c[1] - 9, x0 + wid + 1, c[1] + 3];
      if (!hits(box, segs, boxes)) { boxes.push(box); return c; }
    }
    if (keep) { boxes.push([0, 0, 0, 0]); return cands[0]; }
    return null;
  }
  function width(s) { return 5.6 * s.length + 2; }
  // the time-ordered point of a path at the altitude a after (side 1) or before (side -1) its top
  function branch(pc, a, side) {
    var best = null;
    pc.pieces.forEach(function (piece) {
      piece.forEach(function (q, j) {
        if (j === 0 || (side < 0 && best !== null)) return;
        var r = piece[j - 1];
        if ((r[1] - a) * (q[1] - a) <= 0 && r[1] !== q[1] && (side > 0 ? q[1] < r[1] : q[1] > r[1])) {
          var s = (a - r[1]) / (q[1] - r[1]);
          best = [r[0] + s * (q[0] - r[0]), a];
        }
      });
    });
    return best;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var day = Math.round(v.day), e = events(day, v.lat, H0), e0 = events(day, v.lat, 0), s = sunPlace(e.noon);
      var h = sunAltAz(e.noon, v.lat), dn = date(day), Tday, which;
      if (e.rise !== null && e.set !== null) {
        Tday = (e.set - e.rise) * 24;
        which = h[1] > 90 && h[1] < 270 ? "south" : "north";
      } else if (e.cut < 0) { Tday = 24; which = "polarday"; } else { Tday = 0; which = "polarnight"; }
      // A0: the azimuth of the centre of the Sun on the horizon in the morning, as in the still (null if it does not cross)
      var a0 = e0.rise === null || which === "polarday" || which === "polarnight" ? null : sunAltAz(e0.rise, v.lat)[1];
      return { day: day, lat: v.lat, dec: s[1], T: Tday, h: h[0], f: Math.max(0, Math.sin(h[0] * D)), A0: a0,
        date_en: dn[0], date_vi: dn[1], say: which };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, segs = [], boxes = [];
      for (k = 0; k <= 360; k += 45) out.push(ln("grid", X(k), T, X(k), B));
      for (k = 15; k <= 90; k += 15) out.push(ln("grid", L, Y(k), R, Y(k)));
      out.push(ln("axis", L, B, R + 12, B), ln("axis", L, B, L, T - 8));
      for (k = 0; k <= 360; k += 45) out.push(ln("tick", X(k), B, X(k), B + 4), tx("num", X(k), B + 15, k + "°"));
      for (k = 0; k <= 90; k += 15) out.push(ln("tick", L - 4, Y(k), L, Y(k)), tx("num", L - 7, Y(k) + 3.5, k + "°", "end"));
      var names = vi ? ["B", "Đ", "N", "T", "B"] : ["N", "E", "S", "W", "N"];
      for (k = 0; k <= 4; k++) out.push(tx("num", X(90 * k), B + 29, names[k]));
      out.push(tx("lab it", L + 7, T - 4, "h", "start"), tx("lab it", R + 18, B + 4, "A", "middle"));

      function line(cls, pc) {
        pc.pieces.forEach(function (piece) {
          if (piece.length < 2) return;
          out.push('<polyline class="' + cls + '" points="' + piece.map(function (q) {
            return f(X(q[0])) + "," + f(Y(q[1]));
          }).join(" ") + '"/>');
          for (var j = 1; j < piece.length; j++) {
            segs.push([X(piece[j - 1][0]), Y(piece[j - 1][1]), X(piece[j][0]), Y(piece[j][1])]);
          }
        });
      }
      // the three days of the still picture, grey and dashed, then the day of the slider in the accent
      var refs = REFS.map(function (r) { return path(r[0], v.lat); }), me = path(m.day, v.lat);
      refs.forEach(function (pc) {
        line("alt", pc);
        pc.dots.forEach(function (q) { out.push(circ("fill-ink", X(q[0]), Y(q[1]), 1.5)); });
      });
      line("path", me);
      me.dots.forEach(function (q) { out.push(circ("dot-a", X(q[0]), Y(q[1]), 2.6)); });

      // the places to try for the name of a day: beside the branch after noon at 45 degrees when the path climbs
      // near the zenith, else above or below its top
      function nameCands(pc) {
        var tp = pc.top, cands = [], b;
        if (tp[1] >= 80) {
          b = branch(pc, 45, 1);
          if (b) cands.push([X(b[0]) + 8, Y(45) + 4, "start"]);
          b = branch(pc, 45, -1);
          if (b) cands.push([X(b[0]) - 8, Y(45) + 4, "end"]);
        }
        if (tp[0] < 30 || tp[0] > 330) {
          cands.push([L + 10, Y(tp[1]) - 6, "start"], [R - 10, Y(tp[1]) - 6, "end"], [L + 10, Y(tp[1]) + 15, "start"],
            [R - 10, Y(tp[1]) + 15, "end"]);
        } else {
          cands.push([X(tp[0]), Y(tp[1]) - 7, "middle"], [X(tp[0]), Y(tp[1]) + 16, "middle"]);
        }
        return cands;
      }
      // the labels of the accent path: its noon altitude, its date and the azimuth where it meets the horizon in the
      // morning; then the names of the grey days. With the Sun below the horizon all day the date goes to the corner.
      var mine = vi ? m.date_vi : m.date_en, c;
      if (me.top !== null) {
        var tp = me.top, s1 = t.num(m.h, 1) + "°", xt = X(tp[0]), yt = Y(tp[1]);
        var edge = tp[0] < 30 || tp[0] > 330;
        c = place(edge ? [[L + 10, yt + 15, "start"], [R - 10, yt + 15, "end"], [L + 10, yt - 6, "start"],
          [R - 10, yt - 6, "end"]] : [[xt, yt + 16, "middle"], [xt, yt - 7, "middle"], [xt + 8, yt + 16, "start"],
          [xt - 8, yt - 7, "end"]], width(s1), segs, boxes, true);
        out.push(tx("lab a", c[0], c[1], s1, c[2]));
        c = place(nameCands(me), width(mine), segs, boxes, false);
        if (c !== null) out.push(tx("lab a", c[0], c[1], mine, c[2]));
        else out.push(tx("lab a", R, T - 14, mine, "end"));
        var rise = null;
        me.pieces.forEach(function (piece) { if (rise === null && piece[0][1] === 0 && piece.length > 1) rise = piece[0]; });
        if (rise !== null && m.A0 !== null) {
          var s2 = t.num(m.A0, 0) + "°", xr = X(rise[0]);
          c = place([[xr - 4, B - 4, "end"], [xr + 5, B - 4, "start"], [xr - 6, B - 18, "end"], [xr + 7, B - 18, "start"]],
            width(s2), segs, boxes, false);
          if (c !== null) out.push(tx("lab a", c[0], c[1], s2, c[2]));
        }
      } else {
        out.push(tx("lab a", R, T - 14, mine, "end"));
      }
      refs.forEach(function (pc, i) {
        if (REFS[i][0] === m.day || pc.top === null) return;
        var name = vi ? REFS[i][2] : REFS[i][1], c2 = place(nameCands(pc), width(name), segs, boxes, false);
        if (c2 !== null) out.push(tx("lab", c2[0], c2[1], name, c2[2]));
      });
      return out.join("");
    },
  };
})());
