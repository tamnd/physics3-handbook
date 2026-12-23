/* Q1, chapter 4, fig:pho-phototube. The model phototube of fig:pho-iv-intensity and fig:pho-iv-colours: a
   potassium cathode (work function 2.30 eV), light of the wavelength that the reader sets, and the anode at the
   potential V. The stopping potential is V0 = hc/(e lambda) - phi/e from Einstein's equation, and the current is
   I = I_s r(V/V0) with the retarding function r of figs/Q1/_q1_04.py (der:pho-retarding) and a fixed saturation
   current I_s = 2.0 uA times the power P that the reader sets, in units of the
   power that gives 2.0 uA, the saturation current of the 404.7 nm line in fig:pho-iv-colours. Left: the tube with three electrons of the energies 0.25,
   0.6 and 0.95 e V0; each reaches the anode, or turns back where its kinetic energy is used up. Right: the current
   against V, with the reader's V as a dot. Light of a wavelength above hc/phi = 539 nm frees no electrons. */
phbFigure("phototube", (function () {
  var HC = 6.62607015e-34 * 299792458.0 / 1.602176634e-19 * 1e9, WF = 2.30, IS = 2.0, KS = [0.25, 0.6, 0.95];
  var W = 400, HT = 232, TOP = 30, BOT = 192;
  var R = { x0: 222, x1: 390, a: -2.5, b: 2, y1: 4.4 };
  var CX = 40, AX = 160, YC = 110;
  function f(x) { return Number(x).toFixed(2); }
  function px(v) { return R.x0 + (R.x1 - R.x0) * (v - R.a) / (R.b - R.a); }
  function py(i) { return BOT - (BOT - TOP) * i / R.y1; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function v0of(lam) { return Math.max(0, HC / lam - WF); }
  function retarding(v, v0) {
    if (v >= 0) return v0 > 0 ? 1 : 0;
    if (v0 <= 0) return 0;
    var x = -v / v0;
    return x >= 1 ? 0 : 1 - x + x * Math.log(x);
  }
  function arrowhead(x, y, dir) {
    return '<polygon class="dot" points="' + f(x) + "," + f(y) + " " + f(x - 5 * dir) + "," + f(y - 2.5) + " " +
      f(x - 5 * dir) + "," + f(y + 2.5) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var e = HC / v.lam, v0 = v0of(v.lam), i = IS * v.P * retarding(v.V, v0);
      var say = v0 <= 0 ? "none" : v.V <= -v0 ? "stopped" : v.V < 0 ? "part" : "all";
      return { E: e, V0: v0, I: i, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], k;
      out.push('<rect class="axis" fill="none" x="16" y="62" width="168" height="96" rx="22"/>');
      out.push(ln("axis", CX, 74, CX, 146), ln("axis", AX, 74, AX, 146));
      out.push(tx("num", CX, 172, t.lang === "vi" ? "catốt" : "cathode"), tx("num", AX, 172, t.lang === "vi" ?
        "anốt" : "anode"));
      for (k = 0; k < 3; k++) out.push(ln("ref", CX - 34 + 8 * k, 30 + 6 * k, CX - 4, 84 + 14 * k));
      out.push(tx("lab", CX - 26, TOP - 10, it("λ") + " = " + t.num(v.lam, 1) + " nm", "start"));
      if (m.V0 > 0) {
        KS.forEach(function (s, j) {
          var y = 92 + 18 * j, reach = v.V >= 0 || s * m.V0 > -v.V;
          var x1 = reach ? AX - 2 : CX + 4 + (AX - CX - 6) * s * m.V0 / -v.V;
          out.push(ln("path", CX + 3, y, x1, y));
          if (reach) {
            out.push(arrowhead(x1, y, 1));
          } else {
            out.push(ln("path", x1, y, x1, y + 6), ln("path", x1, y + 6, CX + 12, y + 6), arrowhead(CX + 8, y + 6, -1));
          }
        });
      }
      out.push(tx("lab", 100, 205, it("V") + " = " + t.num(v.V, 2) + " V", "middle"));
      [-2, -1, 0, 1, 2].forEach(function (q) {
        out.push(ln("tick", px(q), BOT, px(q), BOT + 3), tx("num", px(q), BOT + 13, t.num(q, 0)));
      });
      [0, 1, 2, 3, 4].forEach(function (q) {
        out.push(ln("tick", R.x0 - 3, py(q), R.x0, py(q)), tx("num", R.x0 - 5, py(q) + 3.5, String(q), "end"));
      });
      out.push(ln("axis", R.x0, BOT, R.x1, BOT), ln("axis", px(0), BOT, px(0), TOP));
      out.push(tx("lab", R.x1, BOT + 27, it("V") + " (V)", "end"));
      out.push(tx("lab", px(0) + 6, TOP - 10, it("I") + " (µA)", "start"));
      var pts = [];
      for (k = 0; k <= 450; k++) {
        var q = R.a + (R.b - R.a) * k / 450;
        pts.push(f(px(q)) + "," + f(py(IS * v.P * retarding(q, m.V0))));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(px(v.V)) + '" cy="' + f(py(m.I)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
