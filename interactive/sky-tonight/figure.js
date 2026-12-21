/* A1, chapter 1, fig:sky-map-south. A map of the sky facing south or north, as the still programs
   figs/A1/a1-01-map-south.py and figs/A1/a1-01-map-north.py draw it: the altitude up and the azimuth along the bottom,
   both at one scale, over 180 degrees of azimuth. The model runs skychart in WebAssembly (phbSim.skychart) for a day
   of 2027, a clock time of the zone UTC+7 and a latitude on the meridian of Hanoi, 105.8542 degrees east. sky gives
   the altitude and the azimuth of the Sun, the Moon, five planets and the 60 bright stars, with no refraction.
   The map draws the stars above the horizon in the half of the sky faced. The area of each dot grows with the
   brightness (the rule star_r of figs/A1/_a1_01.py), and the dots are pale when the Sun is up. The planets and the
   Moon are rings, the Sun an accent disk with rays, the celestial pole an accent cross. The celestial equator is
   dashed, and the horizon lies over hatched ground. The labels name the stars that the two still programs name,
   the stars brighter than magnitude 1, Orion and the bodies of the Solar System. Each goes on the side that the
   still uses when that side is free, else on the first free side, else it is left out. */
phbFigure("sky-tonight", (function () {
  var LON = 105.8542, TZ = 7, YEAR = 2027, RISE = -0.833;              // the place, the zone, the Sun at sunrise
  var MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  var W = 600, H = 314, X0 = 62, PX = 2.9, XC = X0 + 90 * PX, X1 = X0 + 180 * PX, YT = 26, YB = YT + 90 * PX;
  var K = 1.6;                                                          // pixels of a dot for each point of star_r
  var SIRIUS = 7, POLARIS = 7 + 48, BODY = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn"];
  var BODY_VI = ["Mặt Trời", "Mặt Trăng", "Sao Thủy", "Sao Kim", "Sao Hỏa", "Sao Mộc", "Sao Thổ"];
  // the 60 stars of sims/A1/skychart/model/stars.go, in their order (the four with no name by their Bayer name)
  var NAME = ["Sirius", "Canopus", "Arcturus", "Alpha Centauri", "Vega", "Capella", "Rigel", "Procyon", "Achernar",
    "Betelgeuse", "Hadar", "Altair", "Aldebaran", "Antares", "Spica", "Pollux", "Fomalhaut", "Mimosa", "Deneb", "Acrux",
    "Regulus", "Adhara", "Gacrux", "Shaula", "Bellatrix", "Elnath", "Miaplacidus", "Alnilam", "Alnair", "Alioth",
    "Gamma Velorum", "Mirfak", "Dubhe", "Wezen", "Kaus Australis", "Avior", "Alkaid", "Sargas", "Menkalinan", "Atria",
    "Alhena", "Peacock", "Delta Velorum", "Mirzam", "Alphard", "Castor", "Hamal", "Nunki", "Polaris", "Diphda",
    "Alnitak", "Menkent", "Saiph", "Alpheratz", "Mirach", "Rasalhague", "Kochab", "Beta Gruis", "Delta Crucis",
    "Polaris Australis"];
  // the names of the two still programs and the side of each name there (NAMES of a1-01-map-south.py and north.py)
  var SIDE = [
    {Sirius: "above left", Canopus: "above", Rigel: "right", Betelgeuse: "left", Aldebaran: "right",
      Achernar: "above", Fomalhaut: "above", Procyon: "right"},
    {Polaris: "above left", Kochab: "left", Dubhe: "right", Capella: "right", Mirfak: "right", Deneb: "above"}];
  var MARKS = [["E", "SE", "S", "SW", "W"], ["W", "NW", "N", "NE", "E"]];
  var MARKS_VI = [["Đ", "ĐN", "N", "TN", "T"], ["T", "TB", "B", "ĐB", "Đ"]];
  var D = Math.PI / 180, V = null;

  // the V magnitude of star j, from phbSim.skychart.stars(), read once
  function mag(j) {
    if (V === null) V = phbSim.skychart.stars();
    return V[2 * j + 1];
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  // the day of 2027 as [month, day]
  function monthDay(n) {
    var m = 0;
    while (m < 11 && n > MONTH[m]) { n -= MONTH[m]; m++; }
    return [m + 1, n];
  }
  // the radius in points of the dot of a star of magnitude V (star_r of figs/A1/_a1_01.py)
  function starR(V) { return Math.max(0.7, Math.min(3.4, 0.7 + 0.53 * (4.5 - V))); }
  // the altitude and the azimuth of hour angle ha and declination dec from latitude lat (altaz of _a1_01.py)
  function altaz(ha, dec, lat) {
    var h = ha * D, d = dec * D, p = lat * D;
    var sa = Math.sin(d) * Math.sin(p) + Math.cos(d) * Math.cos(p) * Math.cos(h);
    var y = -Math.cos(d) * Math.sin(h), x = Math.sin(d) * Math.cos(p) - Math.cos(d) * Math.sin(p) * Math.cos(h);
    return [Math.asin(Math.max(-1, Math.min(1, sa))) / D, ((Math.atan2(y, x) / D) % 360 + 360) % 360];
  }
  // the x of the map in degrees: facing south (south_map) east is on the left, facing north (north_map) west is
  function mapX(az, face) { return face ? ((az + 180) % 360 + 360) % 360 - 180 : az - 180; }
  function px(x) { return XC + x * PX; }
  function py(alt) { return YB - alt * PX; }
  function width(s, size) { return s.length * size * 0.55; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var md = monthDay(Math.round(v.day)), hr = Math.floor(v.hour + 1e-9), mi = Math.min(59.999, (v.hour - hr) * 60);
      var jd = phbSim.skychart.jd(YEAR, md[0], md[1], hr, mi, TZ);
      var sky = jd === null ? null : phbSim.skychart.sky(jd, v.lat, LON);
      var lst = jd === null ? null : phbSim.skychart.lst(jd, LON);
      if (sky === null || lst === null) return { lst: null, sun: null, up: null, sirius: null, polaris: null };
      var up = 0;
      for (var i = 7; i < sky.length / 4; i++) if (sky[4 * i] > 0) up++;
      var sun = sky[0];
      var m = { lst: lst / 15, sun: sun, up: up, sirius: sky[4 * SIRIUS], polaris: sky[4 * POLARIS], say: sun > RISE ? "day" : sun > -18 ? "twilight" : "night" };
      Object.defineProperty(m, "sky", { value: sky });                   // for draw, kept out of the printed values
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", face = v.face >= 0.5 ? 1 : 0, lat = v.lat, i, k;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var boxes = [];                                                    // the places taken, for the labels
      function take(x0, y0, x1, y1, id) { boxes.push([x0, y0, x1, y1, id]); }
      function free(b, skip, loose) {
        if (b[0] < 2 || b[2] > W - 2 || b[1] < 2 || b[3] > YB - 1) return false;
        for (var j = 0; j < boxes.length; j++) {
          var c = boxes[j];
          if (c[4] !== undefined && (c[4] === skip || (loose && c[4] === "eq"))) continue;
          if (b[0] < c[2] && c[0] < b[2] && b[1] < c[3] && c[1] < b[3]) return false;
        }
        return true;
      }
      // a label at the point (x, y), a gap g from it, on the first free side of the list sides; the places with the
      // id skip (the dot of the label itself, or the equator for its own labels) do not count. When no side is free,
      // a second round lets the label cross the dashed equator, which its halo then breaks
      function label(cls, x, y, g, s, sides, skip) {
        var size = cls === "num" ? 10 : 11, w = width(s, size), d = 0.7 * g;
        var at = {
          right: [x + g, y + 3.8, "start"], left: [x - g, y + 3.8, "end"], above: [x, y - g, "middle"],
          below: [x, y + g + 8, "middle"], "above left": [x - d, y - d, "end"], "above right": [x + d, y - d, "start"],
          "below left": [x - d, y + d + 8, "end"], "below right": [x + d, y + d + 8, "start"], center: [x, y + 3.5, "middle"]};
        for (var j = 0; j < 2 * sides.length; j++) {
          var p = at[sides[j % sides.length]], x0 = p[2] === "start" ? p[0] : p[2] === "end" ? p[0] - w : p[0] - w / 2;
          var b = [x0 - 1, p[1] - 0.78 * size, x0 + w + 1, p[1] + 0.15 * size];
          if (free(b, skip, j >= sides.length)) { boxes.push(b); out.push(tx(cls, p[0], p[1], s, p[2])); return true; }
        }
        return false;
      }
      function sides(first) {
        var all = ["right", "left", "above", "below", "above right", "above left", "below right", "below left"];
        return [first].concat(all.filter(function (s) { return s !== first; }));
      }

      // the grid: altitudes 30, 60 and 90 degrees, azimuths every 45 degrees, and the meridian
      [30, 60, 90].forEach(function (a) { out.push(ln("grid", X0, py(a), X1, py(a))); });
      [-90, -45, 45, 90].forEach(function (x) { out.push(ln("grid", px(x), py(0), px(x), py(90))); });
      out.push(ln("muted", XC, YB, XC, YT));
      // the frame of words: the altitudes, the compass points, the time and the place
      [0, 30, 60, 90].forEach(function (a) {
        out.push(ln("tick", X0 - 4, py(a), X0, py(a)), tx("num", X0 - 7, py(a) + 3.5, a + "°", "end"));
        take(X0 - 30, py(a) - 9, X0, py(a) + 5);
      });
      for (k = 0; k < 5; k++) {
        out.push(tx("lab", px(-90 + 45 * k), YB + 17, (vi ? MARKS_VI : MARKS)[face][k]));
      }
      var md = monthDay(Math.round(v.day)), hr = Math.floor(v.hour + 1e-9), mi = Math.round((v.hour - hr) * 60);
      var clock = hr + ":" + (mi < 10 ? "0" : "") + mi;
      var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
      var when = vi ? clock + " (UTC+7) ngày " + md[1] + "/" + md[0] + "/" + YEAR
        : clock + " (UTC+7), " + md[1] + " " + MON[md[0] - 1] + " " + YEAR;
      var where = t.num(Math.abs(lat), 2) + "° " + (lat >= 0 ? (vi ? "B" : "N") : (vi ? "N" : "S")) + ", " +
        t.num(LON, 2) + "° " + (vi ? "Đ" : "E");
      out.push(tx("lab", X0, 12, when, "start"), tx("lab", X1, 12, where, "end"));
      take(X0, 2, X0 + width(when, 11), 15);
      take(X1 - width(where, 11), 2, X1, 15);
      if (!face) {
        var mer = vi ? "kinh tuyến trời" : "meridian";
        out.push(tx("num", XC, YT - 5, mer));
        take(XC - width(mer, 10) / 2, YT - 14, XC + width(mer, 10) / 2, YT - 2);
      }

      // the celestial pole of the half of the sky faced, at the altitude |lat|: a cross, and its altitude on the axis
      var pole = face ? lat > 0 : lat < 0, pa = Math.abs(lat);
      if (pole) {
        out.push(ln("ref", X0, py(pa), XC - 12, py(pa)));
        out.push(ln("path", XC - 8, py(pa), XC + 8, py(pa)), ln("path", XC, py(pa) - 8, XC, py(pa) + 8));
        take(XC - 9, py(pa) - 1.5, XC + 9, py(pa) + 1.5);
        take(XC - 1.5, py(pa) - 9, XC + 1.5, py(pa) + 9);
        var near = Math.min(pa % 30, 30 - pa % 30);
        if (near > 4) {
          out.push(tx("num", X0 - 7, py(pa) + 3.5, t.num(pa, 0) + "°", "end"));
          take(X0 - 30, py(pa) - 9, X0, py(pa) + 5);
        }
      }

      // the celestial equator, from the east point to the west point, where it is in the half faced
      var eq = [], runs = [], run = [];
      for (k = -90; k <= 90; k++) {
        var e = altaz(k, 0, lat), x = mapX(e[1], face);
        eq.push([e[0], x]);
        if (Math.abs(x) <= 90.001 && e[0] >= -1e-6) run.push([px(x), py(Math.max(0, e[0]))]);
        else { if (run.length > 1) runs.push(run); run = []; }
      }
      if (run.length > 1) runs.push(run);
      runs.forEach(function (r) {
        out.push(poly("ref", r));
        for (var j = 0; j < r.length; j += 2) take(r[j][0] - 1.5, r[j][1] - 1.5, r[j][0] + 1.5, r[j][1] + 1.5, "eq");
      });

      // the bodies: their dots first, then the labels
      var sky = m.sky;
      var dots = [];
      if (sky) {
        for (i = 0; i < sky.length / 4; i++) {
          var alt = sky[4 * i], x = mapX(sky[4 * i + 1], face);
          if (alt <= 0 || Math.abs(x) > 90) continue;
          var X = px(x), Y = py(alt), r;
          if (i === 0) {
            r = 7;
            for (k = 0; k < 8; k++) {
              var c = Math.cos(k * Math.PI / 4), s = Math.sin(k * Math.PI / 4);
              out.push(ln("force", X + 9.5 * c, Y + 9.5 * s, X + 13 * c, Y + 13 * s));
            }
            out.push(circ("sun", X, Y, r));
            r = 13;
          } else if (i < 7) {
            r = i === 1 ? 5.5 : 3.6;
            out.push(circ("body", X, Y, r));
          } else {
            r = K * starR(mag(i - 7));
            out.push(circ("dot", X, Y, r).replace("/>", m.say === "day" ? ' opacity="0.35"/>' : "/>"));
          }
          take(X - r - 1, Y - r - 1, X + r + 1, Y + r + 1, i);
          dots.push([i, X, Y, r]);
        }
      }
      // the label of the celestial equator, near the hour angle 20 degrees as the still, and its top on the meridian
      var top = face ? lat < 0 : lat > 0;
      if (top) label("lab", XC, py(90 - pa), 4.5, t.num(90 - pa, 0) + "°", ["above right", "above left"], "eq");
      var eqword = vi ? "xích đạo trời" : "celestial equator";
      [20, -20, 40, -40, 55, -55].some(function (hh) {
        var p = eq[hh + 90];
        if (Math.abs(p[1]) > 90 || p[0] < 0) return false;
        return label("lab", px(p[1]), py(p[0]), 3, eqword, hh > 0 ? ["above right", "below left"] : ["above left", "below right"], "eq");
      });
      // the stars named by the still programs and the stars brighter than magnitude 1, then the bodies
      dots.forEach(function (d) {
        if (d[0] < 7) return;
        var n = NAME[d[0] - 7], side = SIDE[face][n] || SIDE[1 - face][n];
        if (side || mag(d[0] - 7) < 1) label("lab", d[1], d[2], d[3] + 3, n, sides(side || "right"), d[0]);
      });
      dots.forEach(function (d) {
        if (d[0] < 1 || d[0] >= 7) return;
        label("lab", d[1], d[2], d[3] + 3, (vi ? BODY_VI : BODY)[d[0]], sides("right"), d[0]);
      });
      // Orion, 10.5 degrees under the middle of the belt (Alnilam and Alnitak), as the still
      var belt = dots.filter(function (d) { return d[0] === 7 + 27 || d[0] === 7 + 50; });
      if (belt.length === 2) {
        var bx = (belt[0][1] + belt[1][1]) / 2, by = (belt[0][2] + belt[1][2]) / 2 + 10.5 * PX;
        label("num", bx, by, 0, vi ? "Lạp Hộ" : "Orion", ["center", "below", "above"]);
      }

      // the horizon: a thick line over hatched ground
      out.push(ln("line", X0, YB, X1, YB));
      for (x = X0; x <= X1 + 0.01; x += 522 / 80) out.push(ln("muted", x, YB, x - 4.4, YB + 6));
      return out.join("");
    },
  };
})());
