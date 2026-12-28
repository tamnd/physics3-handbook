/* E3, chapter 10, fig:dif-slit-phasors. The phasors of the strips of one slit and the single-slit pattern
   (eq:dif-slit), computed, not simulated. Red light of 650 nm, a wall at L = 2.0 m. The reader sets the width a of
   the slit (0.02 to 0.30 mm) and the place y on the wall (-40 to 40 mm). The angle is tan(theta) = y / L and
   beta = pi a sin(theta) / lambda. The sum of the phasors has the length E / E_0 = sin(beta) / beta (signed: it
   points backwards between beta = pi and 2 pi), and I / I_0 is its square. The width of the central band is
   W = 2 lambda L / a (eq:dif-band-width, small angles), and the first zero lies at y_1 = L tan(asin(lambda / a))
   (eq:dif-slit-zeros with m = 1), which is W / 2 to a few parts in 10^5.
   (a) The chain of N = 20 phasors, tip to tail. Its length is fixed: it is E_0, the field straight ahead of the
   current slit, as in the still figure e3-10-slit-phasors. So a wider slit does not give a longer chain here; it
   gives a chain that curls more at the same y. The chain bends through 2 beta in all. Its 20 phasors are drawn as
   equal chords of the arc of length E_0, so the end of the chain lies where the integral puts it, and the sum,
   from the start of the chain to its end, has the length sin(beta) / beta exactly. The chain is placed with its
   middle fixed; it then stays within half of E_0 of that point, above it. For negative beta (y below the centre)
   the chain is drawn as for |beta|, its mirror image. A thin line below shows the length E_0.
   (b) I / I_0 against y from -40 to 40 mm, with a dot at the reader's y and an arrow over the central band when
   both of its edges lie on the plot. At the start values, a = 0.10 mm and y = 6.5 mm, beta = 0.500 pi and the sum
   is 0.637 E_0, as in panel (a) of the still figure. */
