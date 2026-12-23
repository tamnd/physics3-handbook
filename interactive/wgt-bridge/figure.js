/* S14, chapter 9, fig:wgt-bridge. One book on a support of stiffness k, the chain of supports of sec:wgt-normal:
   a soft spring, a thin board across two bricks, a table. The book is the book of ex:wgt-book-push, m = 2.0 kg, with
   g = 9.81 m/s^2, so its weight is F_g = m g = 19.62 N. The reader sets lg k, from k = 10^2 to 10^7 N/m. The book is
   at rest and nothing else pushes on it, so the support pushes up with the weight, and it gets there with the dent
   x = m g / k; the model gives F_N = k x, which is m g for every k. The kind of support drawn follows k: a spring
   below 10^3.5 N/m, a board up to 10^5.5 N/m and a table above; these bounds are rough, for the drawing only.
   Left, the scene of the still picture, figs/S14/s14-09-bridge.py: the support with the book, and a dashed line at
   the top of the support without the book. The dent is not to scale: it is drawn 48 px * 10^(-(lg k - 2)/4), so it
   shrinks as k grows but stays visible. Middle, the free-body diagram of the still, two arrows of one length for
   every k. Right, the dent against k on log scales, the line x = m g / k. At the start value, 100 N/m, it is
   panel (a) of the still; the slider moves on through (b) and (c). */
