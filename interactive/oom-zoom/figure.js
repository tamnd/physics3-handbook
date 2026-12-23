/* F1, chapter 2, fig:oom-opening. The ladder of lengths on one log axis, as figs/F1/f1-02-opening.py with the
   lengths of figs/F1/_f1_02.py (LENGTHS): a proton (1.7 x 10^-15 m), an atom, a cell, a person (the reader, in the
   accent), the diameters of the Earth and the Sun, the Milky Way and the observable universe (8.8 x 10^26 m). The
   reader moves the centre of the window of the axis, lg(L/m), and sets its span in factors of ten. A narrow window
   gives each factor of ten more room; things outside the window leave the axis. The readouts give the two ends of
   the window and the number of things in it. The pictures are not to scale; the dots on the axis are. The names sit
   on two rows. At the start values, the window from 10^-15 m to 10^27 m, the graph is the still picture. */
phbFigure("oom-zoom", (function () {
  var W = 380, H = 150, X0 = 14, X1 = 366, AY = 116, STEM = [34, 72], S = 7;
  // key, length (m), row of the name
  var THINGS = [["proton", 1.7e-15, 0], ["atom", 1e-10, 1], ["cell", 1e-5, 0], ["you", 1.7, 1],
    ["Earth", 2 * 6.378e6, 0], ["Sun", 2 * 6.957e8, 1], ["Milky Way", 1e21, 0], ["universe", 8.8e26, 1]];
  var NAMES = {
    en: { proton: "proton", atom: "atom", cell: "cell", you: "you", Earth: "Earth", Sun: "Sun", "Milky Way": "Milky Way",
      universe: "observable universe" },
    vi: { proton: "proton", atom: "nguyên tử", cell: "tế bào", you: "bạn", Earth: "Trái Đất", Sun: "Mặt Trời",
      "Milky Way": "Dải Ngân Hà", universe: "vũ trụ quan sát được" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '"' + (extra || "") + ' cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function lg(x) { return Math.log(x) / Math.LN10; }
  // a small picture of each thing, centred at (x, y)
  function icon(k, x, y) {
    var o = [], a;
    if (k === "proton") {
      o.push(circ("body", x, y, S));
      for (a = 90; a < 450; a += 120) o.push(circ("dot", x + 0.45 * S * Math.cos(a * Math.PI / 180), y - 0.45 * S * Math.sin(a * Math.PI / 180), 1.2));
    } else if (k === "atom") {
      o.push(circ("dot", x, y, 1.4));
      for (a = 0; a < 180; a += 60) o.push('<ellipse class="line" style="fill:none" cx="' + f(x) + '" cy="' + f(y) + '" rx="' + S +
        '" ry="' + f(0.4 * S) + '" transform="rotate(' + a + " " + f(x) + " " + f(y) + ')"/>');
    } else if (k === "cell") {
      o.push(circ("fill-soft", x, y, S, ' style="stroke:currentColor;stroke-width:0.8"'), circ("fill-grid", x + 2, y - 1, 2.5));
    } else if (k === "you") {
      o.push(circ("path", x, y - 6, 2, ' style="fill:none"'), ln("path", x, y - 4, x, y + 2), ln("path", x - 3, y + 8, x, y + 2),
        ln("path", x + 3, y + 8, x, y + 2), ln("path", x - 4, y - 1, x + 4, y - 1));
    } else if (k === "Earth") {
      o.push(circ("fill-soft", x, y, S, ' style="stroke:currentColor;stroke-width:0.8"'), ln("line", x - S, y, x + S, y));
    } else if (k === "Sun") {
      o.push(circ("fill-a", x, y, 0.8 * S));
      for (a = 0; a < 360; a += 45) {
        var c = Math.cos(a * Math.PI / 180), s = Math.sin(a * Math.PI / 180);
        o.push(ln("path", x + S * c, y + S * s, x + 1.3 * S * c, y + 1.3 * S * s, ' style="stroke-width:0.8"'));
      }
    } else if (k === "Milky Way") {
      o.push('<ellipse class="fill-soft" cx="' + f(x) + '" cy="' + f(y) + '" rx="' + 1.3 * S + '" ry="' + f(0.45 * S) + '"/>', circ("dot", x, y, 1.6));
    } else {
      o.push(circ("body", x, y, S, ' style="stroke-dasharray:1.5 1.5"'));
    }
    return o.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lo = v.lc - v.w / 2, hi = v.lc + v.w / 2, n = 0;
      THINGS.forEach(function (th) { var l = lg(th[1]); if (l >= lo && l <= hi) n++; });
      return { lo: lo, hi: hi, n: n, say: n === THINGS.length ? "all" : n === 0 ? "none" : "some" };
    },
    draw: function (v, m, t) {
      var names = NAMES[t.lang === "vi" ? "vi" : "en"], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(l) { return X0 + (X1 - X0) * (l - m.lo) / (m.hi - m.lo); }
      // a tick at each power of ten, and a number every 1, 2 or 5 of them as the window narrows
      var every = v.w <= 8 ? 1 : v.w <= 18 ? 2 : 5, k;
      out.push(ln("axis", X0, AY, X1, AY));
      for (k = Math.ceil(m.lo); k <= Math.floor(m.hi); k++) {
        out.push(ln("axis", X(k), AY, X(k), AY + (k % every === 0 ? 5 : 3)));
        if (k % every === 0 && X(k) > X0 + 8 && X(k) < X1 - 8) out.push(tx("num", X(k), AY + 17, k === 0 ? "1" : "10" + sup(t.num(k, 0))));
      }
      out.push(tx("lab", X1, AY + 30, "m", "end"));
      // the stems that reach the upper row
      var tall = [];
      THINGS.forEach(function (th) {
        var l = lg(th[1]);
        if (th[2] === 1 && l >= m.lo && l <= m.hi) tall.push(X(l));
      });
      THINGS.forEach(function (th) {
        var l = lg(th[1]);
        if (l < m.lo || l > m.hi) return;
        var x = X(l), top = AY - STEM[th[2]], you = th[0] === "you";
        out.push(ln("soft", x, AY, x, top));
        out.push(circ(you ? "dot-a" : "dot", x, AY, 2.4));
        out.push(icon(th[0], x, top - S - 2));
        var anchor = x < X0 + 40 ? "start" : x > X1 - 40 ? "end" : "middle";
        var lx = x + (anchor === "start" ? -4 : anchor === "end" ? 4 : 0), hw = 3.1 * names[th[0]].length;
        // a name on the lower row moves off the stems of the upper row
        if (th[2] === 0) tall.forEach(function (sx) {
          var a = anchor === "start" ? lx : anchor === "end" ? lx - 2 * hw : lx - hw;
          if (sx < a - 3 || sx > a + 2 * hw + 3) return;
          if (sx > x) { anchor = "end"; lx = sx - 4; } else { anchor = "start"; lx = sx + 4; }
        });
        out.push(tx(you ? "lab a" : "lab", lx, top - 2 * S - 8, names[th[0]], anchor));
      });
      return out.join("");
    },
  };
})());
