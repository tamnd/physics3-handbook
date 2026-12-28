/* E3, chapter 9, fig:fpi-airy. The Airy transmission of two mirrors that absorb nothing (der:fpi-airy,
   eq:fpi-airy-lossless), and the phasor spiral of the beams that leave (fig:fpi-phasors), computed, not simulated.
   The reader sets the reflectance R of each mirror, from 0.04 to 0.99, and the phase delta of one round trip, from
   -360 to 720 degrees. The beams that leave have the fields T E_0 (R e^{i delta})^k with T = 1 - R, so their sum is
     E_t / E_0 = T / (1 - R e^{i delta}),   |E_t| / E_0 = T / sqrt(1 - 2 R cos delta + R^2),
   and the transmission is I_t / I_0 = 1 / (1 + F sin^2(delta/2)) with F = 4 R / (1 - R)^2 (eq:fpi-airy-lossless),
   the square of |E_t| / E_0. The readout gives F, the width eps = 4 / sqrt(F) of a peak at half height
   (eq:fpi-width), the finesse pi sqrt(R) / (1 - R) (eq:fpi-finesse), the transmission and the length of the sum. The
   sentence says "ripple" for F < 10 (R below 0.54, where the width formula fails), "peak" for T >= 1/2 (within half a
   width of a peak) and "dark" for T < 1/2.
   (a) I_t / I_0 against delta from -360 to 720 degrees: thin grey curves for R = 0.04 and 0.50 (F = 0.17 and 8.0),
   the curve of the reader's R thick, and a dot at the reader's delta. (b) The phasors tip to tail, in units of E_0:
   the k-th ends at T (1 - x^k) / (1 - x) with x = R e^{i delta}, drawn until the rest of the chain is shorter than
   half a pixel, and the sum from the start to the end of the chain in the accent colour. At the start values,
   R = 0.90 and delta = 20 degrees, F = 360 and eps = 0.21 rad, as in the still picture e3-09-airy, and the spiral
   curls round more than once. */
