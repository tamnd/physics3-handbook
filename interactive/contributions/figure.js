/* F2, chapter 6, fig:prp-pendulum-g. The budget of g for the pendulum of ex:prp-pendulum, computed from a formula, not
   simulated. The model is g = 4 pi^2 L / T^2 with L = 0.800 m and T = 1.794 s, so g = 9.8131 m/s^2, and its
   sensitivity coefficients are c_L = 4 pi^2 / T^2 = 12.266 s^-2 and c_T = -8 pi^2 L / T^3 = -10.940 m/s^3. The reader
   sets u(L) in mm and u(T) in ms. (a) The two contributions |c_L| u(L) and |c_T| u(T) as horizontal bars, the larger at
   the top, with u_c(g) of eq:prp-law as a last bar; the scale is fixed from 0 to 0.09 m/s^2. (b) The same numbers as a
   right triangle, the contributions as the legs and u_c(g) as the hypotenuse, with the share of each in the variance as
   a bar split in two. At u(L) = 2 mm and u(T) = 2 ms the figure is the still picture figs/F2/f2-06-pendulum-g.py:
   0.0245, 0.0219 and 0.0329 m/s^2, with the shares 55.7 and 44.3 percent. */
phbFigure("contributions", (function () {
  var W = 400, H = 238, PI = Math.PI, L = 0.8, T = 1.794;
  var CL = 4 * PI * PI / (T * T), CT = -8 * PI * PI * L / (T * T * T), G = 4 * PI * PI * L / (T * T);
  var BX = 70, BW = 140, BMAX = 0.09;            // the bars: left end, length of the scale, the end of the scale
  var OX = 262, OY = 170, S = 2000;              // the triangle: the right angle and the scale, px per m/s^2
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(Math.max(0, w)) + '" height="' +
      f(h) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var uL = Math.max(0, v.uL) / 1000, uT = Math.max(0, v.uT) / 1000;   // m and s
      var a = CL * uL, b = Math.abs(CT) * uT, q = a * a + b * b, uc = Math.sqrt(q);
      var shareL = q > 0 ? 100 * a * a / q : 0, shareT = q > 0 ? 100 * b * b / q : 0;
      return {
        uLg: a, uTg: b, uc: uc, shareL: shareL, shareT: shareT,
        say: q === 0 ? "zero" : Math.abs(shareL - 50) < 0.5 ? "even" : shareL > 50 ? "length" : "period",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a) the bars, the larger contribution at the top, u_c last
      out.push(tx("lab", 8, 16, "(a) " + (vi ? "Các thành phần, m/s²" : "Contributions, m/s²"), "start"));
      var rows = [[it("L"), m.uLg, "fill-soft"], [it("T"), m.uTg, "fill-grid"]];
      if (m.uTg > m.uLg) rows.reverse();
      rows.push([it("u") + sb("c"), m.uc, "fill-a"]);
      rows.forEach(function (r, i) {
        var y = 34 + 34 * i + (i === 2 ? 8 : 0), w = BW * Math.min(r[1], BMAX) / BMAX;
        out.push(tx("lab", BX - 8, y + 12, r[0], "end"), rect(r[2], BX, y, w, 16));
        out.push(tx("num", BX + w + 4, y + 12, t.num(r[1], 4), "start"));
      });
      var AY = 150;
      out.push(ln("axis", BX, AY, BX + BW, AY));
      [0, 0.03, 0.06, 0.09].forEach(function (x) {
        out.push(ln("tick", BX + BW * x / BMAX, AY, BX + BW * x / BMAX, AY + 4),
          tx("num", BX + BW * x / BMAX, AY + 15, t.num(x, x ? 2 : 0)));
      });
      out.push(tx("num", 8, AY + 40, it("g") + " = " + t.num(G, 4) + " m/s²", "start"));
      // (b) the triangle: c_L u(L) along the bottom, c_T u(T) up the side, u_c the hypotenuse
      out.push(tx("lab", OX - 34, 16, "(b) " + (vi ? "Tam giác" : "The triangle"), "start"));
      var a = S * m.uLg, b = S * m.uTg;
      if (a > 0) out.push(ln("line", OX, OY, OX + a, OY));
      if (b > 0) out.push(ln("line", OX, OY, OX, OY - b));
      if (a > 0 && b > 0) {
        out.push(ln("path", OX + a, OY, OX, OY - b));
        out.push('<path class="muted" d="M' + f(OX + 6) + "," + f(OY) + " L" + f(OX + 6) + "," + f(OY - 6) + " L" +
          f(OX) + "," + f(OY - 6) + '"/>');
      }
      if (a > 0) out.push(tx("num", OX + a / 2, OY + 14, it("L")));
      if (b > 0) out.push(tx("num", OX - 6, OY - b / 2 + 4, it("T"), "end"));
      if (a > 0 && b > 0) out.push(tx("lab a", OX + a / 2 + 6, OY - b / 2 - 4, it("u") + sb("c"), "start"));
      // the shares of the variance as one bar split in two
      var SX = OX - 34, SY = 204, SW = 130;
      out.push(tx("num", SX, SY - 4, vi ? "phần của phương sai" : "share of the variance", "start"));
      if (m.uc > 0) {
        var wl = SW * m.shareL / 100;
        out.push(rect("fill-soft", SX, SY, wl, 12), rect("fill-grid", SX + wl, SY, SW - wl, 12));
      }
      out.push(rect("muted", SX, SY, SW, 12));
      out.push(tx("num", SX, SY + 26, it("L") + ": " + t.num(m.shareL, 1) + " %", "start"));
      out.push(tx("num", SX + 70, SY + 26, it("T") + ": " + t.num(m.shareT, 1) + " %", "start"));
      return out.join("");
    },
  };
})());
