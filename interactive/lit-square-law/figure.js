/* E3, chapter 1, fig:lit-square-law. What a square-law detector sees. Red light of 650 nm, nu = c/lambda = 461 THz,
   over four periods, 8.67 fs, as in the still picture, figs/E3/e3-01-square-law.py: (a) the field E/E0 =
   cos(2 pi nu t); (b) its square and its mean 1/2 (dashed); (c) the square of a wave of the amplitude A E0 (A = 1/2 in
   the still picture), with its mean A^2/2. The detector reports the mean of E^2 over the last tau seconds. With
   phi = 2 pi nu t and Phi = 2 pi nu tau this is
       R = 1/2 + cos(2 phi - Phi) sin(Phi)/(2 Phi)
   in units of E0^2 (A^2 R for the wave of (c)). It swings by sin(Phi)/(2 Phi) about the mean: not at all when tau is
   a whole number of half periods, and it follows E^2 when tau is a small part of a period. The reader sets A, tau (as
   lg of the number of periods) and the slow-down factor 10^k. A cursor sweeps the four periods in the slowed time,
   4 x 10^k / nu (0.87 s at k = 14), again and again (an SVG animation), with a dot on E in (a) and on the reading in
   (b) and (c). When the reading swings by less than 0.002 it is drawn only as the dashed mean, as in the still
   picture; this holds at the start, tau = 10 periods and A = 1/2. */
