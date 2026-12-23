/* E3, chapter 1, fig:lit-fizeau-curve. Fizeau's toothed wheel, eq:lit-fizeau: N = 720 teeth and N gaps of the same
   width, the mirror at L = 8633 m, today's c. The light needs 2L/c = 57.6 microseconds to go and come back, and in
   this time the rim moves 2 s tooth widths, with s = 2 L N f / c. Left, a piece of the rim seen along the beam, the
   teeth dark: when the light goes out it fills a gap (the square), and when it comes back the rim has moved on, so a
   tooth may cover a part of the square. The part that is still clear is the fraction T = 1 - 2 |s - round(s)| of the
   model of figs/E3/_e3_01.py (fizeau), whose beam is as wide as a gap. Right, the graph of the still picture,
   figs/E3/e3-01-fizeau-curve.py: T against the rate f, dark at f1 = c/(4 N L) = 12.06 turns per second and at its odd
   multiples, with Fizeau's 12.6 as a dot; the ring is the rate of the reader. At the start, f = 12.6, the ring sits
   on the dot of the still picture. */
phbFigure("lit-fizeau-wheel", (function () {
  var C = 299792458, N = 720, L = 8633, W = 380, H = 170;
  var F1 = C / (4 * N * L);
  var TW = 14, XC = 84, RX0 = 12, RX1 = 156, TH = 26;                  // the rim: tooth width, beam, ends, tooth height
  var GX0 = 196, GX1 = 362, GY0 = 136, GY1 = 30, FM = 70;              // the graph: f from 0 to 70, T from 0 to 1
  var WORDS = {
    en: { out: "going out", back: "coming back" },
    vi: { out: "lúc đi", back: "lúc về" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function X(q) { return GX0 + (GX1 - GX0) * q / FM; }
  function Y(q) { return GY0 - (GY0 - GY1) * q; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function fiz(q) {
    var s = 2 * L * N * q / C;
    return 1 - 2 * Math.abs(s - Math.round(s));
  }
  // a row of the rim at the height y, moved on by sh tooth widths: the teeth that lie between RX0 and RX1
  function rim(y, sh) {
    var out = [rect("fill-ink", RX0, y + TH, RX1 - RX0, 8)], k, x0, x1;
    var u = sh - 2 * Math.floor(sh / 2);                               // the move, modulo one tooth and one gap
    for (k = -6; k <= 6; k++) {
      x0 = XC + (2 * k + 0.5 + u) * TW;
      x1 = x0 + TW;
      x0 = Math.max(x0, RX0);
      x1 = Math.min(x1, RX1);
      if (x1 > x0) out.push(rect("fill-ink", x0, y, x1 - x0, TH));
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = 2 * L * N * v.f / C, T = fiz(v.f);
      var say = v.f < 0.005 ? "rest" : T >= 0.95 ? "light" : T <= 0.05 ? "dark" : "dim";
      return { s: s, shift: 2 * s, T: T, Tp: 100 * T, tl: 2 * L / C * 1e6, f1: F1, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, y1 = 26, y2 = 104, sq = (TH - TW) / 2;
      // the rim when the light goes out: the beam fills a gap
      out.push(tx("lab", RX0, y1 - 8, w.out, "start"));
      out.push(rect("fill-a", XC - TW / 2, y1 + sq, TW, TW));
      out.push(rim(y1, 0));
      // the rim when the light comes back: moved on by 2 s tooth widths; the teeth hide the part of the beam they stop
      out.push(tx("lab", RX0, y2 - 8, w.back, "start"));
      out.push(rect("fill-a", XC - TW / 2, y2 + sq, TW, TW));
      out.push(rim(y2, m.shift));
      out.push(rect("ref", XC - TW / 2, y2 + sq, TW, TW));
      // the way the rim moves
      out.push(ln("line", RX1 - 34, y1 - 11, RX1 - 6, y1 - 11) + '<polygon class="fill-ink" points="' + f(RX1 - 2) +
        "," + f(y1 - 11) + " " + f(RX1 - 9) + "," + f(y1 - 14.5) + " " + f(RX1 - 9) + "," + f(y1 - 7.5) + '"/>');
      // the graph of T against f
      out.push(ln("grid", GX0, Y(0.5), GX1, Y(0.5)), ln("grid", GX0, Y(1), GX1, Y(1)));
      out.push(ln("axis", GX0, GY0, GX1 + 6, GY0), ln("axis", GX0, GY0, GX0, GY1 - 12));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", X(k * F1), GY0, X(k * F1), GY0 + 3));
        out.push(tx("num", X(k * F1), GY0 + 13, k ? t.num(k * F1, 1) : "0"));
      }
      for (k = 0; k <= 2; k++) {
        out.push(ln("tick", GX0 - 3, Y(k / 2), GX0, Y(k / 2)));
        out.push(tx("num", GX0 - 5, Y(k / 2) + 3.5, k === 1 ? t.num(0.5, 1) : String(k / 2), "end"));
      }
      out.push(tx("lab", GX1 + 4, GY0 + 26, '<tspan class="it">f</tspan> (s<tspan class="sup" dy="-4">−1</tspan><tspan dy="4">)</tspan>', "end"));
      out.push(tx("lab", GX0 + 5, GY1 - 8, '<tspan class="it">T</tspan>', "start"));
      var pts = [];
      for (k = 0; k <= 1400; k++) pts.push(f(X(FM * k / 1400)) + "," + f(Y(fiz(FM * k / 1400))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot" cx="' + f(X(12.6)) + '" cy="' + f(Y(fiz(12.6))) + '" r="2.8"/>');
      out.push(tx("lab", X(12.6) + 5, Y(fiz(12.6)) - 6, t.num(12.6, 1), "start"));
      out.push('<circle class="line" cx="' + f(X(v.f)) + '" cy="' + f(Y(m.T)) + '" r="5"/>');
      return out.join("");
    },
  };
})());
