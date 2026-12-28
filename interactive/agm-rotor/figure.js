/* Q2, chapter 7, fig:agm-rotor-levels. A stick with two masses at its ends turns in space. Its lines h l/(4 pi^2 I) stand
   below the axis of the frequency, the measured lines of carbon monoxide above it. Only I = mu r^2 decides. */
phbFigure("agm-rotor", (function () {
  var W = 420, HT = 214, X0 = 92, X1 = 396, TOP = 620, YA = 138, CX = 210, CY = 46;
  var H = 6.62607015e-34, U = 1.66053906660e-27, MEASURED = [115.2712018, 230.538, 345.7959899, 461.0407682, 576.2679305];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s, a) {
    return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>";
  }
  function at(g) { return X0 + (X1 - X0) * g / TOP; }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var mu = v.a * v.b / (v.a + v.b), I = mu * U * Math.pow(v.r * 1e-12, 2), g = H / (4 * Math.PI * Math.PI * I) / 1e9;
      var q = g / MEASURED[0];
      return { mu: mu, inertia: I * 1e46, line: g, say: Math.abs(q - 1) < 0.005 ? "match" : q > 1 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], i, x, s = 1.25;
      var xa = CX - s * v.r * v.b / (v.a + v.b), xb = CX + s * v.r * v.a / (v.a + v.b);
      out.push('<line class="line" stroke-width="3" x1="' + f(xa) + '" y1="' + CY + '" x2="' + f(xb) + '" y2="' + CY + '"/>');
      out.push('<circle class="fill-ink" cx="' + f(xa) + '" cy="' + CY + '" r="' + f(5 * Math.cbrt(v.a)) + '"/>');
      out.push('<circle class="fill-a" cx="' + f(xb) + '" cy="' + CY + '" r="' + f(5 * Math.cbrt(v.b)) + '"/>');
      out.push(ln("ref", CX, CY - 12, CX, CY + 12));
      out.push(tx(CX, CY + 36, t.num(v.r, 1) + " pm"));
      out.push(ln("axis", X0, YA, X1 + 10, YA));
      for (i = 0; i <= 600; i += 100) out.push(ln("tick", at(i), YA - 3, at(i), YA + 3), tx(at(i), HT - 20, i));
      MEASURED.forEach(function (g) { out.push(ln("line", at(g), YA - 30, at(g), YA)); });
      for (i = 1; i * m.line <= TOP && i < 80; i++) out.push(ln("path", at(i * m.line), YA, at(i * m.line), YA + 30));
      out.push(tx(X0 - 14, YA - 12, vi ? "đo được" : "measured", "end"), tx(X0 - 14, YA + 20, vi ? "tính được" : "yours", "end"));
      out.push(tx(X1 + 10, HT - 4, "GHz", "end"));
      return out.join("");
    },
  };
})());
