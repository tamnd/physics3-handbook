/* Q1, chapter 8, fig:bhr-rydberg-mass. The reader sets lgM = log10(M/m_e) from 0 (positronium) to 6. Left: the
   electron and the nucleus circle their centre of mass (cross) at the fixed separation D, on circles of radii
   D M/(m_e + M) and D m_e/(m_e + M). Right, top: the share m_e/M = (lambda_M - lambda_inf)/lambda_inf against M on
   log axes, the line of the still figure, with the reader's dot. Right, bottom: the line n = 3 to 2 in vacuum,
   1/lambda = R_M (1/4 - 1/9) with R_M = R_inf/(1 + m_e/M) (eq:bhr-rm), on a strip from 655.5 to 660.5 nm with the
   mark of a nucleus at rest (656.112 nm); beyond the strip an arrow points to the right. */
phbFigure("reduced-mass", (function () {
  var W = 400, HT = 236, RINF = 10973731.568157, D = 78, CX = 100, CY = 118;
  var P = { x0: 236, x1: 388, y0: 30, y1: 124 }, S = { x0: 236, x1: 388, y: 196, a: 655.5, b: 660.5 };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function lam(M) { return 1e9 * (1 + 1 / M) / (RINF * (1 / 4 - 1 / 9)); }
  function px(lg) { return P.x0 + (P.x1 - P.x0) * lg / 6; }
  function py(ls) { return P.y0 + (P.y1 - P.y0) * (-ls) / 6; }
  function sx(l) { return S.x0 + (S.x1 - S.x0) * (l - S.a) / (S.b - S.a); }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var M = Math.pow(10, v.lgM);
      return { M: M, RM: 1 / (1 + 1 / M), lam: lam(M), say: "rm" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], k;
      var M = m.M, re = D * M / (1 + M), rn = D / (1 + M), ux = Math.cos(0.6), uy = -Math.sin(0.6);
      out.push(circ("muted", CX, CY, re, ' fill="none"'));
      if (rn > 0.6) out.push(circ("muted", CX, CY, rn, ' fill="none"'));
      out.push(ln("axis", CX - 4, CY - 4, CX + 4, CY + 4), ln("axis", CX - 4, CY + 4, CX + 4, CY - 4));
      var ex = CX + re * ux, ey = CY + re * uy, nx = CX - rn * ux, ny = CY - rn * uy;
      out.push('<line class="ref" stroke-dasharray="4 3" x1="' + f(nx) + '" y1="' + f(ny) + '" x2="' + f(ex) +
        '" y2="' + f(ey) + '"/>');
      out.push(circ("dot", nx, ny, 2.6 + 0.9 * v.lgM), circ("dot-a", ex, ey, 2.8));
      out.push(tx("lab a", ex + 6, ey - 5, it("e"), "start"));
      out.push(tx("lab", nx - 8 - 0.9 * v.lgM, ny + 12, it("M"), "end"));
      out.push(tx("lab", CX, CY + D + 16, t.lang === "vi" ? "khối tâm (dấu ×)" : "centre of mass (cross)"));
      out.push(ln("axis", P.x0, P.y1, P.x1, P.y1), ln("axis", P.x0, P.y1, P.x0, P.y0 - 4));
      for (k = 0; k <= 6; k += 2) {
        out.push(ln("tick", px(k), P.y1, px(k), P.y1 + 3),
          tx("num", px(k), P.y1 + 13, k === 0 ? "1" : "10" + '<tspan class="sup" dy="-4">' + k +
            '</tspan><tspan dy="4">\u200b</tspan>'));
        out.push(ln("tick", P.x0 - 3, py(-k), P.x0, py(-k)),
          tx("num", P.x0 - 5, py(-k) + 3.5, k === 0 ? "1" : "10" + '<tspan class="sup" dy="-4">\u2212' + k +
            '</tspan><tspan dy="4">\u200b</tspan>', "end"));
      }
      out.push('<line class="path" x1="' + f(px(0)) + '" y1="' + f(py(0)) + '" x2="' + f(px(6)) + '" y2="' +
        f(py(-6)) + '"/>');
      out.push(circ("dot-a", px(v.lgM), py(-v.lgM), 3.4));
      out.push(tx("lab", P.x1, P.y1 + 26, it("M") + "/" + it("m") + sub("e"), "end"));
      out.push(tx("lab", P.x0 + 6, P.y0 - 8, it("m") + sub("e", "/") + it("M"), "start"));
      out.push(ln("axis", S.x0, S.y, S.x1, S.y));
      for (k = 656; k <= 660; k++) {
        out.push(ln("tick", sx(k), S.y, sx(k), S.y + 3), tx("num", sx(k), S.y + 13, String(k)));
      }
      var l0 = lam(Infinity);
      out.push('<line class="ref" stroke-dasharray="3 2" x1="' + f(sx(l0)) + '" y1="' + f(S.y - 26) + '" x2="' +
        f(sx(l0)) + '" y2="' + f(S.y) + '"/>', tx("num", sx(l0), S.y - 30, "∞"));
      if (m.lam <= S.b) {
        out.push('<rect class="dot-a" x="' + f(sx(m.lam) - 1.2) + '" y="' + f(S.y - 22) + '" width="2.4" height="22"/>');
      } else {
        out.push('<polygon class="dot-a" points="' + f(S.x1) + "," + f(S.y - 16) + " " + f(S.x1 - 9) + "," +
          f(S.y - 21) + " " + f(S.x1 - 9) + "," + f(S.y - 11) + '"/>');
      }
      out.push(tx("lab", (S.x0 + S.x1) / 2, S.y + 28, it("λ") + (t.lang === "vi" ? " (nm) của vạch 3 → 2" :
        " (nm) of the line 3 → 2")));
      return out.join("");
    },
  };
})());
