/* T1, chapter 9, fig:frg-carnot-cop. The Carnot limits of a heat pump and a fridge against the lift
   L = T_h - T_c. For the hot side T_h, the limits are K_hp = T_h/L (eq:frg-hp-limit) and K_fr = T_c/L = K_hp - 1
   (eq:sdl-fridge-limit), both drawn for the T_h of the slider and cut at 25. The dots mark the lift of the sliders.
   At the start values, 21 °C and -5 °C, the lift is 26 K and the dots are those of the still picture
   figs/T1/t1-09-carnot-cop.py: 11.3 and 10.3. */
phbFigure("frg-carnot-cop", (function () {
  var W = 380, H = 240, X0 = 50, X1 = 340, Y0 = 210, Y1 = 20, LMAX = 90, KMAX = 25;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function px(L) { return X0 + (X1 - X0) * L / LMAX; }
  function py(K) { return Y0 - (Y0 - Y1) * Math.min(K, KMAX) / KMAX; }
  function curve(c, k) {
    var pts = [], L;
    for (L = 1; L <= LMAX; L += 0.5) if (k(L) <= KMAX) pts.push([px(L), py(k(L))]);
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lift = v.th - v.tc;
      return { lift: lift, khp: (v.th + 273.15) / lift, kfr: (v.tc + 273.15) / lift, say: "limits" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var th = v.th + 273.15, k, x;
      for (k = 0; k <= LMAX; k += 30) {
        out.push('<line class="grid" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + Y1 + '"/>');
        out.push('<line class="tick" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(tx("num", px(k), Y0 + 15, String(k)));
      }
      for (k = 0; k <= KMAX; k += 5) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f(py(k)) + '" x2="' + X1 + '" y2="' + f(py(k)) + '"/>');
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + f(py(k)) + '" x2="' + X0 + '" y2="' + f(py(k)) + '"/>');
        out.push(tx("num", X0 - 7, py(k) + 3, String(k), "end"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(tx("lab", X1 + 8, Y0 + 28, it("T") + '<tspan class="sub" dy="2">h</tspan><tspan dy="-2"> − </tspan>' +
        it("T") + '<tspan class="sub" dy="2">c</tspan><tspan dy="-2"> (K)</tspan>', "end"));
      out.push(tx("lab", X0 + 6, Y1 - 6, it("K"), "start"));
      out.push(curve("path", function (L) { return th / L; }));
      out.push(curve("line", function (L) { return th / L - 1; }));
      x = px(m.lift);
      out.push('<line class="ref" x1="' + f(x) + '" y1="' + Y0 + '" x2="' + f(x) + '" y2="' + f(py(m.khp)) + '"/>');
      out.push('<circle class="dot-a" cx="' + f(x) + '" cy="' + f(py(m.khp)) + '" r="3.5"/>');
      out.push('<circle class="dot" cx="' + f(x) + '" cy="' + f(py(m.kfr)) + '" r="3.5"/>');
      out.push(tx("lab a", X1, 44, (vi ? "bơm nhiệt " : "heat pump ") + t.num(m.khp, 1), "end"));
      out.push(tx("lab", X1, 62, (vi ? "tủ lạnh " : "fridge ") + t.num(m.kfr, 1), "end"));
      return out.join("");
    },
  };
})());
