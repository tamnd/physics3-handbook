/* T1, chapter 12, fig:phs-lab-setup. Hot water in the syringe of lab:phs-syringe-boil. The syringe holds 10 mL of
   water and nothing else when its tip is joined to the bottle, whose 31.5 mL of air sits at the 100.80 kPa of the
   room. As the plunger is pulled to the reading vs, that air spreads over 31.5 + vs - 10 mL, and by Boyle's law its
   pressure falls to 100.80 x 31.5/(31.5 + vs - 10) kPa. The water boils when that pressure reaches the vapour
   pressure at its temperature, from the equation of Wagner and Pruss [@wagner2002]; after that the vapour holds
   the pressure there. The model leaves out the vapour that mixes into the air before the water boils, and the
   cooling of the water. At the start, 85 °C and 40 mL, the water boils, and it began to at 33.37 mL. */
phbFigure("phs-syringe", (function () {
  var TC = 647.096, PC = 22.064e6, P0 = 100.80, VD = 31.5, VW = 10;
  var A = [-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502], E = [1, 1.5, 3, 3.5, 4, 7.5];
  var W = 380, H = 240, X0 = 162, X1 = 356, Y0 = 206, Y1 = 26, PLO = 30, PHI = 105;
  var SX = 50, SW = 30, ST = 52, SB = 212, K = (SB - ST) / 60;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub">' + s + "</tspan>"; }
  function ps(t) {
    var th = 1 - t / TC, s = 0;
    for (var k = 0; k < 6; k++) s += A[k] * Math.pow(th, E[k]);
    return PC * Math.exp(TC / t * s);
  }
  function air(vs) { return P0 * VD / (VD + vs - VW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = ps(v.theta + 273.15) / 1000, pa = air(v.vs), boil = pa <= s, vb = VW + VD * (P0 / s - 1);
      return {
        theta: v.theta,
        vs: v.vs,
        p: boil ? s : pa,
        ps: s,
        vb: vb,
        say: boil ? "boil" : (vb > 60 ? "never" : "calm"),
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(x) { return X0 + (X1 - X0) * (x - 10) / 50; }
      function sy(p) { return Y0 - (Y0 - Y1) * (p - PLO) / (PHI - PLO); }
      var seal = ST + K * v.vs, top = seal - K * VW, boil = m.say === "boil";
      out.push(rect("fill-grid", SX, ST, SW, top - ST));
      out.push(rect("soft", SX, top, SW, seal - top));
      if (boil) {
        [[0.3, 0.3, 2.6], [0.65, 0.55, 3.2], [0.45, 0.8, 2.2], [0.8, 0.25, 2]].forEach(function (b) {
          out.push('<circle class="body" cx="' + f(SX + b[0] * SW) + '" cy="' + f(top + b[1] * (seal - top)) +
            '" r="' + b[2] + '"/>');
        });
      }
      out.push(rect("fill-ink", SX, seal, SW, 5));
      out.push(rect("body", SX + SW / 2 - 3, seal + 5, 6, H - seal - 5));
      out.push(ln("line", SX, SB + 6, SX, ST), ln("line", SX + SW, SB + 6, SX + SW, ST));
      out.push(ln("line", SX, ST, SX + SW / 2 - 3, ST - 8), ln("line", SX + SW, ST, SX + SW / 2 + 3, ST - 8));
      out.push(ln("line", SX + SW / 2 - 3, ST - 8, SX + SW / 2 - 3, 20), ln("line", SX + SW / 2 + 3, ST - 8,
        SX + SW / 2 + 3, 20));
      out.push(ln("line", SX + SW / 2 - 3, 20, 118, 20), ln("line", SX + SW / 2 + 3, 26, 118, 26));
      out.push(tx("lab", 118, 14, vi ? "tới chai" : "to the bottle", "end"));
      for (var k = 1; k < 6; k++) out.push(ln("tick", SX, ST + K * 10 * k, SX + 6, ST + K * 10 * k));
      out.push(tx("lab", SX + SW + 6, top - 6, vi ? "không khí" : "air", "start"));
      out.push(tx("lab", SX + SW + 6, (top + seal) / 2 + 4, vi ? "nước" : "water", "start"));
      [40, 60, 80, 100].forEach(function (p) {
        out.push(ln("grid", X0, sy(p), X1, sy(p)), tx("num", X0 - 6, sy(p) + 3.5, t.num(p, 0), "end"));
      });
      [10, 20, 30, 40, 50, 60].forEach(function (x) {
        out.push(ln("grid", sx(x), Y0, sx(x), Y1), tx("num", sx(x), Y0 + 15, t.num(x, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 + 6, Y1 - 12, it("p") + " (kPa)", "start"));
      out.push(tx("lab", X1 + 6, Y0 + 28, it("V") + sub("s") + " (mL)", "end"));
      var d = "", e = "";
      for (var x = 10; x <= 60.001; x += 0.5) {
        d += (x > 10 ? "L" : "M") + f(sx(x)) + " " + f(sy(air(x)));
        e += (x > 10 ? "L" : "M") + f(sx(x)) + " " + f(sy(Math.max(air(x), m.ps)));
      }
      out.push('<path class="alt" d="' + d + '"/>');
      if (m.ps > PLO) {
        out.push(ln("ref", X0, sy(m.ps), X1, sy(m.ps)));
        out.push(tx("lab", X1, sy(m.ps) - 5, it("p") + sub("s"), "end"));
      }
      out.push('<path class="path" d="' + e + '"/>');
      out.push('<circle class="dot-a" cx="' + f(sx(v.vs)) + '" cy="' + f(sy(m.p)) + '" r="4"/>');
      return out.join("");
    },
  };
})());