phbFigure("wgt-bridge", (function () {
  var G = 9.81, M = 2.0, FG = M * G, LO = 3.5, HI = 5.5;
  var W = 500, H = 244, GY = 212, SX = 100;             // the floor and the middle of the scene
  var BW = 62, BH = 15;                                 // the book
  var FX = 232, FY = 118, BOXW = 36, BOXH = 12, L = 56;  // the free-body diagram: both arrows L px long
  var PX0 = 318, PX1 = 490, PY0 = 200, PY1 = 34;        // the graph: lg k from 2 to 7, lg(x / mm) from -3 to 3
  var KINDS = [["soft spring", "lò xo mềm"], ["thin board", "tấm ván mỏng"], ["table", "mặt bàn"]];
  var ZONES = [[["soft", "spring"], ["lò xo", "mềm"]], [["thin", "board"], ["tấm ván", "mỏng"]],
    [["table"], ["mặt bàn"]]];
  function PX(lk) { return PX0 + (lk - 2) * (PX1 - PX0) / 5; }
  function PY(lx) { return PY0 - (lx + 3) * (PY0 - PY1) / 6; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 7, w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  function F(s) { return '<tspan class="it">F</tspan><tspan class="sub it" dy="3">' + s + "</tspan>"; }
  function kind(lk) { return lk < LO ? 0 : lk < HI ? 1 : 2; }
  // the book with the middle of its base at (x, y), its spine on the left
  function book(x, y) {
    return rect("soft", x - BW / 2, y - BH, BW, BH) + ln("line", x - BW / 2 + 7, y - BH, x - BW / 2 + 7, y,
      ' style="stroke-width:1"');
  }
  // a beam from x0 to x1, its top at y at the ends and d lower in the middle (a smooth bend), th thick
  function beam(x0, x1, y, d, th) {
    var top = [], bot = [], i, x, s;
    for (i = 0; i <= 40; i++) {
      x = x0 + (x1 - x0) * i / 40;
      s = 2 * (x - x0) / (x1 - x0) - 1;
      top.push(f(x) + "," + f(y + d * (1 - s * s)));
      bot.unshift(f(x) + "," + f(y + th + d * (1 - s * s)));
    }
    return '<polygon class="ground" points="' + top.concat(bot).join(" ") + '"/>';
  }
  // the height of the top of that beam at x, under the edge of the book
  function sag(x0, x1, y, d, x) { var s = 2 * (x - x0) / (x1 - x0) - 1; return y + d * (1 - s * s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.pow(10, v.lk), xm = M * G / k;
      return { k: k, x: 1000 * xm, FN: k * xm, Fg: FG, say: ["spring", "board", "table"][kind(v.lk)] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, n = kind(v.lk), d = 48 * Math.pow(10, -(v.lk - 2) / 4), y0;
      // the scene
      out.push(ln("line", SX - 96, GY, SX + 96, GY));
      for (i = 0; i < 19; i++) out.push(ln("tick", SX - 90 + 10 * i, GY, SX - 96 + 10 * i, GY + 6));
      if (n === 0) {
        y0 = 96;                                          // the top of the plate without the book
        var top = y0 + d + 5, zz = ["M " + f(SX) + " " + f(GY), "L " + f(SX) + " " + f(GY - 5)], h = (GY - 5) - (top + 5);
        for (i = 0; i < 12; i++) zz.push("L " + f(SX + (i % 2 ? -15 : 15)) + " " + f(GY - 5 - h * (i + 0.5) / 12));
        zz.push("L " + f(SX) + " " + f(top + 5), "L " + f(SX) + " " + f(top));
        out.push('<path class="line" d="' + zz.join(" ") + '"/>');
        out.push(rect("ground", SX - 24, y0 + d, 48, 5));
        out.push(ln("ref", SX - 40, y0, SX + 40, y0), book(SX, y0 + d));
      } else if (n === 1) {
        y0 = 152;                                         // the top of the board at its ends
        out.push(rect("ground", SX - 86, y0 + 6, 18, GY - y0 - 6), rect("ground", SX + 68, y0 + 6, 18, GY - y0 - 6));
        out.push(beam(SX - 90, SX + 90, y0, d, 6), ln("ref", SX - 90, y0, SX + 90, y0));
        out.push(book(SX, sag(SX - 90, SX + 90, y0, d, SX - BW / 2)));
      } else {
        y0 = 132;                                         // the top of the table at its ends
        out.push(rect("ground", SX - 84, y0 + 10, 10, GY - y0 - 10), rect("ground", SX + 74, y0 + 10, 10, GY - y0 - 10));
        out.push(beam(SX - 90, SX + 90, y0, d, 10), ln("ref", SX - 90, y0, SX + 90, y0));
        out.push(book(SX, sag(SX - 90, SX + 90, y0, d, SX - BW / 2)));
      }
      out.push(tx("lab", SX, 22, KINDS[n][vi]));
      out.push(tx("num", SX, GY + 24, vi ? "vết lõm không vẽ theo tỉ lệ" : "the dent is not drawn to scale"));
      // the free-body diagram of the book: the same two arrows for every support
      out.push(rect("soft", FX - BOXW / 2, FY - BOXH / 2, BOXW, BOXH));
      out.push(arrow("force", FX, FY - BOXH / 2, FX, FY - BOXH / 2 - L), tx("lab a", FX + 6, FY - BOXH / 2 - L / 2 + 4,
        F("N"), "start"));
      out.push(arrow("vel", FX, FY + BOXH / 2, FX, FY + BOXH / 2 + L, ' style="stroke-width:1.8"'),
        tx("lab", FX + 6, FY + BOXH / 2 + L / 2 + 4, F("g"), "start"));
      // the graph: the dent against the stiffness, x = m g / k, on log scales
      for (i = -3; i <= 3; i++) {
        out.push(ln("grid", PX0, PY(i), PX1, PY(i)));
        out.push(tx("num", PX0 - 4, PY(i) + 3.5, t.num(Math.pow(10, i), Math.max(0, -i)), "end"));
      }
      for (i = 2; i <= 7; i++) {
        out.push(ln("tick", PX(i), PY0, PX(i), PY0 + 4));
        out.push(tx("num", PX(i), PY0 + 16, '10<tspan class="sup" dy="-4">' + i + "</tspan>"));
      }
      out.push(ln("ref", PX(LO), PY1, PX(LO), PY0), ln("ref", PX(HI), PY1, PX(HI), PY0));
      [[2, LO], [LO, HI], [HI, 7]].forEach(function (z, j) {
        var lines = ZONES[j][vi], c = j === n ? "num a" : "num", s = "";
        lines.forEach(function (l, q) { s += '<tspan x="' + f(PX((z[0] + z[1]) / 2)) + '" y="' + f(PY1 + 12 + 11 * q) +
          '">' + l + "</tspan>"; });
        out.push('<text class="' + c + '" text-anchor="middle">' + s + "</text>");
      });
      out.push(ln("axis", PX0, PY0, PX1, PY0), ln("axis", PX0, PY0, PX0, PY1));
      var lx = function (lk) { return Math.log(1000 * FG) / Math.LN10 - lk; };
      out.push(ln("path", PX(2), PY(lx(2)), PX(7), PY(lx(7))));
      out.push('<circle class="dot-a" cx="' + f(PX(v.lk)) + '" cy="' + f(PY(lx(v.lk))) + '" r="3.6"/>');
      out.push(tx("lab", PX0 - 36, 20, (vi ? "vết lõm, " : "dent, ") + '<tspan class="it">x</tspan> (mm)', "start"));
      out.push(tx("lab", PX1, PY0 + 32, (vi ? "độ cứng, " : "stiffness, ") + '<tspan class="it">k</tspan> (N/m)', "end"));
      return out.join("");
    }
  };
})());
