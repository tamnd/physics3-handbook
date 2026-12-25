/* E3, chapter 7, fig:ifr-count. The count of fringes in a Michelson interferometer (eq:ifr-michelson-path,
   eq:ifr-rings, eq:ifr-count), computed, not simulated. Two equal beams of irradiance I_1 meet at the angle theta
   to the axis with the path difference 2 d cos theta, so (eq:ifr-two-beam)
     I = 2 I_1 (1 + cos(4 pi d cos theta / lambda)),   largest value 4 I_1,
   with d = d0 + x: d0 = 158 x 316.4 nm = 49 991.2 nm, so that the centre is bright for 632.8 nm at x = 0, and x
   the move of M2 set by the reader. d0 stays fixed in nm when the reader sets another wavelength. The count is
   N = 2 x / lambda, the move in half wavelengths, and the centre has I / 4 I_1 = (1 + cos(4 pi d / lambda)) / 2,
   which is cos^2(2 pi x / lambda) for 632.8 nm.
   (a) The rings on the screen over theta <= 0.30 rad, radius proportional to theta, in grey from black (I = 0) to
   white (I = 4 I_1), gamma encoded as grey() in figs/E3/_e3_07.py, with the counter below. (b) The irradiance at
   the centre against x from 0 to 2000 nm, with a dot at the reader's x; above it the mirror M2 on its track, with
   a tick at each half wavelength of move. At the start values, x = 0 and lambda = 632.8 nm, (a) is the still
   picture e3-07-count (a) at x = 0. */
phbFigure("ifr-michelson", (function () {
  var W = 400, H = 250;
  var D0 = 158 * 316.4, TH = 0.30, XM = 2000;           // the start distance (nm), the field of view (rad), the end of x
  var CX = 105, CY = 130, RR = 88, NS = 500;            // the rings: centre, radius (pixels), stops of the gradient
  var PX = [222, 384], PT = 62, PB = 196, TY = 36;      // the plot of (b), and the track of the mirror
  var WORDS = {
    en: { nm: "nm", centre: "at the centre" },
    vi: { nm: "nm", centre: "ở tâm" },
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
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function grey(v) {
    v = Math.min(1, Math.max(0, v));
    var e = v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055;
    var h = Math.round(255 * e).toString(16).toUpperCase();
    if (h.length < 2) h = "0" + h;
    return "#" + h + h + h;
  }
  // the irradiance as a fraction of its largest value 4 I_1, at the angle th, for the distance d and wavelength lam
  function frac(th, d, lam) { return (1 + Math.cos(4 * Math.PI * d * Math.cos(th) / lam)) / 2; }
  function inputs(v) { return { x: clamp(v.x, 0, XM), lam: clamp(v.lam, 400, 700) }; }

  // (a) the rings: a radial gradient with NS + 1 stops from the centre (theta = 0) to the edge (theta = TH)
  function rings(v, m, t, w) {
    var out = [], d = D0 + v.x, k;
    out.push(tx("lab", 12, 14, "(a) " + it("λ") + " = " + t.num(v.lam, 1) + " " + w.nm + ",  " + it("x") + " = " +
      t.num(v.x, 0) + " " + w.nm));
    out.push('<defs><radialGradient id="ifr-michelson-g" gradientUnits="userSpaceOnUse" cx="' + CX + '" cy="' + CY +
      '" r="' + RR + '">');
    for (k = 0; k <= NS; k++) {
      out.push('<stop offset="' + (k / NS).toFixed(4) + '" stop-color="' + grey(frac(TH * k / NS, d, v.lam)) + '"/>');
    }
    out.push("</radialGradient></defs>");
    out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + RR +
      '" style="fill:url(#ifr-michelson-g);stroke:var(--ink-2, #404040);stroke-width:.9"/>');
    out.push(tx("lab", CX, CY + RR + 20, it("N") + " = 2" + it("x") + "/" + it("λ") + " = " + t.num(m.N, 2), "middle"));
    return out.join("");
  }

  // (b) the irradiance at the centre against x, and the mirror on its track
  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], n = 400, k;
    function X(q) { return x0 + (x1 - x0) * q / XM; }
    function Y(y) { return PB - (PB - PT) * y; }
    out.push(tx("lab", x0 - 30, 14, "(b) " + it("I") + "/" + sym("I", "max") + " " + w.centre));
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 2), x1, Y(k / 2)));
      out.push(tx("num", x0 - 4, Y(k / 2) + 3.5, k === 1 ? t.num(0.5, 1) : String(k / 2), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = 0; k <= XM; k += 500) {
      out.push(ln("tick", X(k), PB, X(k), PB - 4), tx("num", X(k), PB + 13, String(k), "middle"));
    }
    out.push(tx("lab", (x0 + x1) / 2 - 16, PB + 30, it("x") + " (" + w.nm + ")"));
    var pts = [];
    for (k = 0; k <= n; k++) {
      var q = XM * k / n;
      pts.push(f(X(q)) + "," + f(Y(frac(0, D0 + q, v.lam))));
    }
    out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
    // the track of M2, with a tick at each half wavelength of move (N = 1, 2, 3, ...)
    out.push(ln("muted", X(0), TY, X(XM), TY));
    for (k = 0; k * v.lam / 2 <= XM + 1e-9; k++) out.push(ln("tick", X(k * v.lam / 2), TY - 3, X(k * v.lam / 2), TY + 3));
    var xm = X(v.x), hatch = [];
    for (k = 0; k < 4; k++) hatch.push(ln("muted", xm + 1.5, TY - 8 + 5 * k, xm + 5, TY - 11 + 5 * k));
    out.push(ln("ref", xm, TY + 10, xm, Y(m.Ic)));
    out.push(hatch.join(""), ln("line", xm, TY - 10, xm, TY + 10, ' style="stroke-width:3"'));
    out.push(xm > x1 - 30 ? tx("lab", xm - 8, TY - 2, "M2", "end") : tx("lab", xm + 8, TY - 2, "M2"));
    out.push('<circle class="dot-a" cx="' + f(xm) + '" cy="' + f(Y(m.Ic)) + '" r="3"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), Ic = frac(0, D0 + v.x, v.lam);
      var say = Ic >= 0.95 ? "bright" : Ic <= 0.05 ? "dark" : "between";
      return { N: 2 * v.x / v.lam, Ic: Ic, x: v.x, say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + rings(v, m, t, w) +
        plot(v, m, t, w);
    },
  };
})());
