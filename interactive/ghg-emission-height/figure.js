/* B2, chapter 3, fig:ghg-emission-height. The temperature of the air against height, as in
   figs/B2/b2-03-emission-height.py: T(z) = T_s - Gamma z with T_s = 288 K and Gamma = 6.5 K/km up to 11 km, and
   216.65 K above (eq:ghg-profile). Today's profile meets T_e = 255.4 K at z_e = 5.02 km (eq:ghg-emission-height).
   The reader adds carbon dioxide, n doublings, and lets the planet warm by a share p of Gamma dz. More gas lifts the
   emission height by dz = n 5.35 ln 2/(lambda_P Gamma), with lambda_P = 4 sigma T_e^3 = 3.78 W/(m^2 K)
   (eq:ghg-lift, eq:ghg-forcing-log): 151 m for a doubling. The output to space is 241.2 W/m^2 less
   lambda_P (Gamma dz - dT). As in the still picture, the lift and the warming are drawn ten times larger. At the
   start, one doubling and the full warming, it is the still picture. */
phbFigure("ghg-emission-height", (function () {
  var TS = 288, TE = 255.4, G = 6.5, ZT = 11, TST = 216.65, LP = 3.78, F = 241.2, DRAW = 10;
  var TMIN = 200, TMAX = 310, ZMAX = 12;
  var W = 360, H = 230, X0 = 50, X1 = 340, YB = 195, YT = 30;
  var TXT = { en: ["today", "warmed"], vi: ["hôm nay", "đã ấm lên"] };
  function PX(t) { return X0 + (X1 - X0) * (t - TMIN) / (TMAX - TMIN); }
  function PY(z) { return YB - (YB - YT) * z / ZMAX; }
  function f(x) { return Number(x).toFixed(2); }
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
  function dot(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dz = v.n * 5.35 * Math.log(2) / (LP * G), gdz = G * dz, dt = v.p / 100 * gdz;
      var out = F - LP * (gdz - dt);
      return { dz: 1000 * dz, ts: TS + dt, out: out, tnew: TE - gdz + dt, say: v.p >= 100 ? "balance" : "short" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var L = t.lang === "vi" ? "vi" : "en";
      var dz = DRAW * m.dz / 1000, warm = DRAW * (m.ts - TS), ze = (TS - TE) / G, z1 = ze + dz;
      for (k = 0; k <= 12; k += 2) {
        out.push(ln("tick", X0 - 3, PY(k), X0, PY(k)), tx("num", X0 - 6, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = TMIN; k <= 300; k += 20) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      out.push(ln("ref", PX(TE), YB, PX(TE), YT));
      out.push(tx("lab", PX(TE) + 4, YT + 10, '<tspan class="it">T</tspan><tspan class="sub" dy="3">e</tspan>',
        "start"));
      out.push(path("line", [[PX(TS), PY(0)], [PX(TST), PY(ZT)], [PX(TST), PY(ZMAX)]]));
      /* "today" sits low on the left of its line, clear of the line above it and of the line of T_e. */
      out.push(tx("lab", PX(TS - G * 1.5) - 4, PY(0.6), TXT[L][0], "end"));
      if (warm > 0.05) {
        out.push(path("alt", [[PX(TS + warm), PY(0)], [PX(TST + warm), PY(ZT)]]));
        out.push(tx("lab", PX(TS + warm - G * 3) + 5, PY(3), TXT[L][1], "start"));
        out.push(dot("dot", PX(TE + warm - G * dz), PY(z1), 2.5));
      }
      out.push(ln("grid", X0, PY(ze), PX(TE), PY(ze)), ln("grid", X0, PY(z1), PX(TE - G * dz), PY(z1)));
      out.push(dot("dot-a", PX(TE), PY(ze), 3), dot("dot-a", PX(TE - G * dz), PY(z1), 3));
      out.push(tx("lab", PX(TE) - 5, PY(ze) + 13, '<tspan class="it">z</tspan><tspan class="sub" dy="3">e</tspan>',
        "end"));
      var xa = PX(TE - G * dz) - 14;
      out.push(ln("axis", xa, PY(ze), xa, PY(z1)));
      out.push(tx("lab", xa - 4, PY((ze + z1) / 2) + 4, '<tspan class="it">Δz</tspan>', "end"));
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("lab", X0 + 4, YT - 12, '<tspan class="it">z</tspan> (km)', "start"));
      out.push(tx("lab", X1 + 8, YB + 28, '<tspan class="it">T</tspan> (K)', "end"));
      return out.join("");
    },
  };
})());
