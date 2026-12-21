/* M1, chapter 12, fig:iss-ground-track. The ground track of a satellite on a circular orbit of inclination i at the
   height h, over three turns, as track() of figs/M1/m1-12-iss-ground-track.py: with u = 2 pi t/T the latitude is
   asin(sin i sin u) and the longitude atan2(cos i sin u, cos u) - 360 t/86164.1 s, the first pass from an ascending
   node at longitude 0. The period comes from Kepler's third law, T = 2 pi sqrt((R + h)^3/GM) with GM = 3.986004e14
   m^3/s^2 and R = 6378.1 km (IAU 2015). The reader sets i, h and the time in turns; the station moves along the track.
   At the start values (i = 51.6 degrees, h = 417 km, T = 92.9 min) the track is the still picture, which uses the
   elements of 16 December 2026 (51.63 degrees, 15.49898308 turns a day). */
phbFigure("iss-ground-track", (function () {
  var W = 400, H = 226, L = 44, R = 390, T = 22, B = 196, GM = 3.986004e14, RE = 6378.1e3, SID = 86164.1;
  function X(lon) { return L + (lon + 180) / 360 * (R - L); }
  function Y(lat) { return B - (lat + 90) / 180 * (B - T); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function deg(x) { return x * 180 / Math.PI; }
  function track(inc, per, s) {   // s in seconds after the first ascending node; [longitude, latitude] in degrees
    var u = 2 * Math.PI * s / per, ir = inc * Math.PI / 180;
    var lat = deg(Math.asin(Math.sin(ir) * Math.sin(u)));
    var ci = inc === 90 ? 0 : Math.cos(ir);   // cos 90 degrees is 6e-17 in floating point, not 0
    var lon = deg(Math.atan2(ci * Math.sin(u), Math.cos(u))) - 360 * s / SID;
    lon = lon + 180 - 360 * Math.floor((lon + 180) / 360) - 180;
    return [lon, lat];
  }
  function minus(s) { return String(s).replace("-", "\u2212"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = RE + v.h * 1e3, per = 2 * Math.PI * Math.sqrt(a * a * a / GM), p = track(v.i, per, v.t * per);
      return { i: v.i, latmax: v.i, h: v.h, per: per, tmin: per / 60, shift: 360 * per / SID, lon: p[0], lat: p[1],
        say: v.i === 0 ? "equator" : "track" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = -180; k <= 180; k += 30) { out.push(ln("grid", X(k), T, X(k), B)); }
      for (k = -90; k <= 90; k += 30) { out.push(ln("grid", L, Y(k), R, Y(k))); }
      for (k = -180; k <= 180; k += 60) {
        out.push(ln("tick", X(k), B, X(k), B + 3), tx("num", X(k), B + 13, minus(k)));
      }
      for (k = -90; k <= 90; k += 30) {
        out.push(ln("tick", L - 3, Y(k), L, Y(k)), tx("num", L - 5, Y(k) + 3.5, minus(k), "end"));
      }
      out.push('<rect class="muted" x="' + L + '" y="' + T + '" width="' + (R - L) + '" height="' + (B - T) + '"/>');
      out.push(tx("num", L, T - 8, vi ? "vĩ độ (°)" : "latitude (°)", "middle"));
      out.push(tx("num", R, B + 25, vi ? "kinh độ (°)" : "longitude (°)", "end"));
      // the latitudes +-i
      [1, -1].forEach(function (sgn) { out.push(ln("alt", L, Y(sgn * v.i), R, Y(sgn * v.i))); });
      // at the left end: the north of the map west of 100 degrees W is empty of track over three turns
      out.push(tx("lab", L + 4, v.i > 72 ? Y(v.i) + 13 : Y(v.i) - 4, t.num(v.i, 1) + "°", "start"));
      // the track over three turns, cut where it wraps round the map or jumps over a pole
      var runs = [[]], prev = null, n = 1500;
      for (k = 0; k <= n; k++) {
        var p = track(v.i, m.per, 3 * m.per * k / n);
        if (prev !== null && Math.abs(p[0] - prev) > 90) { runs.push([]); }
        runs[runs.length - 1].push(f(X(p[0])) + "," + f(Y(p[1])));
        prev = p[0];
      }
      runs.forEach(function (r) { if (r.length > 1) { out.push('<polyline class="path" points="' + r.join(" ") + '"/>'); } });
      // the three ascending nodes and the shift between them
      for (k = 0; k < 3; k++) {
        var x = X(-m.shift * k);
        out.push('<circle class="dot" cx="' + f(x) + '" cy="' + f(Y(0)) + '" r="2.4"/>', tx("lab", x + 4, Y(0) + 13, String(k + 1), "start"));
      }
      var ya = Y(-25), x0 = X(0), x1 = X(-m.shift);   // the name of the shift east of the arrow, where no track runs
      out.push(ln("vel", x0, ya, x1 + 6, ya), '<polygon class="vel head" points="' + f(x1) + "," + f(ya) + " " + f(x1 + 7) + "," +
        f(ya - 3.2) + " " + f(x1 + 7) + "," + f(ya + 3.2) + '"/>');
      out.push(tx("lab", x0 + 5, ya + 4, t.num(m.shift, 1) + "°", "start"));
      out.push('<circle class="planet" cx="' + f(X(m.lon)) + '" cy="' + f(Y(m.lat)) + '" r="5"/>');
      return out.join("");
    },
  };
})());
