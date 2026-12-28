/* F4, chapter 11, fig:grn-pop. The pop of ex:grn-pop spreading through the air, by the retarded Green's function
   eq:grn-retarded: the sound is a thin shell at r = ct, c = 343 m/s, whose height falls as 1/r. The reader sets the
   time t after the pop, 1 to 20 ms. The picture: the pop at the left end of a line of distance, 0 to 7 m, the shell
   as a thin quarter circle around it, its height at the line as a spike in the accent, 2.0/r in units of the
   height at the near phone, riding down the thin curve 2.0/r, and the phones at 2.0 m and 5.0 m, filled once the
   shell has passed them. The readout gives r and the height. At the start, 10 ms, the shell is 3.43 m out,
   between the phones, with the height 0.58. */
phbFigure("grn-retard", (function () {
  var W = 400, H = 260, X0 = 34, X1 = 370, Y0 = 200, RMAX = 7, C = 0.343, K = 60, CAP = 150;
  var PHONES = [2.0, 5.0];
  var S = (X1 - X0) / RMAX;                                 // px per metre

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function time(v) { var t = Number(v.t); return isNaN(t) ? 10 : Math.max(1, Math.min(20, t)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = C * time(v);
      return { r: r, h: PHONES[0] / r, say: r < PHONES[0] ? "before" : (r < PHONES[1] ? "between" : "past") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var r = m.r, R = S * r, x = X0 + R, h = Math.min(CAP, K * m.h), k, a, pts = [];
      out.push(ln("axis", X0, Y0, X1 + 10, Y0));
      for (k = 0; k <= RMAX; k++) {
        out.push(ln("tick", X0 + S * k, Y0, X0 + S * k, Y0 + 4), tx("num", X0 + S * k, Y0 + 16, tr.num(k, 0)));
      }
      out.push(tx("lab", X1 + 10, Y0 + 34, '<tspan class="it">r</tspan> (m)', "end"));
      // The shell: a quarter circle around the pop, cut at the top of the picture.
      for (k = 0; k <= 60; k++) {
        a = Math.PI / 2 * k / 60;
        if (Y0 - R * Math.sin(a) >= 24 && X0 + R * Math.cos(a) <= X1 + 10) {
          pts.push(f(X0 + R * Math.cos(a)) + "," + f(Y0 - R * Math.sin(a)));
        }
      }
      if (pts.length > 1) { out.push('<polyline class="line" points="' + pts.join(" ") + '"/>'); }
      // The height 2.0/r at every distance, thin: the spike rides down it.
      pts = [];
      for (k = 0; k <= 80; k++) {
        a = 0.8 + (RMAX - 0.8) * k / 80;
        pts.push(f(X0 + S * a) + "," + f(Y0 - Math.min(CAP, K * PHONES[0] / a)));
      }
      out.push('<polyline class="ref" points="' + pts.join(" ") + '"/>');
      out.push('<polygon class="fill-a" points="' + f(x - 5) + "," + f(Y0) + " " + f(x) + "," + f(Y0 - h) + " " +
        f(x + 5) + "," + f(Y0) + '"/>');
      PHONES.forEach(function (p) {
        var px = X0 + S * p;
        out.push('<rect class="' + (r >= p ? "fill-a" : "body") + '" x="' + f(px - 5) + '" y="' + f(Y0 + 22) +
          '" width="10" height="18"/>');
      });
      out.push('<circle class="dot-a" cx="' + f(X0) + '" cy="' + f(Y0) + '" r="4"/>');
      out.push(tx("lab", X0, Y0 + 52, tr.lang === "vi" ? "tiếng nổ" : "pop"));
      out.push(tx("lab", X0 + S * 3.5, Y0 + 52, tr.lang === "vi" ? "hai điện thoại" : "the phones"));
      out.push(tx("lab", 8, 14, tr.lang === "vi" ? "xung: âm thanh, cao 1 ở 2 m" : "spike: the sound, 1 high at 2 m",
        "start"));
      return out.join("");
    },
  };
})());
