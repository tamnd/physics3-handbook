/* Q1, chapter 5, fig:xry-moseley-ladder. Moseley's K-alpha lines (data/Q1/moseley1914, k-series), one element at a
   time in the order of his table. Top: the strip of the element on a wavelength axis, with the alpha line and, where
   the table has a value that can be right, the beta line. Bottom: sqrt(nu) = sqrt(c/lambda) against Z for the
   elements up to the one chosen, with the least-squares line of all 21 points (the line of fig:xry-moseley-fit) and
   a dotted line at Z = 43, a number with no element known in 1914. Q = sqrt(nu/(3/4 nu_R)) is Moseley's Q_K,
   eq:xry-qk. */
phbFigure("moseley-ladder", (function () {
  var C = 299792458, NU_R = 10973731.568157 * 299792458;
  var KS = [["Al", 13, 8.364, 7.912], ["Si", 14, 7.142, 6.729], ["Cl", 17, 4.750, null], ["K", 19, 3.759, 3.463],
    ["Ca", 20, 3.368, 3.094], ["Ti", 22, 2.758, 2.524], ["V", 23, 2.519, 2.297], ["Cr", 24, 2.301, 2.093],
    ["Mn", 25, 2.111, null], ["Fe", 26, 1.946, 1.765], ["Co", 27, 1.798, 1.629], ["Ni", 28, 1.662, 1.506],
    ["Cu", 29, 1.549, 1.402], ["Zn", 30, 1.445, 1.306], ["Y", 39, 0.838, null], ["Zr", 40, 0.794, null],
    ["Nb", 41, 0.750, null], ["Mo", 42, 0.721, null], ["Ru", 44, 0.638, null], ["Pd", 46, 0.584, null],
    ["Ag", 47, 0.560, null]];                    // symbol, Z, alpha and beta (1e-8 cm); the beta of Mn is left out
  var W = 400, H = 250, SX0 = 52, SX1 = 382, SY = 30, PX0 = 52, PX1 = 382, PT = 104, PB = 214;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sq(la) { return Math.sqrt(C / (la * 1e-10)) / 1e8; }
  function xl(l) { return SX0 + (SX1 - SX0) * l / 900; }            // a wavelength (pm) on the strip
  function xz(z) { return PX0 + (PX1 - PX0) * (z - 10) / 40; }      // Z on the plot, 10 to 50
  function ys(q) { return PB - (PB - PT) * q / 25; }                // sqrt(nu) on the plot, 0 to 25
  var FIT = (function () {
    var n = KS.length, xb = 0, yb = 0, sxx = 0, sxy = 0;
    KS.forEach(function (k) { xb += k[1] / n; yb += sq(k[2]) / n; });
    KS.forEach(function (k) { sxx += (k[1] - xb) * (k[1] - xb); sxy += (k[1] - xb) * (sq(k[2]) - yb); });
    return [yb - sxy / sxx * xb, sxy / sxx];
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = KS[v.n - 1], nu = C / (k[2] * 1e-10), q = Math.sqrt(nu / (0.75 * NU_R));
      var zp = v.n > 1 ? KS[v.n - 2][1] : null, say;
      if (v.n === 1) say = "first";
      else if (k[1] === 44) say = "missing";
      else if (k[1] === 28) say = "order";
      else if (k[1] - zp === 2) say = "skipone";
      else if (k[1] - zp > 2) say = "skip";
      else if (q - (k[1] - 1) > 0.3) say = "drift";
      else say = "step";
      return { Z: k[1], lam: k[2] * 100, sq: Math.sqrt(nu) / 1e8, Q: q, el: k[0], zm: k[1] - 1,
        za: zp === null ? k[1] : zp + 1, zb: k[1] - 1, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k = KS[v.n - 1], i;
      // the strip of the element
      out.push('<rect class="fill-grid" x="' + SX0 + '" y="' + (SY - 10) + '" width="' + (SX1 - SX0) +
        '" height="20"/>');
      out.push('<rect class="fill-ink" x="' + f(xl(k[2] * 100) - 1.5) + '" y="' + (SY - 10) +
        '" width="3" height="20"/>');
      out.push(tx("lab", xl(k[2] * 100), SY - 14, it("α")));
      if (k[3] !== null) {
        out.push(ln("line", xl(k[3] * 100), SY - 10, xl(k[3] * 100), SY + 10));
        out.push(tx("lab", xl(k[3] * 100), SY - 14, it("β")));
      }
      out.push(tx("lab", SX0 - 6, SY + 4, k[0] + " " + k[1], "end"));
      out.push(ln("axis", SX0, SY + 16, SX1, SY + 16));
      for (i = 0; i <= 900; i += 100) {
        out.push(ln("tick", xl(i), SY + 16, xl(i), SY + 19), tx("num", xl(i), SY + 30, String(i)));
      }
      out.push(tx("lab", SX1 - 34, SY + 46, it("λ") + " (pm)", "start"));
      // the plot of sqrt(nu) against Z
      out.push(ln("axis", PX0, PB, PX1, PB), ln("axis", PX0, PB, PX0, PT));
      for (i = 10; i <= 50; i += 10) {
        out.push(ln("tick", xz(i), PB, xz(i), PB + 3), tx("num", xz(i), PB + 14, String(i)));
      }
      for (i = 0; i <= 25; i += 5) {
        out.push(ln("tick", PX0 - 3, ys(i), PX0, ys(i)), tx("num", PX0 - 5, ys(i) + 3.5, String(i), "end"));
      }
      out.push(tx("lab", PX1 - 8, PB + 30, it("Z"), "start"));
      out.push(tx("lab", PX0 - 4, PT - 10, "√" + it("ν") + ' (10<tspan class="sup" dy="-4">8</tspan><tspan dy="4"> Hz' +
        '</tspan><tspan class="sup" dy="-4">1/2</tspan><tspan dy="4">)</tspan>', "start"));
      out.push(ln("ref", xz(43), PB, xz(43), PT + 6), tx("num", xz(43) + 4, PB - 6, "43", "start"));
      out.push(ln("muted", xz(12), ys(FIT[0] + FIT[1] * 12), xz(48), ys(FIT[0] + FIT[1] * 48)));
      for (i = 0; i < v.n - 1; i++) {
        out.push('<circle class="dot" cx="' + f(xz(KS[i][1])) + '" cy="' + f(ys(sq(KS[i][2]))) + '" r="2.4"/>');
      }
      out.push('<circle class="dot-a" cx="' + f(xz(m.Z)) + '" cy="' + f(ys(m.sq)) + '" r="3.6"/>');
      out.push(tx("lab a", xz(m.Z) - 7, ys(m.sq) - 4, m.el, "end"));
      return out.join("");
    },
  };
})());
