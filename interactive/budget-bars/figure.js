/* F2, chapter 5, fig:bdg-before-after. The uncertainty budget of the phone pendulum as bars, computed from the
   measurement model of eq:bdg-pendulum-model, not simulated. The estimates and standard uncertainties are those of
   figs/F2/_f2_05.py, made here from the same numbers. The slider "budget" picks BEFORE the pencil (0: d = 0.1000 m,
   u(d) = 10 mm/sqrt(3)) or AFTER it (1: d = 0.0960 m, u(d) = 1.258 mm); the other inputs are the same in both. Six
   sliders scale the standard uncertainty u(x_i) of each input by a factor, 1 for the values of the text. Each bar is
   the size of the change of g when that input alone moves by +u(x_i), as in the budget of the text, all on one scale
   in m/s^2; u_c is the root sum of their squares, and the largest bar is drawn in the accent colour. At the start
   (AFTER, all factors 1) u_c = 0.018651 m/s^2 with g = 9.808494 m/s^2; with the slider at BEFORE, u_c = 0.071020 m/s^2
   with g = 9.857140 m/s^2. */
phbFigure("budget-bars", (function () {
  var W = 360, H = 236, R3 = Math.sqrt(3);
  var RUNS = [1.80000, 1.80042, 1.80007, 1.80008, 1.80056], N = RUNS.length;
  var TBAR = RUNS.reduce(function (s, x) { return s + x; }, 0) / N;
  var S = Math.sqrt(RUNS.reduce(function (s, x) { return s + (x - TBAR) * (x - TBAR); }, 0) / (N - 1));
  var U_T = Math.hypot(S / Math.sqrt(N), TBAR * 50e-6 / R3);
  var K2 = (0.160 * 0.160 + 0.075 * 0.075) / 12;
  var NAMES = ["ell", "d", "T", "th", "k2", "cair"];
  var AX = { ell: 0.7040, d: 0.0960, T: TBAR, th: 0.120, k2: K2, cair: 1 + 1.2 / 1980 };
  var AU = {
    ell: Math.sqrt(2 * Math.pow(0.0005 / R3, 2) + Math.pow(0.0005 / R3, 2)),
    d: Math.sqrt(Math.pow(0.002 / R3, 2) + 2 * Math.pow(0.0005 / R3, 2) + Math.pow(0.0005 / R3, 2)),
    T: U_T, th: 0.010 / R3, k2: 0.2 * K2, cair: 0.5 * 1.2 / 1980,
  };
  var BX = Object.assign({}, AX, { d: 0.1000 }), BU = Object.assign({}, AU, { d: 0.010 / R3 });
  var FK = { ell: "fell", d: "fd", T: "fT", th: "fth", k2: "fk2", cair: "fcair" };   // the factor sliders
  var UD = { ell: 6, d: 6, T: 7, th: 6, k2: 7, cair: 6 };
  var UNIT = { ell: "m", d: "m", T: "s", th: "rad", k2: "m²", cair: "" };
  var PLAIN = { ell: "ℓ", d: "d", T: "T", th: "θ₀", k2: "r_g²", cair: "C_b" };
  function model(x) {
    var L = x.ell + x.d;
    return 4 * Math.PI * Math.PI * L * (1 + x.k2 / (L * L)) * Math.pow(1 + x.th * x.th / 16, 2) * x.cair / (x.T * x.T);
  }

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
      var after = Math.round(v.stage) >= 1, x = after ? AX : BX, base = after ? AU : BU;
      var g = model(x), u = {}, ch = {}, s = 0, top = null;
      NAMES.forEach(function (k) {
        u[k] = Math.max(0, v[FK[k]]) * base[k];
        var y = Object.assign({}, x); y[k] = x[k] + u[k];
        ch[k] = model(y) - g; s += ch[k] * ch[k];
        if (ch[k] !== 0 && (top === null || Math.abs(ch[k]) > Math.abs(ch[top]))) top = k;
      });
      var uc = Math.sqrt(s);
      return {
        g: g, uc: uc, u: u, ch: ch, top: top, after: after,
        cd: ch.d, ck2: ch.k2, cell: ch.ell,
        share: top === null ? 0 : 100 * ch[top] * ch[top] / s,
        name: top === null ? "" : PLAIN[top],
        say: top === null ? "zero" : after ? "after" : "before",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var CS = 12, CU = 104, Z = 140, FULL = 0.08, SC = 200 / FULL, Y0 = 52, DY = 22;
      out.push(tx("lab", 8, 14, (m.after ? (vi ? "SAU bút chì" : "AFTER the pencil") : (vi ? "TRƯỚC bút chì" :
        "BEFORE the pencil")) + ":  " + it("g") + " = " + t.num(m.g, 6) + " m/s²", "start"));
      out.push(tx("num", CU, Y0 - 16, it("u") + "(" + it("x") + sub("i") + '<tspan dy="-2">)</tspan>', "end"));
      out.push(tx("num", Z, Y0 - 16, vi ? "đóng góp vào " + it("g") + " (m/s²)" : "contribution to " + it("g") +
        " (m/s²)", "start"));
      // the scale of the bars, one for all, in m/s^2
      for (var q = 0; q <= FULL + 1e-12; q += 0.02) {
        out.push(ln("grid", Z + SC * q, Y0 - 10, Z + SC * q, Y0 + DY * 6 + 14));
        out.push(tx("num", Z + SC * q, Y0 + DY * 6 + 26, t.num(q, 2)));
      }
      NAMES.forEach(function (k, i) {
        var y = Y0 + DY * i, c = m.ch[k], w = Math.min(SC * FULL, SC * Math.abs(c)), big = k === m.top;
        out.push(tx(big ? "lab a" : "lab", CS, y + 4, SYM[k], "start"));
        out.push(tx("num", CU, y + 4, t.num(m.u[k], UD[k]) + (UNIT[k] ? " " + UNIT[k] : ""), "end"));
        out.push('<rect class="' + (big ? "fill-a" : "fill-ink") + '" x="' + f(Z) + '" y="' + f(y - 5) + '" width="' +
          f(w) + '" height="10"/>');
        if (SC * Math.abs(c) > SC * FULL) out.push(tx("lab", Z + SC * FULL - 2, y + 4, "»", "end"));
        out.push(tx(big ? "num a" : "num", Z + w + 3, y + 4, t.num(Math.abs(c), 4), "start"));
      });
      // u_c, the root sum of the squares, on the same scale
      var yc = Y0 + DY * 6 + 2, wc = Math.min(SC * FULL, SC * m.uc);
      out.push(tx("lab", CS, yc + 4, it("u") + sub("c") + '<tspan dy="-2">(' + it("g") + ")</tspan>", "start"));
      out.push('<rect class="soft" x="' + f(Z) + '" y="' + f(yc - 5) + '" width="' + f(wc) + '" height="10"/>');
      out.push(tx("lab a", CU, yc + 4, t.num(m.uc, 6), "end"));
      if (SC * m.uc > SC * FULL) out.push(tx("lab", Z + SC * FULL - 2, yc + 4, "»", "end"));
      out.push(ln("tick", Z, Y0 - 10, Z, yc + 8));
      out.push(tx("num", 8, H - 8, vi ? "Mỗi thanh: |Δ" + it("g") + "| khi chỉ một đại lượng vào dịch đi " +
        it("u") + "(" + it("x") + sub("i") + '<tspan dy="-2">)</tspan>' :
        "Each bar: |Δ" + it("g") + "| when that input alone moves by " + it("u") + "(" + it("x") + sub("i") +
        '<tspan dy="-2">)</tspan>', "start"));
      return out.join("");
    },
  };
})());
