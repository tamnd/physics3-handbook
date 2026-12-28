/* B2, chapter 2, fig:ebl-balance. The two sides of the energy balance against the temperature, as in
   figs/B2/b2-02-balance.py: the absorbed sunlight S0 (1 - alpha)/4 as a level line and the infrared sigma T^4 of a
   black body as a curve (eq:ebl-balance). The reader sets S0 and the albedo; the lines cross at the emission
   temperature T_e = [S0 (1 - alpha)/(4 sigma)]^(1/4) (eq:ebl-te). At the start, S0 = 1361 W/m^2 and alpha = 0.291,
   it is the still picture: 241.2 W/m^2 and 255.4 K. */
phbFigure("ebl-balance", (function () {
  var SIGMA = 5.670e-8, TMIN = 150, TMAX = 310, FMAX = 550;
  var W = 360, H = 230, X0 = 50, X1 = 340, YB = 195, YT = 30;
  var TXT = { en: ["absorbed sunlight"], vi: ["ánh nắng được hấp thụ"] };
  function PX(t) { return X0 + (X1 - X0) * (t - TMIN) / (TMAX - TMIN); }
  function PY(F) { return YB - (YB - YT) * F / FMAX; }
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var absorbed = v.s0 * (1 - v.alpha) / 4, te = Math.pow(absorbed / SIGMA, 0.25);
      var say = Math.abs(te - 255.4) < 0.5 ? "earth" : te > 255.4 ? "warmer" : "colder";
      return { absorbed: absorbed, te: te, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [];
      var L = t.lang === "vi" ? "vi" : "en";
      for (k = 0; k <= 500; k += 100) {
        if (k > 0) out.push(ln("grid", X0, PY(k), X1, PY(k)));
        out.push(ln("tick", X0 - 3, PY(k), X0, PY(k)), tx("num", X0 - 6, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 150; k <= 300; k += 25) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      for (k = TMIN; k <= TMAX; k += 2) pts.push([PX(k), PY(Math.min(SIGMA * Math.pow(k, 4), FMAX))]);
      out.push(path("line", pts));
      out.push(path("path", [[PX(TMIN), PY(m.absorbed)], [PX(TMAX), PY(m.absorbed)]]));
      out.push(ln("ref", PX(m.te), YB, PX(m.te), PY(m.absorbed)));
      out.push('<circle class="dot-a" cx="' + f(PX(m.te)) + '" cy="' + f(PY(m.absorbed)) + '" r="3.5"/>');
      var up = m.absorbed < 400;
      out.push(tx("lab", PX(TMIN) + 6, PY(m.absorbed) + (up ? -6 : 14), TXT[L][0], "start"));
      out.push(tx("lab", PX(292) - 6, PY(SIGMA * Math.pow(292, 4)) - 4, '<tspan class="it">σT</tspan>' +
        '<tspan class="sup" dy="-5">4</tspan><tspan dy="5">\u200b</tspan>', "end"));
      out.push(tx("lab", PX(m.te) + 6, PY(m.absorbed) + (up ? 16 : -8), '<tspan class="it">T</tspan>' +
        '<tspan class="sub" dy="3">e</tspan><tspan dy="-3"> = ' + t.num(m.te, 1) + " K</tspan>", "start"));
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("lab", X0 + 4, YT - 12, '<tspan class="it">F</tspan> (W/m²)', "start"));
      out.push(tx("lab", X1 + 8, YB - 6, '<tspan class="it">T</tspan> (K)', "end"));
      return out.join("");
    },
  };
})());
