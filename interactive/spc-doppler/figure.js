/* A1, chapter 5, fig:spc-redshift-comb. Four Balmer lines of hydrogen at rest and shifted by the motion of their
   source, as dark lines on two strips from 400 to 700 nm, as the still program figs/A1/a1-05-redshift-comb.py. The
   rest wavelengths are the air wavelengths of the still (data/Q1/nist-h-lines): H-delta 410.1734, H-gamma 434.0472,
   H-beta 486.135 and H-alpha 656.279 nm; the text rounds H-alpha to 656.28 nm. The colours are WL_COLOUR and darker
   of figs/A1/_a1_05.py. The reader sets the radial velocity v_r from -7000 to +7000 km/s, so that every line stays on
   the strip. By eq:spc-radial-velocity and eq:spc-redshift, z = v_r/c with c = 299 792.458 km/s, and each line moves
   by z lambda_0: to the red for a source that moves away, to the blue for one that comes closer. Thin lines join
   each line at rest to its shifted place, with the shift in nm beside them. A third strip shows H-alpha close up,
   with a scale that grows with the shift, so that the small shifts of stars show too. The model gives z, the shift
   of every line and its shifted wavelength. At the start value, 5995.85 km/s, z = 0.0200000 and the figure is the
   still. */
phbFigure("spc-doppler", (function () {
  var W = 600, H = 300;
  var C_KMS = 299792.458;                                    // km/s (_a1_05.C_KMS)
  var LINES = [656.279, 486.135, 434.0472, 410.1734];        // H-alpha to H-delta, n = 3 to 6, nm in air (NIST)
  var NAMES = ["α", "β", "γ", "δ"];
  var X0 = 96, X1 = 560, TOP = 28, LOW = 100, SH = 30;       // the strips: 400 to 700 nm, tops and height (px)
  var ZY = 194, ZH = 24;                                     // the strip of H-alpha close up
  var ZOOM = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20];   // half widths of the close-up strip (nm)
  function SX(nm) { return X0 + (X1 - X0) * (nm - 400) / 300; }

  function hex2(v) { var s = Math.round(255 * Math.min(1, Math.max(0, v))).toString(16).toUpperCase(); return s.length < 2 ? "0" + s : s; }
  // the colour of a wavelength (_a1_05.spectrum_colour) as r, g, b from 0 to 1
  function rgb(x) {
    if (x < 380 || x > 750) return [0x9C / 255, 0xA3 / 255, 0xAF / 255];
    var r, g, b;
    if (x < 440) { r = (440 - x) / 60; g = 0; b = 1; }
    else if (x < 490) { r = 0; g = (x - 440) / 50; b = 1; }
    else if (x < 510) { r = 0; g = 1; b = (510 - x) / 20; }
    else if (x < 580) { r = (x - 510) / 70; g = 1; b = 0; }
    else if (x < 645) { r = 1; g = (645 - x) / 65; b = 0; }
    else { r = 1; g = 0; b = 0; }
    var k = x < 420 ? 0.3 + 0.7 * (x - 380) / 40 : x > 700 ? 0.3 + 0.7 * (750 - x) / 50 : 1;
    // spectrum_colour rounds to whole steps of 1/255
    return [r, g, b].map(function (c) { return Math.round(255 * Math.min(1, Math.max(0, c * k))) / 255; });
  }
  // WL_COLOUR(nm, light): mixed with white by the share light
  function wl(x, light) {
    return "#" + rgb(x).map(function (c) { return hex2(c + (1 - c) * (light || 0)); }).join("");
  }
  // darker(WL_COLOUR(nm), k): mixed with black by k
  function dark(x, k) { return "#" + rgb(x).map(function (c) { return hex2(c * (1 - k)); }).join(""); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function rect(x, y, w, h, fill) {
    return '<rect x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '" fill="' + fill + '" stroke="none"/>';
  }
  // a strip of continuous spectrum from a to b nm drawn from px0 to px1, in n slices, each a little wider than its step
  function strip(a, b, px0, px1, y, h, n) {
    var s = [], dw = (px1 - px0) / n;
    for (var i = 0; i < n; i++) {
      s.push(rect(px0 + i * dw, y, Math.min(px1 - px0 - i * dw, 1.25 * dw), h, wl(a + (b - a) * (i + 0.5) / n, 0.25)));
    }
    return s.join("");
  }
  // the number of decimals for a shift in nm: three figures below 1 nm, one decimal above
  function dec(x) {
    var a = Math.abs(x);
    return a >= 1 ? 1 : a >= 0.1 ? 2 : a >= 0.01 ? 3 : 4;
  }
  // three significant figures for z
  function zdec(z) { return z === 0 ? 0 : Math.max(0, 2 - Math.floor(Math.log10(Math.abs(z)))); }
  function sgn(x, s) { return x > 0 ? "+" + s : s; }
  // a shift in nm with its decimals, and 0 for no shift
  function shift(t, x, extra) { return x === 0 ? "0" : t.num(x, dec(x) + (extra || 0)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = v.v / C_KMS, d = LINES.map(function (x) { return z * x; });
      return {
        vr: v.v, z: z, d3: d[0], d4: d[1], d5: d[2], d6: d[3],
        l3: LINES[0] * (1 + z), l4: LINES[1] * (1 + z), l5: LINES[2] * (1 + z), l6: LINES[3] * (1 + z),
        say: v.v > 0 ? "red" : v.v < 0 ? "blue" : "rest",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, d = [m.d3, m.d4, m.d5, m.d6];

      // the two strips of the still: at rest (top) and shifted (bottom)
      [[TOP, 0], [LOW, m.z]].forEach(function (r) {
        out.push(strip(400, 700, X0, X1, r[0], SH, 150));
        LINES.forEach(function (x) {
          var s = x * (1 + r[1]);
          var a = Math.max(400, s - 0.7), b = Math.min(700, s + 0.7);
          if (b > a) out.push(rect(SX(a), r[0], SX(b) - SX(a), SH, dark(s, 0.9)));
        });
        out.push('<rect class="muted" x="' + X0 + '" y="' + r[0] + '" width="' + (X1 - X0) + '" height="' + SH + '"/>');
      });
      // the names of the lines over the strip at rest
      for (i = 0; i < 4; i++) out.push(tx("num", SX(LINES[i]), TOP - 5, "H" + NAMES[i]));
      out.push(tx("lab", X0 - 6, TOP + SH / 2 + 4, vi ? "khi đứng yên" : "at rest", "end"));
      out.push(tx("lab", X0 - 6, LOW + SH / 2 + 4, it("z") + " = " + t.num(m.z, zdec(m.z)), "end"));
      // the joins from each line at rest to its shifted place, with the shift beside them
      for (i = 0; i < 4; i++) {
        var p = SX(LINES[i]), q = SX(LINES[i] + d[i]);
        out.push(ln("line", p, TOP + SH, q, LOW, ' style="stroke-width:0.8"'));
        // the label of H-delta goes to the left of its join when it is long, to keep clear of the join of H-gamma
        var s = shift(t, d[i]), left = i === 3 && s.length > 5;
        out.push(tx("num", (p + q) / 2 + (left ? -4 : 4), (TOP + SH + LOW) / 2 + 3, s, left ? "end" : "start"));
      }
      // the wavelength axis under the strips
      var ya = LOW + SH;
      for (var w = 400; w <= 700; w += 50) out.push(ln("tick", SX(w), ya, SX(w), ya + 4), tx("num", SX(w), ya + 15, String(w)));
      out.push(tx("lab", X1, ya + 30, it("λ") + " (nm)", "end"));

      // H-alpha close up: the strip spans the rest place plus and minus hw, the smallest half width that holds the shift
      var hw = ZOOM[ZOOM.length - 1];
      for (i = 0; i < ZOOM.length; i++) if (ZOOM[i] >= 1.3 * Math.abs(m.d3)) { hw = ZOOM[i]; break; }
      var L0 = LINES[0], ZX = function (nm) { return X0 + (X1 - X0) * (nm - L0 + hw) / (2 * hw); };
      out.push(strip(L0 - hw, L0 + hw, X0, X1, ZY, ZH, 40));
      var zs = ZX(L0 + m.d3);
      out.push(rect(zs - 1.5, ZY, 3, ZH, dark(L0 + m.d3, 0.9)));
      out.push('<rect class="muted" x="' + X0 + '" y="' + ZY + '" width="' + (X1 - X0) + '" height="' + ZH + '"/>');
      out.push(ln("ref", ZX(L0), ZY - 4, ZX(L0), ZY + ZH + 4));
      out.push(tx("lab", X0 - 6, ZY + ZH / 2 - 2, "H" + NAMES[0], "end"));
      out.push(tx("num", X0 - 6, ZY + ZH / 2 + 10, vi ? "nhìn gần" : "close up", "end"));
      // the shift of H-alpha as an arrow over the strip, from the rest place to the shifted one
      var r0 = ZX(L0), ay = ZY - 8;
      if (Math.abs(zs - r0) > 8) {
        var u = zs > r0 ? 1 : -1;
        out.push(ln("force", r0, ay, zs - 6 * u, ay, ' style="stroke-width:1.2"'));
        out.push('<polygon class="fill-a" points="' + f(zs) + "," + ay + " " + f(zs - 7 * u) + "," + (ay - 3) + " " + f(zs - 7 * u) +
          "," + (ay + 3) + '"/>');
      }
      var al = Math.abs(zs - r0) > 8 ? (r0 + zs) / 2 : r0;
      out.push(tx("lab a", al, ay - 6, "Δ" + it("λ") + " = " + sgn(m.d3, shift(t, m.d3, 1)) + " nm"));
      // the scale of the close-up, in nm from the rest place
      var yb = ZY + ZH, hd = hw >= 1 ? 0 : hw >= 0.1 ? 1 : 2;
      [-1, 0, 1].forEach(function (k) {
        out.push(ln("tick", ZX(L0 + k * hw), yb, ZX(L0 + k * hw), yb + 4));
        out.push(tx("num", ZX(L0 + k * hw), yb + 15, k === 0 ? (vi ? "656,279 khi đứng yên" : "656.279 at rest") :
          sgn(k, t.num(k * hw, hd))));
      });
      out.push(tx("lab", X1, yb + 30, it("λ") + " − " + it("λ") + sub("0") + " (nm)", "end"));

      // the speed and the direction of the shift
      var vs = sgn(v.v, t.num(v.v, 2)), words = {
        red: vi ? "nguồn ra xa: mọi vạch lệch về phía đỏ" : "the source moves away: every line moves to the red",
        blue: vi ? "nguồn lại gần: mọi vạch lệch về phía lam" : "the source comes closer: every line moves to the blue",
        rest: vi ? "không chuyển động dọc đường ngắm: không lệch" : "no motion along the line of sight: no shift",
      }[m.say];
      out.push(tx("lab a", X0, H - 10, it("v") + sub("r") + " = " + vs + " km/s", "start"));
      out.push(tx("lab", X1, H - 10, words, "end"));
      return out.join("");
    },
  };
})());