phbFigure("dif-slit", (function () {
  var W = 400, H = 250, LAM = 650e-9, LW = 2.0, N = 20, YR = 40;
  var CX = 100, CY = 136, SC = 170;                    // (a): the middle of the chain and the length of E_0
  var PX = [222, 390], PT = 34, PB = 196, YM = 1.25;   // (b): I / I_0 from 0 to YM
  var WORDS = {
    en: { pha: "phasors", y: "on the wall" },
    vi: { pha: "các phasor", y: "trên tường" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function neg(s) { return String(s).replace("-", "\u2212"); }   // a true minus sign
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) { return { a: clamp(v.a, 0.02, 0.3), y: clamp(v.y, -YR, YR) }; }
  function sinc(b) { return b === 0 ? 1 : Math.sin(b) / b; }
  // beta at the place y (mm) on the wall behind a slit of width a (mm)
  function beta(a, y) { return Math.PI * a * 1e-3 * Math.sin(Math.atan(y * 1e-3 / LW)) / LAM; }
  // a head of an arrow at (x, y), pointing along (ux, uy), in the class c
  function head(c, x, y, ux, uy, L, w) {
    var bx = x - ux * L, by = y - uy * L;
    return '<polygon class="' + c + '" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  // (a) the chain of phasors and its sum
  function chain(v, m, t, w) {
    var out = [], b = Math.abs(m.bp) * Math.PI, k, pts = [], heads = [];   // the chain for -beta is the mirror image
    // the point at the fraction q of the chain, from its middle, in units of E_0 (y upwards): the integral of
    // e^{i 2 beta u} from 0 to q - 1/2
    function P(q) {
      var u = q - 0.5;
      if (Math.abs(b) < 1e-9) return [u, 0];
      return [Math.sin(2 * b * u) / (2 * b), (1 - Math.cos(2 * b * u)) / (2 * b)];
    }
    function X(p) { return CX + SC * p[0]; }
    function Y(p) { return CY - SC * p[1]; }
    out.push(tx("num", 10, 14, "(a) " + w.pha));
    // the length E_0, straight
    out.push(ln("grid", CX - SC / 2, CY + 12, CX + SC / 2, CY + 12), ln("grid", CX - SC / 2, CY + 9, CX - SC / 2, CY + 15),
      ln("grid", CX + SC / 2, CY + 9, CX + SC / 2, CY + 15));
    out.push(tx("num", CX, CY + 26, sym("E", "0"), "middle"));
    for (k = 0; k <= N; k++) {
      var p = P(k / N);
      pts.push(f(X(p)) + "," + f(Y(p)));
      if (k > 0) {
        var o = P((k - 1) / N), dx = X(p) - X(o), dy = Y(p) - Y(o), d = Math.sqrt(dx * dx + dy * dy);
        if (d >= 7) heads.push(head("fill-ink head", X(p), Y(p), dx / d, dy / d, 4, 1.8));
      }
    }
    out.push('<polyline class="line" style="stroke-width:.9" points="' + pts.join(" ") + '"/>');
    out.push(heads.join(""));
    // the sum, from the start of the chain to its end
    var s0 = P(0), s1 = P(1), L = SC * Math.abs(m.S);
    if (L > 9) {
      var ux = m.S > 0 ? 1 : -1;
      out.push(ln("force", X(s0), Y(s0), X(s1) - ux * 6, Y(s1)));
      out.push(head("fill-a head", X(s1), Y(s1), ux, 0, 7, 3));
    } else {
      out.push('<circle class="dot-a" cx="' + f(X(s1)) + '" cy="' + f(Y(s1)) + '" r="2.5"/>');
    }
    out.push(tx("num", 20, PB - 4, it("β") + "/π = " + neg(t.num(m.bp, 2))));
    out.push(tx("num", 20, PB + 13, it("E") + "/" + sym("E", "0") + " = sin " + it("β") + "/" + it("β") + " = " +
      neg(t.num(m.S, 3))));
    return out.join("");
  }

  // (b) the pattern on the wall
  function pattern(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k, pts = [];
    function X(y) { return x0 + (x1 - x0) * (y + YR) / (2 * YR); }
    function Y(q) { return PB - (PB - PT) * q / YM; }
    out.push(tx("num", 210, 14, "(b) " + it("I") + "/" + sym("I", "0")));
    out.push(tx("num", x1 - 62, 14, it("a") + " = " + t.num(v.a, 2) + " mm"));
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 2), x1, Y(k / 2)));
      out.push(tx("num", x0 - 4, Y(k / 2) + 3.5, t.num(k / 2, k === 1 ? 1 : 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = -YR; k <= YR; k += 10) {
      out.push(ln("tick", X(k), PB, X(k), PB - (k % 20 ? 2.5 : 4)));
      if (k % 20 === 0) out.push(tx("num", X(k), PB + 13, neg(t.num(k, 0)), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("num", (x0 + x1) / 2 - (t.lang === "vi" ? 34 : 38), PB + 30, it("y") + " " + w.y + " (mm)"));
    for (k = 0; k <= 800; k++) {
      var y = -YR + 2 * YR * k / 800, s = sinc(beta(v.a, y));
      pts.push(f(X(y)) + "," + f(Y(s * s)));
    }
    out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
    // the central band, from one first zero to the other
    if (m.y1 !== null && m.y1 <= YR) {
      var xa = X(-m.y1), xb = X(m.y1), yd = Y(1.1);
      out.push(ln("grid", xa, yd - 4, xa, PB), ln("grid", xb, yd - 4, xb, PB));
      out.push(ln("line", xa + 5, yd, xb - 5, yd));
      out.push(head("fill-ink head", xa, yd, -1, 0, 5, 2.2), head("fill-ink head", xb, yd, 1, 0, 5, 2.2));
      out.push(tx("num", (xa + xb) / 2 + 4, yd - 6, it("W") + " = " + t.num(m.W, 1) + " mm",
        xb - xa > 70 ? "middle" : "start"));
    }
    out.push(ln("ref", X(v.y), Y(0), X(v.y), Y(1)));
    out.push('<circle class="dot-a" cx="' + f(X(v.y)) + '" cy="' + f(Y(m.I)) + '" r="3.5"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), b = beta(v.a, v.y), S = sinc(b), bp = b / Math.PI, ab = Math.abs(bp);
      var k = Math.round(ab), r = LAM / (v.a * 1e-3);
      var say = ab < 0.005 ? "centre" : ab < 0.97 ? "band" : Math.abs(ab - k) < 0.03 ? (k === 1 ? "zero" : "zeros") : ab < 2 ? "side" : "far";
      return { a: v.a, y: v.y, bp: bp, S: S, I: S * S, W: 2 * LAM * LW / (v.a * 1e-3) * 1e3,
        y1: r < 1 ? LW * Math.tan(Math.asin(r)) * 1e3 : null, k: say === "far" ? Math.floor(ab) : k, say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + chain(v, m, t, w) +
        pattern(v, m, t, w);
    },
  };
})());
