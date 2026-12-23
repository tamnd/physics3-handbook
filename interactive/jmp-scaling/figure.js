/* B1, chapter 2, fig:jmp-animals. The jump height against the body mass, on a logarithmic axis of mass, with the
   four jumpers of figs/B1/b1-02-animals.py (h = v_0^2/(2g) from their take-off speeds) and the line of the model
   of eq:jmp-height-size, d + h = w phi/g, with w = 50 J/kg. The reader sets the muscle fraction phi and the mass m
   of a jumper of the model. At that mass the panel on the right gives the work of the muscles, w phi m, the weight
   m g and their ratio, the total rise d + h: the mass cancels, so the line is flat. At phi = 0.10 it is the still
   picture, with the line at 0.51 m. */
phbFigure("jmp-scaling", (function () {
  var G = 9.81, WK = 50;
  var W = 480, H = 250, X0 = 46, X1 = 318, YT = 22, YB = 204, LM0 = -7, LM1 = 3, HM = 1.1;
  var LOCUST = 9e-3 / (3.2 * 3.2 / 2);
  var JUMP = [
    { en: "flea", vi: "bọ chét", m: 0.45e-6, h: 1.0 * 1.0 / (2 * G), pos: "right" },
    { en: "froghopper", vi: "rầy bọt", m: 12.3e-6, h: 2.8 * 2.8 / (2 * G), pos: "below" },
    { en: "locust", vi: "châu chấu", m: LOCUST, h: 3.2 * 3.2 / (2 * G), pos: "below" },
    { en: "person", vi: "người", m: 70, h: 0.45, pos: "below" }];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function PX(lm) { return X0 + (X1 - X0) * (lm - LM0) / (LM1 - LM0); }
  function PY(h) { return YB - (YB - YT) * h / HM; }
  // a value with three significant figures and an SI prefix, in the decimal mark of the page
  function si(x, unit, t) {
    var P = [["n", 1e-9], ["µ", 1e-6], ["m", 1e-3], ["", 1], ["k", 1e3]], i = 0, v, d;
    while (i < P.length - 1 && x >= 1000 * P[i][1] * (1 - 5e-4)) i++;
    v = x / P[i][1];
    d = v >= 99.95 ? 0 : v >= 9.995 ? 1 : 2;
    return t.num(v, d) + "\u00a0" + P[i][0] + unit;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var wp = WK * v.phi;
      return { wp: wp, h: wp / G, say: "flat" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      for (k = 1; k <= 5; k++) out.push(ln("grid", X0, PY(0.2 * k), X1, PY(0.2 * k)));
      for (k = 0; k <= 5; k++) out.push(tx("num", X0 - 4, PY(0.2 * k) + 3.5, k ? t.num(0.2 * k, 1) : "0", "end"));
      for (k = LM0; k <= LM1; k++) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 3));
        if (k % 2 === 0) out.push(tx("num", PX(k), YB + 15, k === 0 ? "1" : k === 2 ? "100" : "10" + sup(String(k).replace("-", "−"))));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 4, YT - 8, it("h") + " (m)", "start"));
      out.push(tx("lab", X1, YB + 32, it("m") + " (kg)", "end"));
      // the model line, the same at every mass, and the jumper of the model at the mass of the slider
      var lm = v.lm, x = PX(lm), y = PY(m.h);
      out.push(ln("ref", x, YB, x, YT));
      out.push(ln("path", X0, y, X1, y).replace("/>", ' style="stroke-dasharray:6 4"/>'));   // dashed, as in the still
      out.push(tx("lab a", X0 + 6, y - 6, it("wφ") + "/" + it("g"), "start"));
      JUMP.forEach(function (j) {
        var px = PX(Math.log10(j.m)), py = PY(j.h), name = vi ? j.vi : j.en;
        out.push('<circle class="dot" cx="' + f(px) + '" cy="' + f(py) + '" r="3"/>');
        if (j.pos === "right") out.push(tx("lab", px + 6, py + 4, name, "start"));
        else out.push(tx("lab", px, py + 15, name));
      });
      out.push('<circle class="dot-a" cx="' + f(x) + '" cy="' + f(y) + '" r="4"/>');
      // the panel: the mass cancels between the work of the muscles and the weight
      var mk = Math.pow(10, lm), wk = WK * v.phi * mk, wg = mk * G, R = 336, r = 0;
      function row(c, s) { out.push(tx(c, R, 40 + r, s, "start")); r += c === "num" ? 13 : 22; }
      row("num", vi ? "khối lượng" : "mass");
      row("lab", it("m") + " = " + si(1000 * mk, "g", t));
      row("num", vi ? "công của cơ" : "work of the muscles");
      row("lab", it("wφm") + " = " + si(wk, "J", t));
      row("num", vi ? "trọng lượng" : "weight");
      row("lab", it("mg") + " = " + si(wg, "N", t));
      row("num", vi ? "độ cao tổng cộng" : "total rise");
      row("lab", it("d") + " + " + it("h") + " = " + it("wφm") + "/(" + it("mg") + ")");
      r -= 6;
      row("lab", "= " + t.num(m.h, 2) + "\u00a0m");
      return out.join("");
    },
  };
})());
