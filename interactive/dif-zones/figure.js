/* E3, chapter 10, fig:dif-zones. The Fresnel zones of a point P on the axis behind a round hole, and the light at P
   (eq:dif-zone-radii, der:dif-axis, eq:dif-axis), computed, not simulated. Red light of 650 nm, P at L = 1.0 m. The
   input is the number of open zones N_F = b^2 / (lambda L), from 0 to 8 in steps of 0.01, so that whole numbers of
   zones can be set exactly; the radius of the hole b = sqrt(N_F lambda L) is a readout (0 to 2.28 mm). The zone radii
   are rho_n = sqrt(n lambda L): 0.806, 1.140, 1.396 mm and so on.
   The field at P, in units of the open beam E_A and without the common factor e^{-ikL}, is 1 - e^{-i pi N_F}
   (der:dif-axis): a circle of radius 1 about the point 1, starting at 0. Each zone turns it half a turn. The circle is
   drawn ideal, with the obliquity factor K = 1, so the readout agrees with eq:dif-axis, I_P / I_A = 4 sin^2(pi N_F / 2).
   (a) The first eight zones face on, shaded in turn, with the part of the screen outside the hole dark and the edge
   of the hole in the accent colour. (b) The phasor path from 0 to the current point, round the circle as many times
   as needed, with the chord from 0 to the point as an accent arrow. (c) I_P / I_A against N_F from 0 to 8, with a dot
   at the reader's N_F. At the start, N_F = 1 (b = 0.806 mm): one open zone, half a turn, I_P = 4 I_A. */
