/* F1, chapter 2, fig:oom-planets. The mass against the radius of the Sun, the eight planets, Pluto, the Moon, the
   four large moons of Jupiter and Titan (data/F1/nasa-planets), as figs/F1/f1-02-planets.py, with the bodies of one
   density, M = 4/3 pi rho R^3 (eq:oom-mass-radius) for rho = 1000 and 5000 kg/m^3 (dashed). The reader switches each axis between linear
   and log. A linear axis runs from 0 to a little more than the Sun, so the Sun sets its scale and the other bodies
   crowd near 0; a log axis gives each factor of ten the same length (sec The log-log plot). The readout counts the dots within
   2 % of the zero of a linear axis. On log axes the lines of one density are
   straight with the slope 3. At the start values, both axes log, the graph is the still picture. */
phbFigure("oom-log-linear", (function () {
  var W = 360, H = 276, PX0 = 64, PX1 = 340, PYT = 24, PYB = 228;
  var LOGX = [5.5, 9.5], LOGY = [21.5, 31], LINX = [0, 8e8], LINY = [0, 2.2e30];
  // name, mass (kg), radius (m): data/F1/nasa-planets
  var B = [["Sun", 1.9884e30, 6.957e8], ["Mercury", 3.3e23, 2.4395e6], ["Venus", 4.87e24, 6.052e6],
    ["Earth", 5.97e24, 6.378e6], ["Moon", 7.3e22, 1.7375e6], ["Mars", 6.42e23, 3.396e6], ["Jupiter", 1.898e27, 7.1492e7],
    ["Saturn", 5.68e26, 6.0268e7], ["Uranus", 8.68e25, 2.5559e7], ["Neptune", 1.02e26, 2.4764e7], ["Pluto", 1.3e22, 1.188e6],
    ["Io", 8.932e22, 1.8215e6], ["Europa", 4.8e22, 1.5608e6], ["Ganymede", 1.4819e23, 2.6312e6],
    ["Callisto", 1.0759e23, 2.4103e6], ["Titan", 1.3455e23, 2.575e6]];
  var VI = { Sun: "Mặt Trời", Mercury: "Sao Thủy", Venus: "Sao Kim", Earth: "Trái Đất", Moon: "Mặt Trăng", Mars: "Sao Hỏa",
    Jupiter: "Sao Mộc", Saturn: "Sao Thổ", Uranus: "Sao Thiên Vương", Neptune: "Sao Hải Vương", Pluto: "Sao Diêm Vương",
    Ganymede: "Ganymede" };
  // the names of the still picture on log axes: the side of the name and its gap in px
  var POS = { Sun: ["br", 3], Jupiter: ["br", 3], Saturn: ["br", 3], Uranus: ["br", 3], Neptune: ["al", 6],
    Earth: ["al", 3], Venus: ["l", 4], Mars: ["br", 4], Mercury: ["al", 3], Moon: ["al", 3], Pluto: ["br", 3],
    Ganymede: ["br", 4] };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function mass(rho, r) { return 4 / 3 * Math.PI * rho * r * r * r; }
  // the position of a value along an axis, from 0 to 1
  function ux(r, lx) { return lx ? (lg(r) - LOGX[0]) / (LOGX[1] - LOGX[0]) : (r - LINX[0]) / (LINX[1] - LINX[0]); }
  function uy(m, ly) { return ly ? (lg(m) - LOGY[0]) / (LOGY[1] - LOGY[0]) : (m - LINY[0]) / (LINY[1] - LINY[0]); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      // the bodies within 2 % of the zero of a linear axis
      var crowd = 0;
      B.forEach(function (b) { if ((!v.lx && ux(b[2], 0) < 0.02) || (!v.ly && uy(b[1], 0) < 0.02)) crowd++; });
      return { crowd: crowd, say: v.lx === 1 && v.ly === 1 ? "log" : "crowd" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function X(r) { return PX0 + (PX1 - PX0) * ux(r, v.lx); }
      function Y(mm) { return PYB - (PYB - PYT) * uy(mm, v.ly); }
      function p10(k) { return k === 0 ? "1" : "10" + sup(String(k)); }
      function times(a, k) { return a === 0 ? "0" : (a === 1 ? "" : String(a) + " × ") + "10" + sup(String(k)); }
      // the ticks: every power of ten on a log axis (numbers at 6 to 9 and at 22, 25, 28, 31), steps on a linear one
      if (v.lx) {
        for (k = 6; k <= 9; k++) out.push(ln("grid", X(Math.pow(10, k)), PYT, X(Math.pow(10, k)), PYB),
          tx("num", X(Math.pow(10, k)), PYB + 15, p10(k)));
      } else {
        for (k = 0; k <= 8; k += 2) out.push(ln("grid", X(k * 1e8), PYT, X(k * 1e8), PYB),
          tx("num", X(k * 1e8), PYB + 15, times(k, 8)));
      }
      if (v.ly) {
        for (k = 22; k <= 31; k++) {
          out.push(ln(k % 3 === 1 ? "grid" : "axis", PX0, Y(Math.pow(10, k)), k % 3 === 1 ? PX1 : PX0 + 3, Y(Math.pow(10, k))));
          if (k % 3 === 1) out.push(tx("num", PX0 - 4, Y(Math.pow(10, k)) + 3.5, p10(k), "end"));
        }
      } else {
        for (k = 0; k <= 2; k++) out.push(ln("grid", PX0, Y(k * 1e30), PX1, Y(k * 1e30)),
          tx("num", PX0 - 4, Y(k * 1e30) + 3.5, times(k, 30), "end"));
      }
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 - 4, PYT - 10, en ? "mass (kg)" : "khối lượng (kg)", "start"));
      out.push(tx("lab", PX1, PYB + 34, en ? "radius (m)" : "bán kính (m)", "end"));
      // the bodies of one density, clipped to the axes
      out.push('<clipPath id="oom-ll-clip"><rect x="' + PX0 + '" y="' + PYT + '" width="' + (PX1 - PX0) + '" height="' +
        (PYB - PYT) + '"/></clipPath>');
      [[1000, 1.8e8, "br"], [5000, 3e7, "al"]].forEach(function (d) {
        var pts = [], i, r;
        for (i = 0; i <= 160; i++) {
          r = v.lx ? Math.pow(10, LOGX[0] + (LOGX[1] - LOGX[0]) * i / 160) : LINX[1] * i / 160;
          var mm = mass(d[0], r);
          if (v.ly && mm <= 0) continue;
          pts.push(f(X(r)) + "," + f(Y(Math.max(mm, v.ly ? 1e15 : 0))));
        }
        out.push('<polyline class="ref" clip-path="url(#oom-ll-clip)" style="stroke:var(--accent,#a1381b)" points="' +
          pts.join(" ") + '"/>');
        // the name of the line: as the still on log axes, else at the middle of the part inside the axes
        var rl = d[1];
        if (!(v.lx && v.ly)) {
          var inside = [];
          for (i = 1; i <= 160; i++) {
            r = v.lx ? Math.pow(10, LOGX[0] + (LOGX[1] - LOGX[0]) * i / 160) : LINX[1] * i / 160;
            if (Y(mass(d[0], r)) > PYT + 14 && Y(mass(d[0], r)) < PYB - 14) inside.push(r);
          }
          if (!inside.length) return;
          rl = inside[Math.floor(inside.length / 2)];
        }
        var px = X(rl), py = Y(mass(d[0], rl)), s = d[0] + " kg/m³";
        out.push(d[2] === "br" ? tx("lab a", px + 6, py + 13, s, "start") : tx("lab a", px - 6, py - 6, s, "end"));
      });
      // the dots, with names on log axes, and only the Sun's on a linear one
      B.forEach(function (b) {
        var px = X(b[2]), py = Y(b[1]);
        out.push('<circle class="dot" cx="' + f(px) + '" cy="' + f(py) + '" r="2.4"/>');
        var name = en ? b[0] : VI[b[0]] || b[0], p = POS[b[0]];
        if (!p || (!(v.lx && v.ly) && b[0] !== "Sun")) return;
        if (!(v.lx && v.ly)) { out.push(tx("lab", px - 6, py + 4, name, "end")); return; }
        if (p[0] === "br") out.push(tx("lab", px + p[1] + 2, py + p[1] + 9, name, "start"));
        else if (p[0] === "al") out.push(tx("lab", px - p[1] - 2, py - p[1] - 1, name, "end"));
        else out.push(tx("lab", px - p[1] - 3, py + 3.5, name, "end"));
      });
      return out.join("");
    },
  };
})());
