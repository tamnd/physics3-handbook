/* S14, chapter 1, fig:msr-time-ladder (sec:msr-powers-of-ten). Times from 1 ms to one year on a log scale, as in the
   still figs/S14/s14-01-time-ladder.py, with the same seven marks. One slider moves an accent mark along the axis:
   its value L is the power of ten, so the time at the mark is t = 10^L s. Near a mark of the still (within 0.015 of a
   decade) the mark snaps to it. The other slider zooms: it sets how many decades the axis shows, from 11 (the whole
   axis, as in the still) down to 2, with the mark kept in view. Above the axis, the time at the mark in scientific
   notation a x 10^n with three figures, the same time as a plain number, and its order of magnitude: 10^n when a is
   less than 3.16, else 10^(n+1). */
phbFigure("msr-powers-of-ten", (function () {
  var W = 600, H = 220, X0 = 40, X1 = 556, AY = 158, LO = -3, HI = 8;
  var DAY = 86400;
  var EV = [
    { k: "shutter", t: 1e-3, en: "camera shutter", vi: "màn trập máy ảnh", tier: 1, a: "start" },
    { k: "reaction", t: 0.146, en: "reaction at the start", vi: "phản xạ lúc xuất phát", tier: 2, a: "end" },
    { k: "blink", t: 0.3, en: "blink", vi: "chớp mắt", tier: 1, a: "start" },
    { k: "bolt", t: 9.58, en: "100 m of Bolt", vi: "100 m của Bolt", tier: 2, a: "middle" },
    { k: "lesson", t: 45 * 60, en: "school lesson", vi: "tiết học", tier: 1, a: "middle" },
    { k: "day", t: DAY, en: "day", vi: "ngày", tier: 2, a: "middle" },
    { k: "year", t: 365.25 * DAY, en: "year", vi: "năm", tier: 1, a: "middle" }
  ];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function poly(c, p) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  // 10 to the power n, with the power raised; the minus sign is a true minus
  function pow(n) {
    var s = n < 0 ? "\u2212" + (-n) : "" + n;
    return '10<tspan dy="-5" style="font-size:75%">' + s + '</tspan><tspan dy="5">\u200b</tspan>';
  }
  // a plain number with d decimals, the whole part in groups of three, and a decimal comma in Vietnamese
  function plain(x, d, vi) {
    var s = x.toFixed(d), p = s.split("."), w = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, "\u2009");
    return w + (p.length > 1 ? (vi ? "," : ".") + p[1] : "");
  }
  // the time at the mark: snapped to a mark of the still when near it
  function at(L) {
    for (var i = 0; i < EV.length; i++) if (Math.abs(L - Math.log10(EV[i].t)) < 0.015) return EV[i];
    return null;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = at(v.L), t = e ? e.t : Math.pow(10, v.L);
      var n = Math.floor(Math.log10(t) + 1e-12), a = t / Math.pow(10, n), a2 = Math.round(a * 100) / 100;
      var om = a < 3.16 ? n : n + 1;
      if (a2 >= 10) { a2 = 1; n += 1; }
      var say = e ? e.k : v.z <= 3 ? "zoom" : "other";
      return { t: t, a: a2, n: n, om: om, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var Lm = Math.log10(m.t), Z = v.z, lo = Math.min(HI - Z, Math.max(LO, Lm - Z / 2)), hi = lo + Z;
      var ppd = (X1 - X0) / Z;
      function X(L) { return X0 + (L - lo) * ppd; }
      function inside(L) { return L >= lo - 1e-9 && L <= hi + 1e-9; }
      // the axis, a tick at each power of ten and short ticks at 2 to 9 times each power
      out.push(ln("axis", X0 - 12, AY, X1 + 14, AY), poly("fill-ink", [[X1 + 20, AY], [X1 + 12, AY - 3.5], [X1 + 12, AY + 3.5]]));
      out.push(tx("lab", X1 + 22, AY + 4, "<tspan class=\"it\">t</tspan> (s)", "start"));
      var n, k;
      for (n = Math.floor(lo) - 1; n <= Math.ceil(hi); n++) {
        if (inside(n)) {
          out.push(ln("axis", X(n), AY, X(n), AY + 7), tx("num", X(n), AY + 21, pow(n), "middle"));
        }
        for (k = 2; k <= 9; k++) {
          var Lk = n + Math.log10(k);
          if (!inside(Lk)) continue;
          out.push(ln("tick", X(Lk), AY, X(Lk), AY + 4));
          // zoomed in far enough, the ticks at 2 and 5 times the power get their values
          if (ppd >= 200 && (k === 2 || k === 5)) out.push(tx("num", X(Lk), AY + 21, k + "\u00d7" + pow(n), "middle"));
        }
      }
      // the marks of the still: the dot on the axis, a thin line up and the name
      var labs = [];
      EV.forEach(function (e) {
        var L = Math.log10(e.t);
        if (!inside(L)) return;
        var y = AY - (e.tier === 1 ? 26 : 50), anchor = Z > 6 ? e.a : X(L) < 60 ? "start" : X(L) > 540 ? "end" : "middle";
        out.push(ln("alt", X(L), AY, X(L), y + 4));
        out.push('<circle class="dot-a" cx="' + f(X(L)) + '" cy="' + f(AY) + '" r="3"/>');
        labs.push(tx("lab", X(L) + (anchor === "end" ? 4 : anchor === "start" ? -4 : 0), y, vi ? e.vi : e.en, anchor));
      });
      // the mark of the reader: an accent line and a triangle on the axis
      var xm = X(Lm);
      out.push(ln("path", xm, AY - 14, xm, AY + 8), poly("fill-a", [[xm, AY - 6], [xm - 6, AY - 18], [xm + 6, AY - 18]]));
      out.push(labs.join(""));
      // the time at the mark, in scientific notation, as a plain number and its order of magnitude
      var d = Math.max(0, 2 - m.n), txt = vi ? "," : ".";
      var sci = (m.a.toFixed(2)).replace(".", txt) + " \u00d7 " + pow(m.n) + " s";
      out.push(tx("lab a", W / 2, 30, '<tspan class="it">t</tspan> = ' + sci, "middle", ' style="font-size:16px"'));
      var line2 = "= " + plain(m.a * Math.pow(10, m.n), d, vi) + " s;  " + (vi ? "bậc độ lớn " : "order of magnitude ") +
        pow(m.om) + " s";
      out.push(tx("lab", W / 2, 52, line2, "middle"));
      if (Z < 11) out.push(tx("num", W / 2, H - 6, (vi ? "phóng to: " : "zoom: ") + Z + (vi ? " lũy thừa của 10 trên trục" : " powers of ten on the axis"), "middle"));
      return out.join("");
    }
  };
})());