phbFigure("lit-square-law", (function () {
  var C = 299792458, NU = C / 650e-9, P = 1 / NU, T4 = 4 * P * 1e15, TM = 10.5, W = 420, H = 150;
  var PW = 84, PY0 = 104, PY1 = 24, XS = [34, 168, 302], NS = 160;
  var WORDS = {
    en: { a: "(a) the field", b: "(b) its square and its mean", half: "(c) half the amplitude", amp: "(c) amplitude " },
    vi: { a: "(a) trường", b: "(b) bình phương và giá trị trung bình", half: "(c) nửa biên độ", amp: "(c) biên độ " },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // the reading of the detector for the wave of amplitude E0, at the phase ph, averaged over the phase PH
  function reading(ph, PH) { return 0.5 + Math.cos(2 * ph - PH) * Math.sin(PH) / (2 * PH); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var np = Math.pow(10, v.lt), PH = 2 * Math.PI * np, sw = Math.abs(Math.sin(PH)) / (2 * PH), A2 = v.A * v.A;
      var slow = Math.pow(10, v.k);
      return { np: np, tfs: np * P * 1e15, nu: NU / 1e12, pslow: P * slow, tslow: np * P * slow, swing: sw,
        lo: 0.5 - sw, hi: 0.5 + sw, mb: 0.5, mc: A2 / 2, ratio: A2,
        say: sw < 0.01 ? "flat" : np <= 0.1 ? "follow" : "swing" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var PH = 2 * Math.PI * m.np, A2 = v.A * v.A, dur = (4 * m.pslow).toFixed(4) + "s", i, k;
      var E = '<tspan class="it">E</tspan>', E0 = E + '<tspan class="sub" dy="3">0</tspan>';
      var la = E + "/" + E0 + '<tspan dy="-3">\u200a</tspan>';
      var lb = E + '<tspan class="sup" dy="-4">2</tspan><tspan dy="4">/</tspan>' + E0 +
        '<tspan class="sup" dy="-7">2</tspan><tspan dy="4">\u200a</tspan>';
      var panels = [
        { lo: -1.1, hi: 1.1, ticks: [-1, 0, 1], y: la, g: function (ph) { return Math.cos(ph); } },
        { lo: 0, hi: 1.1, ticks: [0, 0.5, 1], y: lb, g: function (ph) { return Math.pow(Math.cos(ph), 2); },
          r: function (ph) { return reading(ph, PH); }, mean: 0.5 },
        { lo: 0, hi: 1.1, ticks: [0, 0.5, 1], y: lb,
          g: function (ph) { return A2 * Math.pow(Math.cos(ph), 2); }, r: function (ph) { return A2 * reading(ph, PH); },
          mean: A2 / 2 },
      ];
      var caps = [w.a, w.b, Math.abs(v.A - 0.5) < 1e-9 ? w.half : w.amp + t.num(v.A, 2)];
      for (i = 0; i < 3; i++) {
        var p = panels[i], x0 = XS[i];
        var X = function (tf) { return x0 + PW * tf / TM; };
        var Y = function (q) { return PY0 - (PY0 - PY1) * (q - p.lo) / (p.hi - p.lo); };
        // the axes and their ticks
        var ya = i === 0 ? Y(0) : PY0;
        out.push(ln("axis", x0, ya, x0 + PW, ya), ln("axis", x0, PY0, x0, PY1 - 4));
        for (k = 0; k <= 8; k += 4) {
          out.push(ln("tick", X(k), ya, X(k), ya + 3));
          out.push(tx("num", X(k), PY0 + 12, String(k)));
        }
        for (k = 0; k < p.ticks.length; k++) {
          out.push(ln("tick", x0 - 3, Y(p.ticks[k]), x0, Y(p.ticks[k])));
          out.push(tx("num", x0 - 5, Y(p.ticks[k]) + 3.5, p.ticks[k] === 0.5 ? t.num(0.5, 1) :
            p.ticks[k] < 0 ? "\u2212" + String(-p.ticks[k]) : String(p.ticks[k]), "end"));
        }
        out.push(tx("lab", x0 + 4, PY1 - 8, p.y, "start"));
        out.push(tx("num", x0 + PW + 14, PY0 + 12, '<tspan class="it">t</tspan> (fs)', "end"));
        // the curve over four periods
        var pts = [], rd = [];
        for (k = 0; k <= 400; k++) {
          var tf = T4 * k / 400, ph = 2 * Math.PI * NU * tf * 1e-15;
          pts.push(f(X(tf)) + "," + f(Y(p.g(ph))));
          if (p.r) rd.push(f(X(tf)) + "," + f(Y(p.r(ph))));
        }
        out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
        // the mean (dashed) and the reading of the detector (solid ink, only where it differs from the mean)
        if (p.r) {
          if (m.swing * (i === 2 ? A2 : 1) >= 0.002) out.push('<polyline class="line" points="' + rd.join(" ") + '"/>');
          out.push(ln("line", X(0), Y(p.mean), X(T4), Y(p.mean), ' stroke-dasharray="4 3" style="stroke-width:1px"'));
          var lab = i === 1 || Math.abs(v.A - 1) < 1e-9 ? "\u00bd" : Math.abs(v.A - 0.5) < 1e-9 ? "1/8" : t.num(p.mean, 3);
          out.push(tx("lab", X(T4) + 3, Y(p.mean) + (p.mean > 0.3 ? 4 : -3), lab, "start"));
        }
        out.push(tx("lab", x0 + PW / 2, H - 6, caps[i]));
        // the cursor and the dots, moving through the four periods in the slowed time
        var cy = [];
        for (k = 0; k <= NS; k++) {
          var q = 2 * Math.PI * 4 * k / NS;
          cy.push(f(Y(p.r ? p.r(q) : p.g(q))));
        }
        var anim = ' dur="' + dur + '" repeatCount="indefinite"';
        out.push('<line class="muted" x1="' + f(X(0)) + '" y1="' + PY1 + '" x2="' + f(X(0)) + '" y2="' + PY0 + '">' +
          '<animate attributeName="x1" from="' + f(X(0)) + '" to="' + f(X(T4)) + '"' + anim + "/>" +
          '<animate attributeName="x2" from="' + f(X(0)) + '" to="' + f(X(T4)) + '"' + anim + "/></line>");
        out.push('<circle class="' + (p.r ? "dot" : "dot-a") + '" cx="' + f(X(0)) + '" cy="' + cy[0] + '" r="3">' +
          '<animate attributeName="cx" from="' + f(X(0)) + '" to="' + f(X(T4)) + '"' + anim + "/>" +
          '<animate attributeName="cy" values="' + cy.join(";") + '"' + anim + "/></circle>");
      }
      return out.join("");
    },
  };
})());
