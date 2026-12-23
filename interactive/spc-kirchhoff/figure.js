/* A1, chapter 5, fig:spc-kirchhoff-cases. Kirchhoff's laws of spectra, a sketch not to scale. On the right the three
   strips of figs/A1/a1-05-kirchhoff-cases.py, from 380 to 700 nm: the continuous spectrum, the bright lines of a thin
   gas on a pale strip, and the dark lines of the same gas in the continuous spectrum. The gas is hydrogen, and its
   lines are the four visible Balmer lines in air of the NIST ASD (data/Q1/nist-h-lines): 656.279, 486.135, 434.0472
   and 410.1734 nm, the lines of the still. The colours are spectrum_colour of figs/A1/_a1_05.py. On the left is the
   scene of exr:spc-kirchhoff-cloud: a hot dense body, and in front of its lower half a cloud of cooler thin gas that
   reaches below it, with dark sky behind. The reader moves the eye up and down; it looks to the left along a
   horizontal line of sight. The height runs from 0 (the bottom of the cloud) to 10. The line meets the body from 5
   to 11 and the cloud from -0.5 to 8, so the eye sees only the cloud below 5 (an emission spectrum, the second law),
   the body through the cloud from 5 to 8 (an absorption spectrum, the third law), and only the body above 8 (a
   continuous spectrum, the first law). A line that grazes an edge counts as a miss. The strip of what the eye sees is
   framed, and the other two are faded. At the start value, 6.5, the eye looks at the body through the gas, and the
   three strips are those of the still. */
