/* B2, chapter 1, fig:enu-node. The node of the fuel power stations of Vietnam in 2023 of figs/B2/b2-01-node.py, to
   scale: the electricity E = 154.6 TW h stays fixed, and the reader sets the efficiency of the fleet, so the fuel is
   E/eta (eq:pwr-efficiency) and the rejected energy is the fuel less E (eq:enu-node). The fuel is split in the shares
   of 2023: coal 397.3, gas 52.9, biomass 13.6 and oil 7.4 of 471.2 TW h. The total energy supply is the 748.1 TW h
   that the power stations do not burn, plus their fuel. At eta = 0.3281 = 154.6/471.2 it is the still picture. */
phbFigure("enu-sankey", (function () {
  var EL = 154.6, REST = 748.1, FUEL0 = 471.2, IN = [397.3, 52.9, 13.6, 7.4];
  var NAME = { en: ["coal", "gas", "biomass", "oil"], vi: ["than", "khí", "sinh khối", "dầu"] };
  var WORD = {
    en: { st: "power stations", rej: "rejected", el: "electricity", eff: "efficiency", head: "Vietnam 2023, TW h" },
    vi: { st: "nhà máy điện", rej: "thải bỏ", el: "điện", eff: "hiệu suất", head: "Việt Nam 2023, TW h" },
  };
  var W = 360, H = 250, K = 0.22, X0 = 92, XN = 162, XE = 250, Y0 = 64, GAP = 12, TOP = 30, R0 = 8;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function ribbon(xa, ya, xb, yb, h) {
    var xm = (xa + xb) / 2;
    return '<path class="fill-soft" d="M' + f(xa) + "," + f(ya) + " C" + f(xm) + "," + f(ya) + " " + f(xm) + "," +
      f(yb) + " " + f(xb) + "," + f(yb) + " L" + f(xb) + "," + f(yb + h) + " C" + f(xm) + "," + f(yb + h) + " " +
      f(xm) + "," + f(ya + h) + " " + f(xa) + "," + f(ya + h) + ' Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fuel = EL / v.eta, rej = fuel - EL;
      var say = Math.abs(v.eta - 0.3281) <= 0.0005 ? "base" : v.eta > 0.3281 ? "less" : "more";
      return { fuel: fuel, rejected: rej, coal: fuel * IN[0] / FUEL0, tes: REST + fuel, fuelr: Math.round(fuel),
        rejr: Math.round(rej), saver: Math.round(Math.abs(FUEL0 - fuel)), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var L = t.lang === "vi" ? "vi" : "en", w = WORD[L], y = Y0, yn = Y0, k;
      for (k = 0; k < 4; k++) {
        var p = m.fuel * IN[k] / FUEL0, h = p * K;
        out.push(ribbon(X0 + 4, y, XN, yn, h), rect("fill-ink", X0, y, 4, h));
        out.push(tx("num", X0 - 6, y + h / 2 + 3.5, NAME[L][k] + " " + t.num(p, 1), "end"));
        y += h + GAP;
        yn += h;
      }
      var hf = m.fuel * K, wr = m.rejected * K, xs = XN + 5, xr = xs + R0;
      out.push(rect("fill-ink", XN, Y0, 5, hf));
      out.push(tx("num", XN + 2, Y0 - 6, w.st + " " + t.num(m.fuel, 1), "end"));
      out.push('<path class="fill-grid" d="M' + f(xs) + "," + f(Y0) + " A" + R0 + " " + R0 + " 0 0 0 " + f(xr) + "," +
        f(Y0 - R0) + " L" + f(xr) + "," + TOP + " L" + f(xr + wr) + "," + TOP + " L" + f(xr + wr) + "," + f(Y0 - R0) +
        " A" + f(R0 + wr) + " " + f(R0 + wr) + " 0 0 1 " + f(xs) + "," + f(Y0 + wr) + ' Z"/>');
      out.push(tx("num", xr + wr / 2, TOP - 5, w.rej + " " + t.num(m.rejected, 1)));
      out.push(rect("fill-a", xs, Y0 + wr, XE - xs, EL * K));
      out.push(tx("num", XE + 5, Y0 + wr + EL * K / 2 + 3.5, w.el + " " + t.num(EL, 1), "start"));
      out.push(tx("lab", xs + 6, Y0 + hf + 14, w.eff + ' <tspan class="it">η</tspan> = ' + t.num(v.eta, 3), "start"));
      out.push(tx("lab", 4, 16, w.head, "start"));
      return out.join("");
    },
  };
})());
