/* M3, chapter 6, fig:sml-dipole. The three vibrations of CO2 in the plane of the page (sec:sml-molecule): the
   symmetric stretch, steps (-a, 0, a) along the line; the antisymmetric stretch, steps (a, ca, a) along the line;
   and the bend, steps (a, ca, a) across it, with c = -2 mO/mC. The reader picks the mode, carbon-12 (12.000 u) or
   carbon-13 (13.003 u), and the time in periods. With a charge -e on each oxygen atom and +2e on the carbon, the
   dipole is 2e a (c - 1) cos(2 pi t) along or across the line for the last two modes and zero for the first. The
   wave numbers are the measured 1333, 2349 and 667 cm^-1 for carbon-12 (F3 and eq:sml-bend); with carbon-13 the
   last two fall by sqrt((1 + 2mO/13.003)/(1 + 2mO/12)) = 0.9715 and the first stays. The atoms move 10 px for the
   step a of an oxygen atom, far more than to scale, and the dipole arrow is 3.5 px per e a. */
phbFigure("sml-co2", (function () {
  var MO = 15.995, NU = [1333, 2349, 667];
  var W = 340, H = 200, CX = 140, CY = 72, BOND = 70, A = 10, RO = 12, RC = 10, PX = 290, PS = 3.5;
  var SX = 30, SW = 280, SY = 160, SMAX = 2600;                // the axis of wave numbers

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="fill-a head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function factor(mc) { return 1 + 2 * MO / mc; }
  function nus(mc) {
    var s = Math.sqrt(factor(mc) / factor(12));
    return [NU[0], NU[1] * s, NU[2] * s];
  }
  var WAVE = '<tspan class="it">ν̃</tspan> (cm<tspan class="sub" dy="-5">−1</tspan><tspan dy="5">\u200b</tspan>)';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mc = v.carbon === 13 ? 13.003 : 12, c = -2 * MO / mc, i = v.mode - 1, cs = Math.cos(2 * Math.PI * v.t);
      var steps = i === 0 ? [-1, 0, 1] : [1, c, 1];
      var p = i === 0 ? 0 : 2 * (c - 1) * cs;
      return { mode: v.mode, carbon: v.carbon, t: v.t, nu: nus(mc)[i], c: i === 0 ? 0 : -c,
               pmax: i === 0 ? 0 : 2 * (1 - c), p: p, cs: cs, steps: steps,
               say: ["sym", "anti", "bend"][i] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var across = v.mode === 3, xs = [CX - BOND, CX, CX + BOND];
      // the atoms at rest (grey) and at the time of the slider, O C O, with their charges
      xs.forEach(function (x, j) { out.push(circ("ref", x, CY, j === 1 ? RC : RO)); });
      out.push(ln("ref", CX - BOND - 30, CY, CX + BOND + 30, CY));
      var at = xs.map(function (x, j) {
        var d = A * m.steps[j] * m.cs;
        return across ? [x, CY + d] : [x + d, CY];
      });
      out.push(ln("line", at[0][0] + RO, at[0][1], at[1][0] - RC, at[1][1]),
               ln("line", at[1][0] + RC, at[1][1], at[2][0] - RO, at[2][1]));
      at.forEach(function (p, j) {
        out.push(circ("body", p[0], p[1], j === 1 ? RC : RO));
        out.push(tx("lab", p[0], p[1] + 4, j === 1 ? "C" : "O"));
      });
      // the charges stand above the highest place of each atom, so that no atom runs into its label
      at.forEach(function (p, j) {
        var top = CY - (across ? A * Math.abs(m.steps[j]) : 0) - (j === 1 ? RC : RO) - 8;
        out.push(tx("num", p[0], top,
                    (j === 1 ? "+2" : "−") + "<tspan class=\"it\">ε</tspan>"));
      });
      // the dipole: a dot when it is zero, else an arrow along or across the line
      out.push(circ("dot", PX, CY, 2.2));
      var L = PS * m.p;
      if (Math.abs(L) >= 0.5) out.push(across ? arrow("path", PX, CY, PX, CY + L) : arrow("path", PX, CY, PX + L, CY));
      out.push(tx("lab", PX + 16, CY - 22, '<tspan font-weight="700">p</tspan>'));
      // the wave numbers of the three modes; with carbon-13 the places for carbon-12 are dashed
      out.push(ln("axis", SX, SY, SX + SW, SY));
      for (k = 0; k <= 5; k++) {
        var x = SX + SW * 500 * k / SMAX;
        out.push(ln("tick", x, SY, x, SY + 3));
        if (k % 2 === 0) out.push(tx("num", x, SY + 14, String(500 * k)));
      }
      out.push(tx("lab", SX + SW + 4, SY + 32, WAVE, "end"));
      var now = nus(v.carbon === 13 ? 13.003 : 12);
      if (v.carbon === 13) NU.forEach(function (n) { out.push(ln("ref", SX + SW * n / SMAX, SY - 22, SX + SW * n / SMAX, SY)); });
      now.forEach(function (n, j) {
        out.push(ln(j === v.mode - 1 ? "path" : "line", SX + SW * n / SMAX, SY - 18, SX + SW * n / SMAX, SY));
      });
      return out.join("");
    },
  };
})());
