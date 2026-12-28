/* B2, chapter 2, fig:ebl-insolation. The daily insolation at the top of the air against the latitude, on a day of
   the year set by the reader, by eq:ebl-daily and the orbit model of figs/B2/_b2_02.py: the declination
   delta = asin(sin 23.44 deg sin(2 pi (day - 80)/365.25)) and the distance r = 1 - 0.0167 cos(2 pi (day - 3)/365.25)
   in au, with S = 1361 W/m^2 / r^2. The still picture is a map of latitude against month; this figure takes one
   column of it. The dashed curve is an equinox, delta = 0, with S = 1361 W/m^2. At the start, day 172, near the June
   solstice, the equator gets 385 W/m^2, Hanoi (21.03 deg N) 458 W/m^2 and the North Pole 524 W/m^2. */
phbFigure("ebl-latitude", (function () {
  var S0 = 1361, EPS = 23.44, ECC = 0.0167, QMAX = 600, HANOI = 21.03;
  var TXT = { en: ["equinox", "Hanoi", "day "], vi: ["điểm phân", "Hà Nội", "ngày "] };
  var W = 360, H = 230, X0 = 50, X1 = 340, YB = 195, YT = 30;
  function rad(d) { return d * Math.PI / 180; }
  function f(x) { return Number(x).toFixed(2); }
  function mn(x) { return String(x).replace("-", "\u2212"); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function path(c, pts) {
    var s = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + c + '" points="' + s + '"/>';
  }
  function orbit(day) {
    var lam = 2 * Math.PI * (day - 80) / 365.25;
    var dec = Math.asin(Math.sin(rad(EPS)) * Math.sin(lam)) * 180 / Math.PI;
    return [dec, 1 - ECC * Math.cos(2 * Math.PI * (day - 3) / 365.25)];
  }
  function q(lat, dec, s) {
    var p = rad(lat), d = rad(dec);
    var x = Math.abs(lat) < 90 ? -Math.tan(p) * Math.tan(d) : (lat * dec > 0 ? -1 : 1);
    var h0 = Math.acos(Math.max(-1, Math.min(1, x)));
    return s / Math.PI * (h0 * Math.sin(p) * Math.sin(d) + Math.cos(p) * Math.cos(d) * Math.sin(h0));
  }
  function PX(lat) { return X0 + (X1 - X0) * (lat + 90) / 180; }
  function PY(v) { return YB - (YB - YT) * v / QMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var o = orbit(v.day), s = S0 / (o[1] * o[1]);
      var say = Math.abs(o[0]) < 2 ? "equinox" : o[0] > 0 ? "north" : "south";
      return { dec: o[0], equator: q(0, o[0], s), hanoi: q(HANOI, o[0], s), pole: q(90, o[0], s), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [], eq = [];
      var L = t.lang === "vi" ? "vi" : "en", o = orbit(v.day), s = S0 / (o[1] * o[1]);
      for (k = 0; k <= QMAX; k += 100) {
        if (k > 0) out.push(ln("grid", X0, PY(k), X1, PY(k)));
        out.push(ln("tick", X0 - 3, PY(k), X0, PY(k)), tx("num", X0 - 6, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = -90; k <= 90; k += 30) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 14, mn(t.num(k, 0))));
      }
      for (k = -90; k <= 90; k += 1) {
        pts.push([PX(k), PY(q(k, o[0], s))]);
        eq.push([PX(k), PY(q(k, 0, S0))]);
      }
      out.push(path("ref", eq), path("path", pts));
      /* The name of the dashed curve sits outside it, on the right, near 70 deg and 275 W/m^2. */
      out.push(tx("num", PX(71), PY(275), TXT[L][0]));
      out.push(ln("grid", PX(HANOI), YB, PX(HANOI), PY(m.hanoi)));
      out.push('<circle class="dot-a" cx="' + f(PX(HANOI)) + '" cy="' + f(PY(m.hanoi)) + '" r="3"/>');
      out.push(tx("num", PX(HANOI) + 5, YB - 6, TXT[L][1], "start"));
      out.push(tx("lab", X1, YT - 12, TXT[L][2] + t.num(v.day, 0) + ', <tspan class="it">δ</tspan> = ' +
        mn(t.num(m.dec, 1)) + "°", "end"));
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("lab", X0 + 4, YT - 12, '<tspan class="it">Q̄</tspan> (W/m²)', "start"));
      out.push(tx("lab", (X0 + X1) / 2, YB + 30, L === "vi" ? "vĩ độ (°)" : "latitude (°)"));
      return out.join("");
    },
  };
})());
