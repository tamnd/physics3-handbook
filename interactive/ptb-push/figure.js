/* Q2, chapter 11, fig:ptb-push. Two levels at the distance d, connected by the number w (both in eV). Left the scheme of the
   levels, right the shares of the two old states in the new ones. p is the exact push, s the share of the state 2 in the
   lower state in percent. */
phbFigure("ptb-push", (function () {
  var W = 440, HT = 226, MID = 104, K = 56;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, dash) {
    return '<line class="' + c + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' +
      f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function box(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var r = Math.sqrt(v.d * v.d / 4 + v.w * v.w), s = r ? 50 * (1 - v.d / 2 / r) : 0;
      return { p: r - v.d / 2, s: s,
        say: !v.w ? "none" : !v.d ? "same" : v.w <= 0.2 * v.d + 1e-9 ? "small" : v.w <= v.d + 1e-9 ? "mid" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var q = v.d ? v.w * v.w / v.d : 0, i, y0, y1, y2, s, x, up;
      for (i = -1; i <= 1; i += 2) {
        y0 = MID - i * K * v.d / 2; y1 = MID - i * K * (v.d / 2 + m.p); y2 = MID - i * K * (v.d / 2 + q);
        out.push(ln("ref", 16, y0, 86, y0), ln("ref", 86, y0, 126, y1, true), ln("ref", 126, y0, 216, y0, true));
        if (v.w && v.d && y2 > 26 && y2 < 184) out.push('<line class="path" stroke-dasharray="5 3" x1="126" y1="' + f(y2) + '" x2="216" y2="' + f(y2) + '"/>');
        out.push('<line class="line" stroke-width="2" x1="126" y1="' + f(y1) + '" x2="196" y2="' + f(y1) + '"/>');
      }
      out.push(tx("lab", 51, 212, vi ? "trước" : "before"), tx("lab", 161, 212, vi ? "sau" : "after"));
      if (v.w && v.d) out.push(tx("lab", 230, 14, vi ? "nét đứt đỏ: bậc hai" : "red dashes: second order", "end"));
      if (v.d > 0.45) {
        out.push(ln("ref", 34, MID - K * v.d / 2 + 2, 34, MID + K * v.d / 2 - 2), tx("num", 40, MID + 4, "D", "start"));
      }
      for (i = 0; i < 2; i++) {
        up = i === 0; x = 320; y0 = up ? 46 : 134; s = up ? 100 - m.s : m.s;
        out.push(tx("lab", x, y0 - 8, up ? (vi ? "trạng thái trên" : "upper state") : (vi ? "trạng thái dưới" : "lower state")));
        out.push(box("fill-soft", 250, y0, 1.4 * (100 - s), 26), box("fill-a", 250 + 1.4 * (100 - s), y0, 1.4 * s, 26));
        out.push(tx("num", 246, y0 + 44, (vi ? "cũ 1: " : "old 1: ") + t.num(100 - s, 0) + "\u202f%", "start"));
        out.push(tx("num", 394, y0 + 44, (vi ? "cũ 2: " : "old 2: ") + t.num(s, 0) + "\u202f%", "end"));
      }
      return out.join("");
    },
  };
})());
