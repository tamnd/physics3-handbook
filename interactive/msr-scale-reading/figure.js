/* S14, chapter 1, fig:msr-scale-reading (sec:msr-how-sure). The end of a pencil read on a ruler, as in the still
   figs/S14/s14-01-scale-reading.py. The reader moves the end of the pencil, chooses a ruler with marks every
   millimetre or every centimetre, and can hide the reading to read the ruler first. The reading is the end rounded
   to half a division, and its uncertainty is half a division: the accent band, from the reading minus half a
   division to the reading plus half a division, always holds the true end. Drawn at 14 px per millimetre, from
   128 mm to 167 mm. */
phbFigure("msr-scale-reading", (function () {
  var W = 600, H = 200, A = 128, B = 167, MM = 14, X0 = 27, RT = 108, RB = 156, PY = 80;
  function X(mm) { return X0 + (mm - A) * MM; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '"' +
      (extra || "") + ">" + s +
      "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function poly(c, p, extra) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function dec(x, d, vi) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cm = v.div > 5, h = cm ? 5 : 0.5, r10 = Math.round(Math.round(v.e / h) * h * 10), r = r10 / 10;
      var rw = Math.floor(r + 1e-9), rd = r10 % 10, mark = cm ? r10 % 100 === 0 : rd === 0, say;
      if (v.show < 0.5) say = "hidden";
      else if (!cm && Math.abs(v.e - 147.5) < 1e-6) say = "example";
      else say = (cm ? "cm-" : "mm-") + (mark ? "mark" : "mid");
      return { r: r, u: h, rw: rw, rd: rd, lo: cm ? rw - 5 : rw, rn: cm ? rw + 5 : rw + 1, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var cm = v.div > 5, mm;
      // the ruler, and the band of the reading under its marks
      out.push(rect("body", X(A) - 6, RT, X(B) - X(A) + 12, RB - RT));
      if (v.show > 0.5) out.push(rect("fill-a", X(m.r - m.u), RT, 2 * m.u * MM, RB - RT, ' style="fill-opacity:0.35"'));
      for (mm = A; mm <= B; mm++) {
        var tenth = mm % 10 === 0, fifth = mm % 5 === 0;
        if (cm && !tenth) continue;
        var len = tenth ? 20 : fifth ? 15 : 9;
        out.push(ln("line", X(mm), RT, X(mm), RT + len));
        if (fifth && (!cm || tenth)) out.push(tx("num", X(mm), RT + 33, "" + mm, "middle"));
      }
      out.push(tx("num", X(B) + 2, RB - 6, "mm", "end"));
      // the pencil: the body from the left edge, the cone and the end
      var tip = X(v.e), cone = Math.min(44, tip - 4), hb = 9;
      var pp = [[0, PY - hb], [tip - cone, PY - hb], [tip, PY], [tip - cone, PY + hb], [0, PY + hb]];
      out.push(poly("soft", pp), poly("line", pp, ' style="fill:none"'));
      out.push(ln("line", tip - cone, PY - hb, tip - cone, PY + hb));
      if (tip - cone > 80) out.push(tx("lab", (tip - cone) / 2, PY + 4, vi ? "bút chì" : "pencil", "middle"));
      out.push(ln("ref", tip, PY + 2, tip, RT + 26));
      // the reading, with its uncertainty
      if (v.show > 0.5) {
        var s = dec(m.r, cm ? 0 : 1, vi) + " mm \u00b1 " + dec(m.u, cm ? 0 : 1, vi) + " mm";
        var xl = Math.max(70, Math.min(W - 70, X(m.r)));
        out.push(tx("lab a", xl, 50, s, "middle", ' style="font-size:14px"'));
      } else {
        out.push(tx("lab", W / 2, 50, vi ? "Hãy tự đọc thước." : "Read the ruler yourself.", "middle"));
      }
      return out.join("");
    }
  };
})());