phbFigure("dif-zones", (function () {
  var W = 400, H = 250, LAML = 650e-9 * 1.0, NMAX = 8;
  var ZX = 100, ZY = 122, ZS = 36;                     // (a): the centre and pixels per mm
  var OX = 300, OY = 76, SC = 44;                      // (b): the point 1 of the circle and the length of E_A
  var PX = [232, 388], PT = 156, PB = 206;             // (c): I_P / I_A from 0 to 4
  var WORDS = {
    en: { zones: "Fresnel zones", pha: "phasor", hole: "hole" },
    vi: { zones: "các đới Fresnel", pha: "phasor", hole: "lỗ" },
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
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) { return { N: clamp(v.N, 0, NMAX) }; }
  function circle(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // a head of an arrow at (x, y), pointing along (ux, uy), in the class c
  function head(c, x, y, ux, uy, L, w) {
    var bx = x - ux * L, by = y - uy * L;
    return '<polygon class="' + c + '" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  // (a) the zones face on, and the screen with its hole
  function zones(v, m, t, w) {
    var out = [], n, rb = m.b * ZS, R = Math.sqrt(NMAX * LAML) * 1e3 * ZS + 8;
    out.push(tx("num", 10, 14, "(a) " + w.zones));
    for (n = NMAX; n >= 1; n--) {
      out.push(circle(n % 2 ? "fill-soft" : "bg", ZX, ZY, Math.sqrt(n * LAML) * 1e3 * ZS));
      out.push(circle("grid", ZX, ZY, Math.sqrt(n * LAML) * 1e3 * ZS));
    }
    // the screen: a square with a round hole of radius b
    var d = "M" + f(ZX - R) + "," + f(ZY - R) + "h" + f(2 * R) + "v" + f(2 * R) + "h" + f(-2 * R) + "z";
    if (rb > 0.3) d += "M" + f(ZX + rb) + "," + f(ZY) + "a" + f(rb) + "," + f(rb) + " 0 1,0 " + f(-2 * rb) + ",0" +
      "a" + f(rb) + "," + f(rb) + " 0 1,0 " + f(2 * rb) + ",0z";
    out.push('<path class="fill-ink" fill-rule="evenodd" style="opacity:.82" d="' + d + '"/>');
    if (rb > 0.3) out.push(circle("path", ZX, ZY, rb, ' style="fill:none"'));
    out.push(tx("num", ZX - 40, ZY + R + 18, it("b") + " = " + t.num(m.b, 3) + " mm"));
    return out.join("");
  }

  // (b) the phasor circle and the chord
  function phasor(v, m, t, w) {
    var out = [], N = v.N, k, pts = [];
    function X(re) { return OX + SC * (re - 1); }
    function Y(im) { return OY - SC * im; }
    out.push(tx("num", 210, 14, "(b) " + w.pha));
    out.push(ln("grid", X(-0.15), OY, X(2.25), OY), circle("grid", OX, OY, SC));
    out.push(circle("dot", OX, OY, 1.8));
    out.push(tx("num", X(-0.1), OY + 13, "0", "end"), tx("num", X(2.1), OY + 13, t.num(2, 0)));
    // the path of 1 - e^{-i pi u} for u from 0 to N, at most a full turn drawn (the rest lies on the same circle)
    var u0 = Math.max(0, N - 2), nn = Math.max(2, Math.ceil((N - u0) * 60));
    for (k = 0; k <= nn; k++) {
      var u = u0 + (N - u0) * k / nn;
      pts.push(f(X(1 - Math.cos(Math.PI * u))) + "," + f(Y(Math.sin(Math.PI * u))));
    }
    out.push('<polyline class="line" style="stroke-width:1.6" points="' + pts.join(" ") + '"/>');
    var ex = X(m.re), ey = Y(m.im), L = SC * Math.sqrt(m.I);
    if (L > 9) {
      var ux = (ex - X(0)) / L, uy = (ey - Y(0)) / L;
      out.push(ln("force", X(0), Y(0), ex - ux * 6, ey - uy * 6), head("fill-a head", ex, ey, ux, uy, 7, 3));
    }
    out.push(circle("dot-a", ex, ey, 2.6));
    out.push(tx("num", 210, 30, "|" + sym("E", "P") + "|/" + sym("E", "A") + " = " + t.num(Math.sqrt(m.I), 2)));
    return out.join("");
  }

  // (c) the light on the axis against N_F
  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k, pts = [];
    function X(q) { return x0 + (x1 - x0) * q / NMAX; }
    function Y(q) { return PB - (PB - PT) * q / 4; }
    out.push(tx("num", 210, PT - 12, "(c) " + sym("I", "P") + "/" + sym("I", "A")));
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(2 * k), x1, Y(2 * k)));
      out.push(tx("num", x0 - 4, Y(2 * k) + 3.5, t.num(2 * k, 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 4));
    for (k = 0; k <= NMAX; k++) {
      out.push(ln("tick", X(k), PB, X(k), PB - (k % 2 ? 2.5 : 4)));
      if (k % 2 === 0) out.push(tx("num", X(k), PB + 13, t.num(k, 0), "middle"));
    }
    out.push(tx("num", (x0 + x1) / 2 - 8, PB + 30, sym("N", "F")));
    for (k = 0; k <= 320; k++) {
      var q = NMAX * k / 320, s = Math.sin(Math.PI * q / 2);
      pts.push(f(X(q)) + "," + f(Y(4 * s * s)));
    }
    out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
    out.push(circle("dot-a", X(v.N), Y(m.I), 3.2));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), N = v.N, s = Math.sin(Math.PI * N / 2), k = Math.round(N);
      var near = Math.abs(N - k) < 0.05 && k >= 1;
      var say = !near ? (N < 1 ? "few" : "between") : k === 1 ? "one" : k === 2 ? "two" : k % 2 ? "odd" : "even";
      return { N: N, NF: N, b: Math.sqrt(N * LAML) * 1e3, I: 4 * s * s, re: 1 - Math.cos(Math.PI * N),
        im: Math.sin(Math.PI * N), k: k, say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + zones(v, m, t, w) +
        phasor(v, m, t, w) + plot(v, m, t, w);
    },
  };
})());