phbFigure("fpi-airy", (function () {
  var W = 400, H = 250, DLO = -360, DHI = 720;
  var PA = [34, 236], PT = 40, PB = 196;               // the plot of (a): I_t / I_0 from 0 to 1
  var OX = 270, OY = 116, SC = 112;                    // (b): the start of the chain and the length of E_0
  var FAINT = [0.04, 0.5];
  var WORDS = {
    en: { and: "and", pha: "phasors", ph: "phase" },
    vi: { and: "và", pha: "các phasor", ph: "pha" },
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
  function inputs(v) { return { R: clamp(v.R, 0.04, 0.99), d: clamp(v.d, DLO, DHI) }; }
  function coef(R) { return 4 * R / Math.pow(1 - R, 2); }
  function airy(d, R) { var s = Math.sin(d * Math.PI / 360); return 1 / (1 + coef(R) * s * s); }
  // a head of an arrow at (x, y), pointing along (ux, uy), in the class c ("fill-ink head" or "force head")
  function head(c, x, y, ux, uy, L, w) {
    var bx = x - ux * L, by = y - uy * L;
    return '<polygon class="' + c + '" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  // the samples of delta for a curve: every degree, and finer near the peaks when they are narrow
  function samples(R) {
    var e = 4 / Math.sqrt(coef(R)) * 180 / Math.PI, h = clamp(e / 10, 0.05, 1), out = [], d = DLO;
    while (d < DHI) {
      out.push(d);
      var m = Math.abs(d - 360 * Math.round(d / 360));
      d += h < 1 && m < 4 * e ? h : 1;
    }
    out.push(DHI);
    return out;
  }

  // (a) the Airy transmission against delta
  function plot(v, m, t, w) {
    var out = [], x0 = PA[0], x1 = PA[1], k;
    function X(q) { return x0 + (x1 - x0) * (q - DLO) / (DHI - DLO); }
    function Y(y) { return PB - (PB - PT) * y; }
    function curve(R, c) {
      var p = samples(R).map(function (q) { return f(X(q)) + "," + f(Y(airy(q, R))); });
      return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
    }
    out.push(tx("num", 10, 14, "(a) " + sym("I", "t") + "/" + sym("I", "0")));
    // the key: thin lines for R = 0.04 and 0.50, a thick one for the reader's R
    out.push(ln("muted", x0, 24.5, x0 + 14, 24.5), tx("num", x0 + 18, 28, it("R") + " = " + t.num(FAINT[0], 2) +
      " " + w.and + " " + t.num(FAINT[1], 2)));
    out.push(ln("path", x0 + 112, 24.5, x0 + 126, 24.5), tx("num", x0 + 130, 28, it("R") + " = " + t.num(v.R, 2)));
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 2), x1, Y(k / 2)));
      out.push(tx("num", x0 - 4, Y(k / 2) + 3.5, t.num(k / 2, k === 1 ? 1 : 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = DLO; k <= DHI; k += 90) {
      out.push(ln("tick", X(k), PB, X(k), PB - (k % 180 ? 2.5 : 4)));
      if (k % 180 === 0) out.push(tx("num", X(k), PB + 13, t.num(k, 0), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("num", (x0 + x1) / 2 - (t.lang === "vi" ? 16 : 22), PB + 30, w.ph + " " + it("δ") + " (°)"));
    FAINT.forEach(function (R) { out.push(curve(R, "muted")); });
    out.push(curve(v.R, "path"));
    out.push(ln("ref", X(v.d), PT, X(v.d), PB));
    out.push('<circle class="dot-a" cx="' + f(X(v.d)) + '" cy="' + f(Y(m.T)) + '" r="3.5"/>');
    return out.join("");
  }

  // (b) the phasors of the beams, tip to tail, and their sum
  function spiral(v, m, t, w) {
    var out = [], R = v.R, T = 1 - R, a = v.d * Math.PI / 180, k;
    function X(q) { return OX + SC * q; }
    function Y(q) { return OY - SC * q; }
    out.push(tx("num", 252, 14, "(b) " + w.pha));
    out.push(ln("grid", X(-0.06), OY, X(1.06), OY), ln("grid", X(0), OY - SC * 0.56, X(0), OY + SC * 0.56));
    out.push(ln("axis", X(-0.06), PB, X(1.06), PB));
    for (k = 0; k <= 4; k++) {
      out.push(ln("tick", X(k / 4), PB, X(k / 4), PB - (k % 2 ? 2.5 : 4)));
      if (k % 2 === 0) out.push(tx("num", X(k / 4), PB + 13, t.num(k / 4, k === 2 ? 1 : 0), "middle"));
    }
    out.push(tx("num", X(0.5) - 34, PB + 30, "|" + sym("E", "t") + "|/" + sym("E", "0") + " = " + t.num(m.E, 2)));
    // the chain: the k-th phasor has the length T R^k and the angle k delta; stop when what is left of the chain,
    // |E_t| R^k / E_0, is below half a pixel
    var px = 0, py = 0, pts = [f(X(0)) + "," + f(Y(0))], heads = [];
    for (k = 0; k < 2000 && m.E * Math.pow(R, k) * SC > 0.5; k++) {
      var L = T * Math.pow(R, k), qx = px + L * Math.cos(k * a), qy = py + L * Math.sin(k * a);
      pts.push(f(X(qx)) + "," + f(Y(qy)));
      if (L * SC >= 9) heads.push(head("fill-ink head", X(qx), Y(qy), Math.cos(k * a), -Math.sin(k * a), 5, 2.2));
      px = qx; py = qy;
    }
    out.push('<polyline class="line" style="stroke-width:.9" points="' + pts.join(" ") + '"/>');
    out.push(heads.join(""));
    // the sum, from the start of the chain to its end
    var sx = m.E * Math.cos(m.phi), sy = m.E * Math.sin(m.phi), Ls = m.E * SC;
    if (Ls > 8) {
      var ux = Math.cos(m.phi), uy = -Math.sin(m.phi);
      out.push(ln("force", X(0), Y(0), X(sx) - ux * 6, Y(sy) - uy * 6));
      out.push(head("force head", X(sx), Y(sy), ux, uy, 7, 3));
    } else {
      out.push('<circle class="dot-a" cx="' + f(X(sx)) + '" cy="' + f(Y(sy)) + '" r="2.5"/>');
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), R = v.R, a = v.d * Math.PI / 180, F = coef(R);
      var T = airy(v.d, R), E = (1 - R) / Math.sqrt(1 - 2 * R * Math.cos(a) + R * R);
      // the angle of the sum T / (1 - R e^{i delta}): minus the angle of 1 - R e^{i delta}
      var phi = Math.atan2(R * Math.sin(a), 1 - R * Math.cos(a));
      var say = F < 10 ? "ripple" : T >= 0.5 ? "peak" : "dark";
      return { R: R, d: v.d, F: F, eps: 4 / Math.sqrt(F), fin: Math.PI * Math.sqrt(R) / (1 - R), T: T, E: E,
        phi: phi, Tmin: 1 / (1 + F), nb: Math.round(1 / (1 - R)), say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + plot(v, m, t, w) +
        spiral(v, m, t, w);
    },
  };
})());
