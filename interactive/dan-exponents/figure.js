/* F1, chapter 4, fig:dan-exponents. The exponents of the pendulum as a linear system, as
   figs/F1/f1-04-exponents.py. The columns hold the exponents of L, M and T of L, m and g, under L^x, m^y and g^z,
   and the shaded column of T is the right side. The reader sets the powers x, y and z. Each row of the table is one
   equation, written on its right: in the accent with its right side when it balances, as in the still, and in ink
   with its value and the sign of inequality when it does not. Under the table are the powers and, when all three
   rows balance, the law T = C sqrt(L/g) in the accent on the same line; otherwise, on the line below, the dimension
   of the product L^x m^y g^z. At the
   start values, x = 1/2, y = 0 and z = -1/2 (ex:dan-pendulum-exponents), the picture is the still picture. */
phbFigure("dan-exponents", (function () {
  var W = 340, H = 210;
  var XS = [70, 116, 162], XR = 208, YS = [76, 106, 136], YH = 44;
  var COLS = [[1, 0, 0], [0, 1, 0], [1, 0, -2]], RHS = [0, 0, 1], BASE = ["L", "M", "T"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  // a multiple of 1/2 as the text writes it: 0, 1, -1/2, 3/2, with the true minus sign
  function q(x) {
    var n = Math.round(2 * x), s = n < 0 ? "−" : "";
    n = Math.abs(n);
    return n === 0 ? "0" : s + (n % 2 === 0 ? String(n / 2) : n + "/2");
  }
  function sums(v) { return [v.x + v.z, v.y, -2 * v.z]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sums(v), ok = s.every(function (e, i) { return Math.abs(e - RHS[i]) < 1e-9; });
      return { dL: s[0], dM: s[1], dT: s[2], say: ok ? "solved" : "open" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = [m.dL, m.dM, m.dT];
      out.push('<rect class="soft" x="' + (XR - 14) + '" y="' + (YS[0] - 17) + '" width="28" height="' + (YS[2] - YS[0] + 26) +
        '" rx="3"/>');
      [[it("L"), it("x")], [it("m"), it("y")], [it("g"), it("z")]].forEach(function (h, i) {
        out.push(tx("lab", XS[i], YH, h[0] + sup(h[1])));
      });
      out.push(tx("lab", XR, YH, it("T")));
      BASE.forEach(function (b, j) {
        out.push(tx("num", 34, YS[j] + 4, b));
        COLS.forEach(function (c, i) { out.push(tx("lab", XS[i], YS[j] + 4, c[j] < 0 ? "−" + -c[j] : String(c[j]))); });
        out.push(tx("lab", XR, YS[j] + 4, String(RHS[j])));
      });
      out.push(ln("axis", XR - 19, YS[0] - 17, XR - 19, YS[2] + 9));
      out.push(ln("grid", 50, YS[0] - 17, XR + 22, YS[0] - 17));
      // the equation of each row, with the value of its left side when it does not balance
      var left = [it("x") + " + " + it("z"), it("y"), "−2" + it("z")];
      s.forEach(function (e, j) {
        var ok = Math.abs(e - RHS[j]) < 1e-9;
        out.push(tx(ok ? "lab a" : "lab", XR + 30, YS[j] + 4,
          left[j] + " = " + (ok ? String(RHS[j]) : q(e) + " ≠ " + RHS[j]), "start"));
      });
      // the powers and the law, or the dimension of the product
      out.push(ln("grid", 14, 158, W - 14, 158));
      out.push(tx("lab", 14, 182, it("x") + " = " + q(v.x) + ",  " + it("y") + " = " + q(v.y) + ",  " + it("z") + " = " +
        q(v.z), "start"));
      if (m.say === "solved") {
        out.push(tx("lab a", W - 14, 182, it("T") + " = " + it("C") + "√(" + it("L") + "/" + it("g") + ")", "end"));
      } else {
        var d = "";
        BASE.forEach(function (b, j) {
          if (Math.abs(s[j]) > 1e-9) d += (d ? " " : "") + b + (Math.abs(s[j] - 1) < 1e-9 ? "" : sup(q(s[j])));
        });
        out.push(tx("lab", W - 14, 200, (en ? "the product has the dimension " : "tích có thứ nguyên ") + (d || "1") +
          (en ? ", not T" : ", không phải T"), "end"));
      }
      return out.join("");
    },
  };
})());
