/* F1, chapter 2, fig:oom-ladder-time. The ladder of times on a log axis from 10^-25 s to 10^18 s, as
   figs/F1/f1-02-ladder-time.py with the rungs of figs/F1/_f1_02.py (TIMES): the life of the top quark [@navas2024],
   light crossing an atom (10^-10 m / c), a period of green light (550 nm / c), a heartbeat (60/70 s), a day, a year of
   365.25 days, a human life (2.5 x 10^9 s) and the age of the universe, 13.787 x 10^9 years [@planck2020] (sec
   Time). The reader moves a time t along the axis by lg(t/s). The readouts give its order of magnitude and the
   factor from the nearest rung, the rung whose lg is nearest. The rungs and their names are the still picture; the
   names sit on four rows so that none meets another. */
phbFigure("oom-ladder-time", (function () {
  var W = 380, H = 146, X0 = 16, X1 = 364, LO = -25, HI = 18, AY = 120;
  var C = 299792458, YEAR = 365.25 * 86400;
  // key, time (s), row of the name, anchor of the name
  // the name of the top quark starts left of its stem, to keep it off the stem of the atom
  var RUNGS = [["quark", 4.6e-25, 0, "start", -17], ["atom", 1e-10 / C, 1, "start"], ["green", 550e-9 / C, 0, "start"],
    ["heart", 60 / 70, 0, "middle"], ["day", 86400, 0, "middle"], ["year", YEAR, 1, "middle"],
    ["life", 2.5e9, 2, "middle"], ["universe", 13.787e9 * YEAR, 3, "end"]];
  var NAMES = {
    en: { quark: "top quark", atom: "light across an atom", green: "green light", heart: "heartbeat", day: "day",
      year: "year", life: "human life", universe: "age of the universe" },
    vi: { quark: "quark top", atom: "ánh sáng đi qua một nguyên tử", green: "ánh sáng xanh lục", heart: "nhịp tim",
      day: "ngày", year: "năm", life: "đời người", universe: "tuổi của vũ trụ" },
  };
  var ROWS = [16, 34, 52, 70];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function X(l) { return X0 + (X1 - X0) * (l - LO) / (HI - LO); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var best = RUNGS[0];
      RUNGS.forEach(function (r) { if (Math.abs(lg(r[1]) - v.lt) < Math.abs(lg(best[1]) - v.lt)) best = r; });
      return { order: Math.round(v.lt), fac: Math.pow(10, v.lt) / best[1], say: best[0] };
    },
    draw: function (v, m, t) {
      var names = NAMES[t.lang === "vi" ? "vi" : "en"], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the axis: a tick at each power of ten, a number at every fifth
      out.push(ln("axis", X0, AY, X1, AY));
      for (k = LO; k <= HI; k++) {
        out.push(ln("axis", X(k), AY, X(k), AY + (k % 5 === 0 ? 5 : 3)));
        if (k % 5 === 0 && k < HI) out.push(tx("num", X(k), AY + 17, k === 0 ? "1" : "10" + sup(t.num(k, 0))));
      }
      out.push(tx("lab", X1, AY + 17, "s", "end"));
      // the rungs with their stems and names; the marker of the reader breaks where it meets a name
      // a name that would run into the name before it in its row moves right, as long as it stays over its stem
      var cx = X(v.lt), gaps = [], ends = [-1e9, -1e9, -1e9, -1e9];
      RUNGS.forEach(function (r) {
        var x = X(lg(r[1])), y = AY - ROWS[r[2]], on = r[0] === m.say;
        out.push(ln("soft", x, AY, x, y));
        out.push('<circle class="' + (on ? "dot-a" : "dot") + '" cx="' + f(x) + '" cy="' + AY + '" r="2.6"/>');
        var dx = r[4] !== undefined ? r[4] : r[3] === "start" ? -3 : r[3] === "end" ? 3 : 0;
        var w = 6.2 * names[r[0]].length, a = r[3] === "start" ? x + dx : r[3] === "end" ? x + dx - w : x - w / 2;
        var push = Math.min(Math.max(ends[r[2]] + 3 - a, 0), x - 4 - a);
        if (push > 0) { a += push; dx += push; }
        ends[r[2]] = a + w;
        out.push(tx(on ? "lab a" : "lab", x + dx, y - 3, names[r[0]], r[3]));
        if (cx > a - 3 && cx < a + w + 3) gaps.push([y - 15, y + 1]);
      });
      // the time of the reader
      gaps.sort(function (p, q) { return q[0] - p[0]; });
      var y0 = AY + 2;
      gaps.forEach(function (g) {
        if (g[1] < y0) out.push(ln("path", cx, y0, cx, g[1], ' style="stroke-width:1.5"'));
        y0 = Math.min(y0, g[0]);
      });
      if (y0 > 24) out.push(ln("path", cx, y0, cx, 24, ' style="stroke-width:1.5"'));
      var s = "<tspan class=\"it\">t</tspan> = 10" + sup(t.num(v.lt, 1)) + " s";
      var anchor = cx < 50 ? "start" : cx > W - 50 ? "end" : "middle";
      out.push(tx("lab a", cx + (anchor === "start" ? -3 : anchor === "end" ? 3 : 0), 16, s, anchor));
      return out.join("");
    },
  };
})());