phbFigure("spc-kirchhoff", (function () {
  var W = 600, H = 300;
  var LINES = [656.279, 486.135, 434.0472, 410.1734];   // H-alpha to H-delta, n = 3 to 6, nm in air (NIST)
  var LAMP = { x: 62, h: 8, r: 48 }, CLOUD = { x: 170, h: 3.75, rx: 50, ry: 68 }, EYE = 284;
  var SX0 = 330, SX1 = 590, SH = 30, ROWS = [52, 127, 202]; // the strips: 380 to 700 nm, height, tops (px)
  function Y(h) { return 244 - 16 * h; }                    // the height of the eye on the page
  function SX(nm) { return SX0 + (SX1 - SX0) * (nm - 380) / 320; }

  function hex2(v) { var s = Math.round(255 * Math.min(1, Math.max(0, v))).toString(16).toUpperCase(); return s.length < 2 ? "0" + s : s; }
  // the colour of a wavelength (_a1_05.spectrum_colour)
  function wlColour(x) {
    if (x < 380 || x > 750) return "#9CA3AF";
    var r, g, b;
    if (x < 440) { r = (440 - x) / 60; g = 0; b = 1; }
    else if (x < 490) { r = 0; g = (x - 440) / 50; b = 1; }
    else if (x < 510) { r = 0; g = 1; b = (510 - x) / 20; }
    else if (x < 580) { r = (x - 510) / 70; g = 1; b = 0; }
    else if (x < 645) { r = 1; g = (645 - x) / 65; b = 0; }
    else { r = 1; g = 0; b = 0; }
    var k = x < 420 ? 0.3 + 0.7 * (x - 380) / 40 : x > 700 ? 0.3 + 0.7 * (750 - x) / 50 : 1;
    return "#" + hex2(r * k) + hex2(g * k) + hex2(b * k);
  }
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
  function rect(x, y, w, h, fill) {
    return '<rect x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '" fill="' + fill + '" stroke="none"/>';
  }
  // the continuous spectrum from 380 to 700 nm in slices of 1 nm, each a little wider than its step
  function continuous(y) {
    var s = [];
    for (var nm = 380; nm < 700; nm++) s.push(rect(SX(nm), y, Math.min(SX(nm + 1.4), SX1) - SX(nm), SH, wlColour(nm + 0.5)));
    return s.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lamp = Math.abs(v.h - LAMP.h) < LAMP.r / 16, cloud = Math.abs(v.h - CLOUD.h) < CLOUD.ry / 16;
      return {
        lamp: lamp ? 1 : 0, cloud: cloud ? 1 : 0, l3: LINES[0], l4: LINES[1], l5: LINES[2], l6: LINES[3],
        say: lamp ? (cloud ? "absorption" : "continuous") : "emission",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, ye = Y(v.h), seen = { continuous: 0, emission: 1, absorption: 2 }[m.say];

      // the hot dense body, with rays
      var ly = Y(LAMP.h);
      for (i = 0; i < 12; i++) {
        var a = i * Math.PI / 6 + Math.PI / 12, c = Math.cos(a), s = Math.sin(a);
        out.push(ln("force", LAMP.x + (LAMP.r + 4) * c, ly + (LAMP.r + 4) * s, LAMP.x + (LAMP.r + 10) * c, ly + (LAMP.r + 10) * s,
          ' style="stroke-width:1.4"'));
      }
      out.push('<circle class="fill-a" cx="' + LAMP.x + '" cy="' + f(ly) + '" r="' + LAMP.r + '"/>');
      out.push(tx("lab", LAMP.x, ly - LAMP.r - 18, vi ? "vật nóng và đặc" : "hot dense body"));
      // the cooler thin gas, with a few dots of gas
      var cy = Y(CLOUD.h);
      out.push('<ellipse cx="' + CLOUD.x + '" cy="' + f(cy) + '" rx="' + CLOUD.rx + '" ry="' + CLOUD.ry +
        '" fill="#E5E7EB" fill-opacity="0.85" stroke="#6b6b6b" stroke-width="0.8"/>');
      [[-28, -40], [12, -30], [-10, -8], [24, 6], [-30, 22], [6, 30], [30, -12], [-6, 50]].forEach(function (d) {
        out.push('<circle class="dot" cx="' + (CLOUD.x + d[0]) + '" cy="' + f(cy + d[1]) + '" r="1.6"/>');
      });
      out.push(tx("lab", CLOUD.x, cy + CLOUD.ry + 16, vi ? "khí loãng nguội hơn" : "cooler thin gas"));

      // the line of sight, from the eye to the body or to the dark sky
      var xe = 8;
      if (m.lamp) xe = LAMP.x + Math.sqrt(LAMP.r * LAMP.r - (ye - ly) * (ye - ly));
      out.push(ln("path", EYE - 12, ye, xe, ye, ' style="stroke-width:1.4;stroke-dasharray:5 3"'));
      if (!m.lamp) out.push(tx("lab", 8, ye - 6, vi ? "bầu trời tối" : "dark sky", "start"));
      // the eye, looking to the left
      out.push('<path class="body" d="M' + (EYE - 10) + "," + f(ye) + " Q" + EYE + "," + f(ye - 9) + " " + (EYE + 10) + "," +
        f(ye) + " Q" + EYE + "," + f(ye + 9) + " " + (EYE - 10) + "," + f(ye) + 'Z" style="stroke-width:1.2"/>');
      out.push('<circle class="dot" cx="' + (EYE - 4) + '" cy="' + f(ye) + '" r="3"/>');
      // an arrow from the eye to the strip that it sees
      var sy = ROWS[seen] + SH / 2, ax = SX0 - 6, dx = ax - (EYE + 13), dy = sy - ye, d = Math.sqrt(dx * dx + dy * dy);
      var ux = dx / d, uy = dy / d;
      out.push(ln("force", EYE + 13, ye, ax - 6 * ux, sy - 6 * uy, ' style="stroke-width:1.2"'));
      out.push('<polygon class="fill-a" points="' + f(ax) + "," + f(sy) + " " + f(ax - 7 * ux - 3 * uy) + "," + f(sy - 7 * uy + 3 * ux) +
        " " + f(ax - 7 * ux + 3 * uy) + "," + f(sy - 7 * uy - 3 * ux) + '"/>');

      // the three strips of the still; the one that the eye sees is framed, the others faded
      var names = vi ? ["quang phổ liên tục", "vạch sáng", "vạch tối"] : ["continuous spectrum", "bright lines", "dark lines"];
      for (var r = 0; r < 3; r++) {
        var y = ROWS[r], g = ['<g opacity="' + (r === seen ? 1 : 0.3) + '">'];
        if (r === 1) {
          g.push(rect(SX0, y, SX1 - SX0, SH, "#EDEDED"));
          LINES.forEach(function (w) { g.push(rect(SX(w) - 1.4, y, 2.8, SH, wlColour(w))); });
        } else {
          g.push(continuous(y));
          if (r === 2) LINES.forEach(function (w) { g.push(rect(SX(w) - 1.1, y, 2.2, SH, "#1a1a1a")); });
        }
        g.push('<rect class="muted" x="' + SX0 + '" y="' + y + '" width="' + (SX1 - SX0) + '" height="' + SH + '"/>');
        g.push(tx(r === seen ? "lab a" : "lab", SX0 + 2, y - 6, names[r], "start"), "</g>");
        out.push(g.join(""));
        if (r === seen) {
          out.push('<rect x="' + (SX0 - 2) + '" y="' + (y - 2) + '" width="' + (SX1 - SX0 + 4) + '" height="' + (SH + 4) +
            '" fill="none" stroke="#a1381b" stroke-width="2"/>');
        }
      }
      // the wavelength axis under the strips
      var ya = ROWS[2] + SH + 6;
      out.push(ln("axis", SX0, ya, SX1, ya));
      for (var w = 400; w <= 700; w += 50) out.push(ln("tick", SX(w), ya, SX(w), ya + 4), tx("num", SX(w), ya + 15, String(w)));
      out.push(tx("lab", SX1, ya + 30, it("λ") + " (nm)", "end"));

      // what the eye sees, and the note on the scale
      var what = {
        continuous: vi ? "mắt thấy một quang phổ liên tục" : "the eye sees a continuous spectrum",
        emission: vi ? "mắt thấy một quang phổ phát xạ" : "the eye sees an emission spectrum",
        absorption: vi ? "mắt thấy một quang phổ hấp thụ" : "the eye sees an absorption spectrum",
      }[m.say];
      out.push(tx("lab a", SX0, H - 10, what, "start"));
      out.push(tx("num", 8, H - 10, vi ? "không theo tỉ lệ" : "not to scale", "start"));
      return out.join("");
    },
  };
})());
