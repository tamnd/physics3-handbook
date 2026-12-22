/* F2, chapter 5, fig:bdg-one-at-a-time. The BEFORE budget of the phone pendulum built one input at a time, computed
   from the measurement model, not simulated: g = 4 pi^2 L (1 + r_g^2/L^2)(1 + theta0^2/16)^2 C_b / T^2 with L = ell + d
   (eq:bdg-pendulum-model). The estimates and standard uncertainties are those of figs/F2/_f2_05.py, BEFORE_X and
   BEFORE_U, made here from the same numbers: the five simulated periods, the slab 160 mm by 75 mm, the guess of d to
   +-10 mm. The slider k steps through the inputs: the k-th input alone goes from x_i to x_i + u(x_i), the change of g
   is computed and written into its row, and u_c = sqrt(sum of the squares of the changes so far) grows as rows fill.
   At k = 6 it gives g = 9.857140 m/s^2 and u_c = 0.071020 m/s^2, the numbers of the text. */
phbFigure("one-at-a-time", (function () {
  var W = 360, H = 236, R3 = Math.sqrt(3);
  // the simulated periods of the five runs, s, as in _f2_05.py, and the standard uncertainty of their mean period
  var RUNS = [1.80000, 1.80042, 1.80007, 1.80008, 1.80056], N = RUNS.length;
  var TBAR = RUNS.reduce(function (s, x) { return s + x; }, 0) / N;
  var S = Math.sqrt(RUNS.reduce(function (s, x) { return s + (x - TBAR) * (x - TBAR); }, 0) / (N - 1));
  var U_T = Math.hypot(S / Math.sqrt(N), TBAR * 50e-6 / R3);
  var K2 = (0.160 * 0.160 + 0.075 * 0.075) / 12;
  var NAMES = ["ell", "d", "T", "th", "k2", "cair"];
  var X = { ell: 0.7040, d: 0.1000, T: TBAR, th: 0.120, k2: K2, cair: 1 + 1.2 / 1980 };
  var U = { ell: Math.sqrt(3 * Math.pow(0.0005 / R3, 2)), d: 0.010 / R3, T: U_T, th: 0.010 / R3, k2: 0.2 * K2, cair: 0.5 * 1.2 / 1980 };
  var XD = { ell: 4, d: 4, T: 6, th: 3, k2: 6, cair: 6 };                 // decimals of each estimate in the table
  var UD = { ell: 6, d: 6, T: 7, th: 6, k2: 7, cair: 6 };                 // and of its standard uncertainty
  var UNIT = { ell: "m", d: "m", T: "s", th: "rad", k2: "m²", cair: "" };
  var PLAIN = { ell: "ℓ", d: "d", T: "T", th: "θ₀", k2: "r_g²", cair: "C_b" };   // for the sentence of the readout
  function g(x) {
    var L = x.ell + x.d;
    return 4 * Math.PI * Math.PI * L * (1 + x.k2 / (L * L)) * Math.pow(1 + x.th * x.th / 16, 2) * x.cair / (x.T * x.T);
  }
  var G0 = g(X), CH = NAMES.map(function (k) {
    var y = Object.assign({}, X); y[k] = X[k] + U[k]; return g(y) - G0;
  });

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  var SYM = {
    ell: it("ℓ"), d: it("d"), T: it("T"), th: it("θ") + sub("0"),
    k2: it("r") + sub("g") + '<tspan class="sup" dy="-6">2</tspan>', cair: it("C") + sub("b"),
  };

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.max(0, Math.min(NAMES.length, Math.round(v.k))), s = 0;
      for (var i = 0; i < k; i++) s += CH[i] * CH[i];
      return {
        k: k, g: G0, dg: k > 0 ? CH[k - 1] : 0, uc: Math.sqrt(s),
        sym: k > 0 ? PLAIN[NAMES[k - 1]] : "",
        say: k === 0 ? "start" : k < NAMES.length ? "step" : "done",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the columns: symbol, estimate and unit, standard uncertainty, change of g, and its bar on one scale
      var CS = 12, CX = 100, CU = 172, CG = 236, Z = 252, SC = 100 / 0.0702, Y0 = 50, DY = 21;
      out.push(tx("lab", 8, 14, (vi ? "Ngân sách TRƯỚC, từng đại lượng một: " : "BEFORE budget, one input at a time: ") +
        it("g") + " = " + t.num(m.g, 6) + " m/s²", "start"));
      out.push(tx("num", CX, Y0 - 14, it("x") + sub("i"), "end"));
      out.push(tx("num", CU, Y0 - 14, it("u") + "(" + it("x") + sub("i") + '<tspan dy="-2">)</tspan>', "end"));
      out.push(tx("num", CG, Y0 - 14, "Δ" + it("g") + " (m/s²)", "end"));
      out.push(tx("num", Z, Y0 - 14, vi ? "thay đổi của " + it("g") : "change of " + it("g"), "start"));
      out.push(ln("grid", 6, Y0 - 9, W - 6, Y0 - 9));
      for (var i = 0; i < NAMES.length; i++) {
        var n = NAMES[i], y = Y0 + DY * i, done = i < m.k, now = i === m.k - 1;
        out.push(tx(now ? "lab a" : "lab", CS, y + 4, SYM[n], "start"));
        out.push(tx("num", CX, y + 4, t.num(X[n], XD[n]), "end"));
        if (UNIT[n]) out.push(tx("num", CX + 3, y + 4, UNIT[n], "start"));
        out.push(tx("num", CU, y + 4, t.num(U[n], UD[n]), "end"));
        if (done) {
          out.push(tx(now ? "num a" : "num", CG, y + 4, t.num(CH[i], 6), "end"));
          var w = SC * CH[i];
          out.push('<rect class="' + (now ? "fill-a" : "fill-ink") + '" x="' + f(Math.min(Z, Z + w)) + '" y="' + f(y - 5) +
            '" width="' + f(Math.max(0.8, Math.abs(w))) + '" height="9"/>');
        } else {
          out.push(tx("num", CG, y + 4, "…", "end"));
        }
      }
      var yb = Y0 + DY * NAMES.length;
      out.push(ln("grid", 6, yb - 10, W - 6, yb - 10));
      out.push(ln("tick", Z, Y0 - 8, Z, yb + 8));
      // u_c so far, the root sum of the squares of the rows that are filled
      out.push(tx("lab", CS, yb + 6, it("u") + sub("c") + '<tspan dy="-2">(' + it("g") + ")</tspan>", "start"));
      out.push(tx("lab a", CG, yb + 6, t.num(m.uc, 6), "end"));
      if (m.uc > 0) {
        out.push('<rect class="soft" x="' + f(Z) + '" y="' + f(yb - 3) + '" width="' + f(SC * m.uc) + '" height="11"/>');
      }
      out.push(tx("num", 8, H - 10, (vi ? "Mỗi hàng: chỉ " : "Each row: only ") + it("x") + sub("i") +
        '<tspan dy="-2"> ' + (vi ? "đổi thành " : "goes to ") + "</tspan>" + it("x") + sub("i") +
        '<tspan dy="-2"> + ' + "</tspan>" + it("u") + "(" + it("x") + sub("i") + '<tspan dy="-2">);  ' + "</tspan>" +
        it("u") + sub("c") + '<tspan dy="-2">² = Σ (Δ' + "</tspan>" + it("g") + ")²", "start"));
      return out.join("");
    },
  };
})());
